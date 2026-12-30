# Mechanical checks for reviews and for any session that wrote notes.
#   python -I "08 Sessions/Tools/vault_check.py"                              whole vault: links, frontmatter, question ids
#   python -I "08 Sessions/Tools/vault_check.py" "<note>" ["<note>" ...]      links only, for the notes you touched (vault-relative)
#   python -I "08 Sessions/Tools/vault_check.py" --since "2026-01-31 10:00"   also lists files changed since then (scope check)
# Links inside code spans and code fences are examples, not links, and are skipped.
import os, re, sys, datetime

VAULT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SKIP_DIRS = {".obsidian", ".trash", ".git"}
NO_FRONTMATTER_OK = ("Attachments", "00 Inbox", "Templates", os.path.join("08 Sessions", "Tools"), "99 Archive")
PLACEHOLDERS = {"original-filename.ext", "", "wikilink", "..."}  # template and example text, not real links
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

args = sys.argv[1:]
since_text = None
if "--since" in args:
    i = args.index("--since")
    since_text = args[i + 1]
    del args[i:i + 2]
only = [a.replace("/", os.sep) for a in args if not a.startswith("-")]

files = []
for root, dirs, names_ in os.walk(VAULT):
    dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
    for n in names_:
        files.append(os.path.join(root, n))
rel = lambda p: os.path.relpath(p, VAULT)
md = [f for f in files if f.endswith(".md")]
names = {os.path.basename(f)[:-3].lower() for f in md} | {os.path.basename(f).lower() for f in files}
paths = {rel(f).replace("\\", "/").lower()[:-3] for f in md} | {rel(f).replace("\\", "/").lower() for f in files}


def strip_code(text):
    text = re.sub(r"```.*?```", "", text, flags=re.S)
    text = re.sub(r"~~~.*?~~~", "", text, flags=re.S)
    return re.sub(r"`[^`\n]*`", "", text)


LINK = re.compile(r"!?\[\[([^\]]*?)\]\]")
broken = []; nofm = []; missing = []
targets = [os.path.join(VAULT, o) for o in only] if only else md
for f in targets:
    if not os.path.exists(f):
        missing.append(rel(f)); continue
    r = rel(f)
    t = open(f, encoding="utf-8-sig", errors="replace").read()  # -sig: a leading BOM must not hide the frontmatter
    if not r.startswith("Templates"):
        for m in LINK.finditer(strip_code(t)):
            target = re.split(r"\\?\||#|\^", m.group(1))[0].strip()
            if target in PLACEHOLDERS:
                continue
            low = target.lower()
            if low in names or low in paths or low.rstrip("/") in paths:
                continue
            broken.append((r, target))
    if not only and not r.startswith(NO_FRONTMATTER_OK) and os.path.dirname(r) != "":
        m = re.match(r"---\n(.*?)\n---", t.replace("\r\n", "\n"), re.S)
        if not m or not re.search(r"^type:", m.group(1), re.M) or not re.search(r"^status:", m.group(1), re.M):
            nofm.append(r)

print(f"Notes checked: {len(targets)}. Broken links: {len(broken)}.")
for r in missing:
    print(f"  MISSING NOTE: {r}")
for r, t in broken:
    print(f"  {r}  ->  [[{t}]]")
if not only:
    print(f"Notes missing frontmatter type/status: {len(nofm)}")
    for r in nofm:
        print(f"  {r}")

    # Question ids: open blocks plus resolved rows, no duplicates, Last used ID up to date.
    oq = os.path.join(VAULT, "05 Open Questions", "Open Questions Log.md")
    rq = os.path.join(VAULT, "05 Open Questions", "Resolved Questions.md")
    if os.path.exists(oq) and os.path.exists(rq):
        ot = open(oq, encoding="utf-8").read(); rt = open(rq, encoding="utf-8").read()
        open_ids = re.findall(r"^### (Q-\d+)", ot, re.M)
        res_ids = [c.strip() for c in re.findall(r"^\|\s*(Q-\d+[^|]*?)\s*\|", rt, re.M)]
        allids = open_ids + res_ids
        dups = sorted({i for i in allids if allids.count(i) > 1})
        last = re.search(r"Last used ID:\*\*\s*(Q-\d+)", ot)
        num = lambda s: int(re.match(r"Q-(\d+)", s).group(1))
        seen = [int(n) for n in re.findall(r"Q-(\d+)", ot)] + [num(i) for i in res_ids]
        top = "Q-%03d" % max(seen) if seen else None
        stray = [r for r in re.findall(r"^\|\s*(Q-\d+)", ot, re.M)]
        if stray:
            print(f"  Old-format table rows in the open note (convert to blocks): {', '.join(stray)}")
        print(f"Questions: {len(open_ids)} open, {len(res_ids)} resolved, highest {top}, Last used ID {last.group(1) if last else 'MISSING'}")
        if dups:
            print(f"  DUPLICATE ids: {', '.join(dups)}")
        if last and top and int(last.group(1)[2:]) < int(top[2:]):
            print("  Last used ID is behind the highest id: fix it")

if not only:
    # Notes that every session reads must stay short: past these they are skimmed, not read.
    for name, limit in (("CLAUDE.md", 1200), (os.path.join("07 Roadmap", "Current Focus.md"), 1500),
                        (os.path.join("08 Sessions", "Common Rules.md"), 900)):
        p = os.path.join(VAULT, name)
        words = len(open(p, encoding="utf-8").read().split()) if os.path.exists(p) else 0
        if words > limit:
            print(f"TOO LONG: {name} has {words} words, aim for under {limit}. Move old parts to 99 Archive.")
    for f in md:
        if re.search(r"<<[A-Z_]+>>", open(f, encoding="utf-8-sig", errors="replace").read()):
            print(f"UNFILLED PLACEHOLDER in {rel(f)}")

if since_text:
    since = datetime.datetime.strptime(since_text, "%Y-%m-%d %H:%M").timestamp()
    changed = sorted(rel(f) for f in files if os.path.getmtime(f) >= since)
    print(f"\nChanged since {since_text}: {len(changed)} files")
    for r in changed:
        print(f"  {r}")

sys.exit(1 if (broken or missing) else 0)
