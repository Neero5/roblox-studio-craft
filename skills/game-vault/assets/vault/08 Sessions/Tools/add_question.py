"""Add a question to the Open Questions Log without reading it.

Takes the next id, appends the block at the end of "Open" in the usual format
and updates the "Last used ID" line, all in one write. Prints the new id.

Usage, from a JSON file (safest for long text; write it with the Write tool):
  python -I "08 Sessions/Tools/add_question.py" --from <file.json>
  {"area": "Design / Input", "by": "designer", "question": "...",
   "options": "...", "blocks": "[[Core Loop]]"}
Or with arguments:
  python -I "08 Sessions/Tools/add_question.py" --area "UI" --by designer --question "..." --options "..." --blocks "..."

"by" adds "Raised by <by>, <date>." to the question. Wikilinks are written as given.
Several questions: put a JSON list of objects in the file. --dry-run prints without writing.
"""
import os
import re
import sys
import json
import time
import datetime

VAULT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
LOG = os.path.join(VAULT, "05 Open Questions", "Open Questions Log.md")
RESOLVED = os.path.join(VAULT, "05 Open Questions", "Resolved Questions.md")
LOCK = os.path.join(VAULT, ".vault.lock")


def lock():
    for _ in range(100):
        try:
            return os.open(LOCK, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
        except FileExistsError:
            if time.time() - os.path.getmtime(LOCK) > 60:  # stale lock from a crashed run
                os.remove(LOCK)
            time.sleep(0.1)
    sys.exit("Open Questions Log is locked by another session; try again.")


def unlock(fd):
    os.close(fd)
    os.remove(LOCK)


def read(path):
    with open(path, encoding="utf-8", newline="") as fh:
        return fh.read()


def max_id(text):
    return max([int(n) for n in re.findall(r"\bQ-(\d{3,4})\b", text)] or [0])


def parse_args():
    args = sys.argv[1:]
    dry = "--dry-run" in args
    args = [a for a in args if a != "--dry-run"]
    if "--from" in args:
        with open(args[args.index("--from") + 1], encoding="utf-8") as fh:
            data = json.load(fh)
        items = data if isinstance(data, list) else [data]
    else:
        item = {}
        for key in ("area", "by", "question", "options", "blocks"):
            if "--" + key in args:
                item[key] = args[args.index("--" + key) + 1]
        items = [item]
    for it in items:
        missing = [k for k in ("area", "question", "options", "blocks") if not it.get(k, "").strip()]
        if missing:
            sys.exit("Missing: " + ", ".join(missing) + ". Run with no arguments for help.")
    return items, dry


def main():
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if len(sys.argv) == 1:
        print(__doc__)
        return
    items, dry = parse_args()
    today = datetime.date.today().isoformat()
    fd = None if dry else lock()
    try:
        text = read(LOG)
        nl = "\r\n" if "\r\n" in text else "\n"
        m = re.search(r"\*\*Last used ID:\*\* Q-(\d+)", text)
        if not m:
            sys.exit("No 'Last used ID' line in the log.")
        next_id = max(int(m.group(1)), max_id(text), max_id(read(RESOLVED))) + 1
        cut = text.find(nl + "## Ambiguity audits")
        if cut < 0:
            cut = len(text)
        head, tail = text[:cut].rstrip() + nl, text[cut:]
        made = []
        for it in items:
            qid = f"Q-{next_id:03d}"
            question = it["question"].strip()
            if it.get("by"):
                question += f" Raised by {it['by'].strip()}, {today}."
            block = (f"{nl}### {qid} ({it['area'].strip()}){nl}"
                     f"- **Question:** {question}{nl}"
                     f"- **Options and context:** {it['options'].strip()}{nl}"
                     f"- **Blocks:** {it['blocks'].strip()}{nl}")
            head += block
            made.append((qid, block))
            next_id += 1
        last = made[-1][0]
        head = re.sub(r"\*\*Last used ID:\*\* Q-\d+", f"**Last used ID:** {last}", head, count=1)
        new = head + (nl if not tail.startswith(nl) else "") + tail
        if dry:
            for qid, block in made:
                print(block)
            print(f"(dry run; Last used ID would become {last})")
            return
        with open(LOG, "w", encoding="utf-8", newline="") as fh:
            fh.write(new)
        if read(LOG) != new:
            sys.exit("Write did not stick (a sync program?). Run again.")
        for qid, _ in made:
            print(f"Added {qid} to the Open Questions Log.")
    finally:
        if fd is not None:
            unlock(fd)


if __name__ == "__main__":
    main()
