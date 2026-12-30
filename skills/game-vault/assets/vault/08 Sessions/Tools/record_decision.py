"""Record decisions in one call (use after the user has decided).

For each decision in the spec it:
  1. writes "04 Decisions/DEC-xxxx - Title.md" (frontmatter + the body you wrote, or the template's empty sections);
  2. adds the row to the Decision Log;
  3. marks superseded decisions (note callout + log status: "superseded", or "amended" when only a part is);
  4. deletes answered question blocks from the Open Questions Log and adds their Resolved Questions rows;
  5. adds the Notices line, and drops Notices entries older than 14 days.
The decision text itself is still written by hand, in the spec's "body".

Usage:
  python -I "08 Sessions/Tools/record_decision.py" <spec.json> [--dry-run]

Spec (a list, or {"decisions": [...], "notice": {...}} for one Notices line for the batch);
"id" is optional (next free number):
{
  "title": "There Is No Combat",
  "summary": "one line for the Decision Log",
  "date": "2026-11-28",                       (default today)
  "status": "locked",                         (default locked)
  "related": ["Core Loop"],   (note names, no brackets)
  "tags": ["decision"],
  "supersedes": [{"id": "DEC-0003"}, {"id": "DEC-0002", "part": "for phones: one button less"}],
  "questions": [{"id": "Q-004", "answer": "A: ..."}],
  "notice": {"to": "designer, scripter", "text": "one line with [[links]]"},   (only in a vault with several roles)
  "body": "## Decision\\n...\\n\\n## Why\\n...\\n\\n## Alternatives rejected\\n...\\n\\n## Consequences\\n...\\n\\n## Source\\n..."
}
"""
import os
import re
import sys
import json
import time
import datetime

VAULT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DEC_DIR = os.path.join(VAULT, "04 Decisions")
LOG = os.path.join(DEC_DIR, "Decision Log.md")
QLOG = os.path.join(VAULT, "05 Open Questions", "Open Questions Log.md")
RESOLVED = os.path.join(VAULT, "05 Open Questions", "Resolved Questions.md")
NOTICES = os.path.join(VAULT, "08 Sessions", "Notices.md")
LOCK = os.path.join(VAULT, ".vault.lock")
TEMPLATE_BODY = "## Decision\n\n\n## Why\n\n\n## Alternatives rejected\n-\n\n## Consequences\n\n\n## Source\n"


class Files:
    """Reads each file once, keeps edits in memory, writes all at the end."""

    def __init__(self):
        self.text, self.nl, self.new = {}, {}, set()

    def get(self, path):
        if path not in self.text:
            with open(path, encoding="utf-8", newline="") as fh:
                t = fh.read()
            self.nl[path] = "\r\n" if "\r\n" in t else "\n"
            self.text[path] = t.replace("\r\n", "\n")
        return self.text[path]

    def set(self, path, text, new=False):
        self.text[path] = text
        self.nl.setdefault(path, "\n")
        if new:
            self.new.add(path)

    def save(self):
        for path, t in self.text.items():
            out = t.replace("\n", self.nl[path])
            with open(path, "w", encoding="utf-8", newline="") as fh:
                fh.write(out)
        time.sleep(0.5)
        for path, t in self.text.items():
            with open(path, encoding="utf-8", newline="") as fh:
                if fh.read() != t.replace("\n", self.nl[path]):
                    print(f"WARNING: {os.path.relpath(path, VAULT)} did not stick; re-run or fix by hand.")


def note_names():
    names = set()
    for root, dirs, files in os.walk(VAULT):
        dirs[:] = [d for d in dirs if d not in {".obsidian", ".trash", ".git"}]
        names.update(f[:-3].lower() for f in files if f.endswith(".md"))
    return names


def dec_file(dec_id):
    for f in os.listdir(DEC_DIR):
        if f.startswith(dec_id + " - ") and f.endswith(".md"):
            return os.path.join(DEC_DIR, f)
    return None


def next_dec(files):
    nums = [int(m) for f in os.listdir(DEC_DIR) for m in re.findall(r"^DEC-(\d{4})", f)]
    nums += [int(m) for m in re.findall(r"\[\[DEC-(\d{4})", files.get(LOG))]
    return max(nums or [0]) + 1


def add_log_row(files, row):
    t = files.get(LOG)
    rows = [m.end() for m in re.finditer(r"^\|.*\|[ \t]*$", t, re.M)]
    if not rows:
        sys.exit("No table found in the Decision Log.")
    end = rows[-1]
    files.set(LOG, t[:end] + "\n" + row + t[end:])


def mark_superseded(files, old_id, new_link, date, part, problems):
    path = dec_file(old_id)
    if not path:
        problems.append(f"{old_id}: no decision note found")
        return
    t = files.get(path)
    if part:
        call = f"> [!warning] **Amended {date}** by {new_link}: {part}."
    else:
        call = f"> [!warning] **Superseded {date}** by {new_link}."
        t = re.sub(r"^status:\s*\S+", "status: cut", t, count=1, flags=re.M)
    i = t.find("\n## Source")
    t = (t[:i].rstrip("\n") + "\n\n" + call + "\n" + t[i:]) if i >= 0 else (t.rstrip("\n") + "\n\n" + call + "\n")
    files.set(path, t)
    log = files.get(LOG)
    pat = re.compile(r"^(\| \[\[" + re.escape(old_id) + r" - [^\]]+\]\] \| )(.*?)( \| )(\w+)( \| [^|]*\|)[ \t]*$", re.M)
    m = pat.search(log)
    if not m:
        problems.append(f"{old_id}: no Decision Log row found")
        return
    new_id = re.search(r"DEC-\d{4}", new_link).group(0)
    summary = m.group(2) + (f"; {part.split(':')[0]} amended by {new_id}" if part else f"; superseded by {new_id}")
    status = "amended" if part else "superseded"
    files.set(LOG, log[:m.start()] + m.group(1) + summary + m.group(3) + status + m.group(5) + log[m.end():])


def resolve_question(files, q, new_link, date, problems):
    t = files.get(QLOG)
    m = re.search(r"^### " + re.escape(q["id"]) + r"\b.*?(?=^### |^## |\Z)", t, re.M | re.S)
    if m:
        files.set(QLOG, t[:m.start()] + t[m.end():])
    else:
        problems.append(f"{q['id']}: no open block found (already moved?)")
    r = files.get(RESOLVED)
    if re.search(r"^\| " + re.escape(q["id"]) + r" \|", r, re.M):
        problems.append(f"{q['id']}: already has a Resolved Questions row; not added again")
        return
    row = f"| {q['id']} | {q['answer'].strip()} | {new_link} | {date} |"
    rows = [mm.end() for mm in re.finditer(r"^\|.*\|[ \t]*$", r, re.M)]
    end = rows[-1] if rows else len(r)
    files.set(RESOLVED, r[:end] + "\n" + row + r[end:])


def add_notice(files, date, to, text):
    if not os.path.exists(NOTICES):
        return 0  # one session at a time: nobody to notify
    t = files.get(NOTICES)
    cutoff = (datetime.date.fromisoformat(date) - datetime.timedelta(days=14)).isoformat()
    kept, dropped = [], 0
    for line in t.split("\n"):
        # Notice format: "- **2026-12-11 (ui-designer, ui-scripter):** one line with [[links]]"
        m = re.match(r"^- \*\*(\d{4}-\d{2}-\d{2}) ", line)
        if m and m.group(1) < cutoff:
            dropped += 1
            continue
        kept.append(line)
    t = "\n".join(kept).rstrip("\n") + "\n" + f"- **{date} ({to}):** {text.strip()}" + "\n"
    files.set(NOTICES, t)
    return dropped


def main():
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if len(sys.argv) < 2 or sys.argv[1].startswith("-"):
        print(__doc__)
        return
    dry = "--dry-run" in sys.argv
    with open(sys.argv[1], encoding="utf-8") as fh:
        spec = json.load(fh)
    decisions = spec["decisions"] if isinstance(spec, dict) else spec
    today = datetime.date.today().isoformat()
    names = note_names()
    files, problems, done = Files(), [], []
    fd = None
    if not dry:
        for _ in range(100):
            try:
                fd = os.open(LOCK, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
                break
            except FileExistsError:
                if time.time() - os.path.getmtime(LOCK) > 60:
                    os.remove(LOCK)
                time.sleep(0.1)
        else:
            sys.exit("Vault lock is held by another run; try again.")
    try:
        new_number = next_dec(files)
        for d in decisions:
            dec_id = d.get("id") or f"DEC-{new_number:04d}"
            new_number = max(new_number, int(dec_id[4:])) + 1
            if dec_file(dec_id):
                sys.exit(f"{dec_id} already exists; nothing written.")
            title, date = d["title"].strip(), d.get("date", today)
            name = f"{dec_id} - {title}"
            if re.search(r'[\\/:*?"<>|#^\[\]]', title):
                sys.exit(f"Title has a character notes can't use: {title}")
            link = f"[[{name}]]"
            for r in d.get("related", []):
                if r.lower() not in names and not any(r == f"{x.get('id')} - {x.get('title')}" for x in decisions):
                    problems.append(f"{dec_id}: related note not found: {r}")
            sup = d.get("supersedes", [])
            sup_text = ", ".join(
                f"[[{os.path.basename(dec_file(s['id']) or s['id'])[:-3]}]]" + (f" ({s['part'].split(':')[0]})" if s.get("part") else "")
                for s in sup)
            fm = ["---", "type: decision", f"status: {d.get('status', 'locked')}", f"id: {dec_id}", f"date: {date}",
                  "supersedes: " + (json.dumps(sup_text, ensure_ascii=False) if sup_text else ""),
                  "related: [" + ", ".join(json.dumps(f"[[{r}]]", ensure_ascii=False) for r in d.get("related", [])) + "]",
                  "tags: [" + ", ".join(d.get("tags", ["decision"])) + "]", "---", "", f"# {name}", ""]
            body = d.get("body", "").strip("\n") or TEMPLATE_BODY.strip("\n")
            files.set(os.path.join(DEC_DIR, name + ".md"), "\n".join(fm) + "\n" + body.replace("\r\n", "\n") + "\n", new=True)
            add_log_row(files, f"| {link} | {d['summary'].strip()} | {d.get('status', 'locked')} | {date} |")
            for s in sup:
                mark_superseded(files, s["id"], link, date, s.get("part"), problems)
            for q in d.get("questions", []):
                resolve_question(files, q, link, date, problems)
            if d.get("notice"):
                add_notice(files, date, d["notice"]["to"], d["notice"]["text"])
            done.append(name)
        if isinstance(spec, dict) and spec.get("notice"):
            add_notice(files, today, spec["notice"]["to"], spec["notice"]["text"])
        if dry:
            for p in sorted(files.text):
                print(("NEW  " if p in files.new else "EDIT ") + os.path.relpath(p, VAULT))
            print("(dry run, nothing written)")
        else:
            files.save()
            for n in done:
                print("Recorded", n)
            print("Changed:", ", ".join(sorted(os.path.relpath(p, VAULT) for p in files.text)))
        for p in problems:
            print("CHECK:", p)
        if not dry:
            print('Next: python -I "08 Sessions/Tools/vault_check.py" to check links.')
    finally:
        if fd is not None:
            os.close(fd)
            os.remove(LOCK)


if __name__ == "__main__":
    main()
