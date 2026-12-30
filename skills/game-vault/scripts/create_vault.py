"""Create a game vault from an answers file.

  python -I create_vault.py answers.json [--dry-run]    a new vault; refuses a folder that is not empty
  python -I create_vault.py answers.json --add-team     role files for a vault made before; adds only what is missing

The shape of answers.json: ../references/answers-example.json. Only name, one_line, words and path are required.
Python 3.8 or newer, nothing to install.
"""
import datetime
import json
import os
import re
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, "..", "assets")
TODAY = datetime.date.today().isoformat()
RENAME = {"CLAUDE.template.md": "CLAUDE.md", "AGENTS.template.md": "AGENTS.md"}
BAD = re.compile(r'[\\/:*?"<>|#^\[\]]')
KNOWN = {"name", "one_line", "words", "engine", "path", "storage", "code_path", "decides", "mode", "look", "loop",
         "pillars", "content_types", "references", "liked", "refused", "decisions", "questions", "next", "exists",
         "knowledge", "roles"}

DECIDES = {
    "looks": "- **How something looks:** the user. Show options, they pick.\n"
             "- **Rules, numbers and code:** take what you would recommend, write down that you did, and carry on.",
    "looks_and_rules": "- **What the game is, how it looks and how it feels:** the user. Show options with your recommendation, they pick.\n"
                       "- **Code and small numbers:** take what you would recommend, write down that you did, and carry on.",
    "everything": "- **Everything a player would notice, and every technical choice that is hard to undo:** the user. Ask with options and your recommendation.\n"
                  "- **The rest:** do it and say so.",
}


def fail(text):
    sys.exit("STOP: " + text)


def cell(text):
    """Text for a table cell: one line, and no bar that would end the cell."""
    return re.sub(r"\s+", " ", str(text or "")).replace("|", "\\|").strip()


def quote(text):
    text = cell(text)
    return f'"{text}"' if text else "(no words given)"


def said(item):
    return "the user" if item.get("said") else "guess"


def load(path):
    with open(path, encoding="utf-8-sig") as fh:
        a = json.load(fh)
    missing = [k for k in ("name", "one_line", "words", "path") if not str(a.get(k, "")).strip()]
    if missing:
        fail("answers.json lacks: " + ", ".join(missing))
    unknown = sorted(set(a) - KNOWN)
    if unknown:
        fail("answers.json has keys nobody reads (a typo?): " + ", ".join(unknown))
    if a.get("decides", "looks_and_rules") not in DECIDES:
        fail("decides must be one of: " + ", ".join(DECIDES))
    if a.get("mode", "solo") not in ("solo", "team"):
        fail("mode must be solo or team")
    if a.get("mode") == "team" and not a.get("roles"):
        fail("mode team needs roles")
    names = [t["folder"] for t in a.get("content_types", [])] + [t["one"] for t in a.get("content_types", [])] \
        + [d["title"] for d in a.get("decisions", [])] + [r["name"] for r in a.get("roles", [])]
    for n in names:
        if BAD.search(n) or n != n.strip() or n.endswith("."):
            fail(f"a file cannot have this name: {n!r}")
    taken = {"core loop", "ui"} & {t["folder"].lower() for t in a.get("content_types", [])}
    if taken:
        fail("content type folder clashes with a standard note: " + ", ".join(taken))
    return a


def in_git(path):
    while True:
        if os.path.exists(os.path.join(path, ".git")):
            return path
        up = os.path.dirname(path)
        if up == path:
            return None
        path = up


def sync_name(path):
    low = path.replace("\\", "/").lower()
    for mark, name in (("/onedrive", "OneDrive"), ("/my drive", "Google Drive"), ("/google drive", "Google Drive"),
                       ("/dropbox", "Dropbox"), ("/icloud", "iCloud"), ("com~apple~clouddocs", "iCloud")):
        if mark in low:
            return name
    return None


def warnings_for(a, target):
    out = []
    sync = sync_name(target)
    storage = str(a.get("storage", "")).lower()
    if sync and "git" in storage:
        out.append(f"the vault would use git inside {sync}. Sync programs damage git folders: choose one.")
    if sync and storage and "git" not in storage and sync.lower() not in storage:
        out.append(f"storage says {a['storage']!r}, but the path lies in {sync}. Only one sync program per folder.")
    repo = in_git(os.path.dirname(target))
    if repo:
        out.append(f"the vault would lie inside the git repository {repo}")
    code = a.get("code_path")
    if code:
        code = os.path.abspath(os.path.expanduser(code))
        if sync_name(code):
            out.append(f"the code folder {code} is synced by {sync_name(code)}. Move code out of sync folders.")
        if (code + os.sep).startswith(target + os.sep) or (target + os.sep).startswith(code + os.sep):
            out.append("code and vault lie inside each other. Keep them apart.")
    if os.name == "nt" and len(target) > 110:
        out.append(f"the path has {len(target)} characters. Long note names may break on Windows; choose a shorter one.")
    return out


def rows(items, make, width):
    """Table rows; an empty table keeps only its header."""
    return "\n".join("| " + " | ".join(make(i)) + " |" for i in items)


def values(a):
    types = a.get("content_types", [])
    look, loop = a.get("look") or {}, a.get("loop") or {}
    code = a.get("code_path", "")
    storage = str(a.get("storage", ""))
    team = a.get("mode") == "team"
    v = {
        "NAME": a["name"].strip(), "ONE_LINE": a["one_line"].strip(), "ENGINE": a.get("engine") or "Roblox", "DATE": TODAY,
        "WORDS": "\n".join("> " + l if l.strip() else ">" for l in a["words"].strip().splitlines()),
        "DECIDES": DECIDES[a.get("decides", "looks_and_rules")],
        "CODE_LINE": f"The game's code lives in `{code}`, outside this vault and outside every sync program." if code
                     else "There is no code yet. When there is, it lives in a folder of its own, outside this vault and outside every sync program.",
        "CODE_SHORT": f"`{code}`" if code else "none yet",
        "EXISTS": a.get("exists") or "Nothing is built yet.",
        "TYPE_LIST": ", with " + ", ".join(f"`{t['folder']}/`" for t in types) if types else "",
        "TYPE_HOME": "\n**Made of:** " + " · ".join(f"[[{t['folder']} Index]]" for t in types) + "\n" if types else "",
        "TEAM_ROW": "| Given a role, or starting one | [[Session Roster]], then your brief in `08 Sessions/Briefs/` |" if team else "",
        "TEAM_HOME": " · [[Session Roster]] · [[Notices]]" if team else "",
    }
    v["PILLARS"] = rows(a.get("pillars", []), lambda p: (f"**{cell(p['name'])}**", cell(p["means"]), cell(p["test"]), said(p)), 4)
    guessed = [p for p in a.get("pillars", []) if not p.get("said")]
    if not a.get("pillars"):
        v["PILLARS_NOTE"] = "None yet. Propose three to five, each with a test that an idea can fail."
    elif guessed:
        v["PILLARS_NOTE"] = "> [!guess] Pillars marked \"guess\" are Claude's reading of the user's words. They count once the user says yes."
    else:
        v["PILLARS_NOTE"] = "All from the user."
    if look.get("text"):
        v["LOOK"] = look["text"] if look.get("said") else "> [!guess] " + cell(look["text"])
    else:
        v["LOOK"] = "Not settled. Until it is, build in plain boxes."
    steps = "\n".join(f"{n}. {cell(s)}" for n, s in enumerate(loop.get("steps", []), 1))
    if not steps:
        v["LOOP"] = "Not settled. Ask for the best minute of the game and work outwards from it."
    else:
        v["LOOP"] = steps + ("" if loop.get("said") else "\n\n> [!guess] Claude's reading of [[The Idea in the User's Words]]. The user has not confirmed it.")
    v["LIKED"] = rows(a.get("liked", []), lambda i: (cell(i["what"]), quote(i.get("words")), TODAY), 3)
    v["REFUSED"] = rows(a.get("refused", []), lambda i: (cell(i["what"]), quote(i.get("words")), TODAY), 3)
    v["REFERENCES"] = rows(a.get("references", []), lambda r: (
        cell(r["name"]), cell(r.get("take")) + ("" if r.get("said") else " (guess)"), cell(r.get("leave")) or "-", cell(r.get("seen")) or "not looked at yet"), 4)
    v["NEXT"] = "\n".join(f"{n}. {s}" for n, s in enumerate(a.get("next", []), 1)) or "1. Answer the first question in [[Open Questions Log]]."
    know = a.get("knowledge", [])
    v["KNOWLEDGE"] = "".join(f"\n**{k['name']}** (outside this vault, not copied into it): `{k['path']}`. {k.get('how', '')}\n" for k in know)
    if v["ENGINE"].lower() == "roblox":
        v["KNOWLEDGE"] += "\nIf the `roblox-studio-craft` skills are installed, use them for game design, UI, effects, sound, models and animation. This vault's decisions beat them.\n"
    if "git" in storage.lower():
        v["STORAGE"] = "- History: this vault is a git repository. Commit after real work; pushing needs the user's yes."
    elif storage:
        v["STORAGE"] = f"- This vault has no history of its own. Only {storage} may sync it: a second sync program on the same folder can lose files. After copying files, list the folder to see that they arrived."
    else:
        v["STORAGE"] = "- This vault has no history and no backup yet. Ask the user where a copy should go."
    v["ROSTER"] = rows(a.get("roles", []), lambda r: (cell(r["name"]), cell(r["job"]), f"[[Brief - {r['name']}]]"), 3)
    return v


def fill(text, v):
    text = re.sub(r"<<([A-Z_]+)>>", lambda m: v[m.group(1)] if m.group(1) in v else m.group(0), text)
    return re.sub(r"\n{3,}", "\n\n", text)


def tree(sub, v):
    out = {}
    base = os.path.join(ASSETS, sub)
    for root, dirs, files in os.walk(base):
        dirs[:] = [d for d in dirs if d != "__pycache__"]
        for f in files:
            if f.endswith(".pyc"):
                continue
            with open(os.path.join(root, f), encoding="utf-8") as fh:
                text = fh.read().replace("\r\n", "\n")
            rel = os.path.relpath(os.path.join(root, f), base)
            rel = os.path.join(os.path.dirname(rel), RENAME.get(f, f))
            out[rel] = text if f.endswith(".py") else fill(text, v)
    return out


def team_files(a, v):
    out = tree("team", v)
    for r in a["roles"]:
        out[os.path.join("08 Sessions", "Briefs", f"Brief - {r['name']}.md")] = (
            f"---\ntype: tech\nstatus: active\ntags: [sessions, brief]\n---\n\n# Brief - {r['name']}\n\n"
            f"## Job\n{r['job']}\n\n## Read first\n[[Common Rules]], [[Current Focus]], your task. {r.get('read', '')}".rstrip()
            + f"\n\n## You write in\n{r.get('writes') or 'Your report only, until a task names more.'}\n\n"
            f"## Done when\n{r.get('done') or 'What the task says, and the report says what was not checked.'}\n")
    return out


def files_for(a, v):
    out = tree("vault", v)
    for t in a.get("content_types", []):
        one, folder = t["one"], t["folder"]
        kind = re.sub(r"[^a-z0-9]+", "-", one.lower()).strip("-") or "content"
        sections = t.get("sections") or ["What the player does with it", "What makes it different from the others", "How it looks"]
        out[os.path.join("Templates", f"{one} Template.md")] = (
            f"---\ntype: {kind}\nstatus: idea\ninspired_by: []\nrelated: []\ntags: [{kind}]\n---\n\n# {one} Name\n\n**In one sentence:**\n\n"
            + "\n\n".join(f"## {s}" for s in sections)
            + "\n\n## Which pillar it serves\nAnd how it passes the test in [[Game Pillars]] and the [[Anti-Slop Checklist]].\n\n## Open questions\n")
        out[os.path.join("02 Design", folder, f"{folder} Index.md")] = (
            f"---\ntype: system\nstatus: active\ntags: [hub, {kind}]\n---\n\n# {folder} Index\n\n{t.get('about', '')}\n\n"
            f"New one: copy `Templates/{one} Template.md`. Compare it with every line here first: two that make the player do the same thing are one too many.\n\n"
            f"| {one} | What only it does | Status |\n|---|---|---|\n")
    if a.get("mode") == "team":
        out.update(team_files(a, v))
    out[os.path.join(".obsidian", "app.json")] = json.dumps(
        {"attachmentFolderPath": "Attachments", "newFileLocation": "folder", "newFileFolderPath": "00 Inbox", "alwaysUpdateLinks": True}, indent=2) + "\n"
    out[os.path.join(".obsidian", "templates.json")] = json.dumps({"folder": "Templates", "dateFormat": "YYYY-MM-DD"}, indent=2) + "\n"
    if "git" in str(a.get("storage", "")).lower():
        out[".gitignore"] = ".obsidian/workspace*.json\n.trash/\n.vault.lock\n__pycache__/\n"
    left = [r for r, text in out.items() if not r.endswith(".py") and re.search(r"<<[A-Z_]+>>", text)]
    if left:
        fail("placeholders left in: " + ", ".join(left))
    return out


def write(target, files, skip_existing=False):
    done = []
    for rel, text in files.items():
        path = os.path.join(target, rel)
        if skip_existing and os.path.exists(path):
            continue
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text)
        done.append(rel)
    lost = [r for r in done if not os.path.exists(os.path.join(target, r))]
    if lost:
        fail("written but gone again (a sync program?): " + ", ".join(lost))
    return done


def tool(target, name, data=None):
    """Run one of the vault's own tools, so the first entries prove that they work."""
    cmd = [sys.executable, "-I", "-X", "utf8", os.path.join(target, "08 Sessions", "Tools", name)]
    tmp = os.path.join(target, ".create.json")
    try:
        if data is not None:
            with open(tmp, "w", encoding="utf-8") as fh:
                json.dump(data, fh, ensure_ascii=False)
            cmd += ["--from", tmp] if name == "add_question.py" else [tmp]
        r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", timeout=60)
    finally:
        if os.path.exists(tmp):
            os.remove(tmp)
    print((r.stdout + r.stderr).strip())
    return r.returncode


def main():
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    args = [x for x in sys.argv[1:] if not x.startswith("--")]
    flags = {x for x in sys.argv[1:] if x.startswith("--")}
    if len(args) != 1 or flags - {"--dry-run", "--add-team"}:
        print(__doc__)
        return 2
    a = load(args[0])
    target = os.path.abspath(os.path.expanduser(a["path"]))
    v = values(a)

    if "--add-team" in flags:
        if not os.path.exists(os.path.join(target, "08 Sessions", "Common Rules.md")):
            fail(f"no vault of this kind at {target}")
        if not a.get("roles"):
            fail("--add-team needs roles")
        files = team_files(a, v)
        if "--dry-run" in flags:
            new = [r for r in files if not os.path.exists(os.path.join(target, r))]
            print("Would add:", *sorted(new), sep="\n  ")
            return 0
        print("Added:", *sorted(write(target, files, skip_existing=True)), sep="\n  ")
        print("By hand: add this row to the table in CLAUDE.md, and any new role to an existing roster:\n"
              "| Given a role, or starting one | [[Session Roster]], then your brief in `08 Sessions/Briefs/` |")
        return tool(target, "vault_check.py")

    if os.path.isfile(target) or (os.path.isdir(target) and os.listdir(target)):
        fail(f"{target} exists and is not empty. Nothing was written.")
    files = files_for(a, v)
    for w in warnings_for(a, target):
        print("WARNING:", w)
    if "--dry-run" in flags:
        print(f"Would create {target} with {len(files)} files, {len(a.get('decisions', []))} decisions, {len(a.get('questions', []))} questions:")
        print("  " + "\n  ".join(sorted(files)))
        return 0
    write(target, files)
    for d in ("Attachments", "99 Archive", os.path.join("08 Sessions", "Reports"), os.path.join("08 Sessions", "Tasks")):
        os.makedirs(os.path.join(target, d), exist_ok=True)
    bad = 0
    if a.get("questions"):
        bad |= tool(target, "add_question.py", [
            {"area": q["area"], "question": q["question"], "options": q["options"], "blocks": q.get("blocks") or "[[Current Focus]]"} for q in a["questions"]])
    if a.get("decisions"):
        bad |= tool(target, "record_decision.py", [
            {"title": d["title"], "summary": d["summary"], "related": d.get("related", []),
             "body": f"## Decision\n{d['decision']}\n\n## Why\n{d.get('why') or 'No reason given.'}\n\n## Alternatives rejected\n"
                     f"{d.get('rejected') or 'None were discussed.'}\n\n## Consequences\n{d.get('consequences') or 'Not worked out yet.'}\n\n"
                     f"## Source\nThe user, {TODAY}: {d['source']}"} for d in a["decisions"]])
    bad |= tool(target, "vault_check.py")
    shutil.rmtree(os.path.join(target, "08 Sessions", "Tools", "__pycache__"), ignore_errors=True)
    print(f"\n{'CREATED, BUT CHECK THE LINES ABOVE' if bad else 'Created'}: {target}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
