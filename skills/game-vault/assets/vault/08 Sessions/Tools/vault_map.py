"""Find notes without listing folders or reading files.

One line per note: path | type | status | line count | first-sentence summary.
When 5 notes or fewer match, notes of 100 lines or more also list their
sections with line numbers, so you can read just that part (Read with offset
and limit). With more matches, add a word to narrow it.

Usage:
  python -I "08 Sessions/Tools/vault_map.py" <word> [<word> ...]   notes whose line holds every word
  python -I "08 Sessions/Tools/vault_map.py" --folder "02 Design/UI"  every note in a folder
Options: --limit N (default 20 lines), --sections (always show sections).

Words are case-insensitive and are matched against the path, type, status, tags,
summary and section titles. The vault is read fresh each time, so nothing can
go stale.
"""
import os
import re
import sys

VAULT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SKIP_DIRS = {".obsidian", ".trash", ".git", "Attachments", "99 Archive"}  # the archive is history: Grep it when you need it
LONG = 100          # notes this long list their sections
MAX_SECTIONS = 40   # past this, only "##" sections are listed

LINK = re.compile(r"!?\[\[([^\]|#]*)(?:#[^\]|]*)?(?:\|([^\]]*))?\]\]")


def plain(text):
    text = LINK.sub(lambda m: m.group(2) or m.group(1), text)
    text = re.sub(r"[*_`]+", "", text)
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    return re.sub(r"\s+", " ", text).strip()


def first_sentence(lines):
    fence = False
    for line in lines:
        s = line.strip()
        if s.startswith("```"):
            fence = not fence
            continue
        if fence or not s or s.startswith(("#", "|", ">", "![[", "---", "<!--")):
            continue
        s = plain(re.sub(r"^([-*+]|\d+\.)\s+", "", s))
        if not s:
            continue
        m = re.search(r"^(.{20,180}?[.!?])(\s|$)", s)
        if m:
            return m.group(1)
        return s if len(s) <= 180 else s[:177].rstrip() + "..."
    return ""


def describe(path):
    with open(path, encoding="utf-8", errors="replace") as fh:
        lines = fh.read().splitlines()
    meta, body_start = {}, 0
    if lines and lines[0].strip() == "---":
        for i in range(1, min(len(lines), 60)):
            if lines[i].strip() == "---":
                body_start = i + 1
                break
            m = re.match(r"^(\w+):\s*(.*)$", lines[i])
            if m:
                meta[m.group(1)] = m.group(2).strip()
    sections = []
    fence = False
    for n, line in enumerate(lines, 1):
        if line.strip().startswith("```"):
            fence = not fence
        m = None if fence else re.match(r"^(#{2,3})\s+(.*)$", line)
        if m:
            sections.append((len(m.group(1)), plain(m.group(2)), n))
    if len(sections) > MAX_SECTIONS:
        sections = [s for s in sections if s[0] == 2][:MAX_SECTIONS]
    tags = meta.get("tags", "").strip("[]")
    return {
        "rel": os.path.relpath(path, VAULT).replace("\\", "/"),
        "type": meta.get("type", "-") or "-",
        "status": meta.get("status", "-") or "-",
        "tags": tags,
        "lines": len(lines),
        "summary": first_sentence(lines[body_start:]),
        "sections": sections,
    }


def line_of(d, with_sections=False):
    out = f"{d['rel']} | {d['type']} | {d['status']} | {d['lines']} lines | {d['summary']}"
    if d["sections"] and (with_sections or d["lines"] >= LONG):
        out += " | sections: " + "; ".join(f"{t} L{n}" for _, t, n in d["sections"])
    return out


def all_notes():
    notes = []
    for root, dirs, names in os.walk(VAULT):
        dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS)
        for n in sorted(names):
            if n.endswith(".md"):
                notes.append(describe(os.path.join(root, n)))
    return notes


def opt(name, default=None):
    if name in sys.argv:
        i = sys.argv.index(name)
        val = sys.argv[i + 1] if i + 1 < len(sys.argv) else default
        del sys.argv[i:i + 2]
        return val
    return default


def main():
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    with_sections = "--sections" in sys.argv
    sys.argv = [a for a in sys.argv if a != "--sections"]
    limit = int(opt("--limit", "20"))
    folder = opt("--folder")
    words = [w.lower() for w in sys.argv[1:]]
    notes = all_notes()

    if folder:
        f = folder.replace("\\", "/").strip("/").lower() + "/"
        notes = [d for d in notes if d["rel"].lower().startswith(f)]
    hits = []
    for d in notes:
        hay = " ".join([d["rel"], d["type"], d["status"], d["tags"], d["summary"]]
                       + [t for _, t, _ in d["sections"]]).lower()
        if all(w in hay for w in words):
            hits.append(d)
    if not words and not folder:
        print(__doc__)
        return
    show = with_sections or len(hits) <= 5
    for d in hits[:limit]:
        full = line_of(d, with_sections)
        print(full if show else full.split(" | sections: ")[0])
    if not show and any(d["sections"] and d["lines"] >= 100 for d in hits[:limit]):
        print(f"({len(hits)} matches: sections are listed when 5 or fewer match; add a word or --sections.)")
    if len(hits) > limit:
        print(f"... {len(hits) - limit} more; add a word or use --limit.")
    if not hits:
        print("No note matches. Try fewer words, or Grep the vault for an exact term.")


if __name__ == "__main__":
    main()
