# <<NAME>> vault

This is the design vault for *<<NAME>>*, a <<ENGINE>> game: <<ONE_LINE>>

The user designs the game and judges how it looks and feels. Tell them what the player gets, in plain words.

<<CODE_LINE>>

## Where to start

| You are | Read |
|---|---|
| Any session | [[Common Rules]], then the top of [[Current Focus]] |
| Designing | [[Game Pillars]], [[Core Loop]], [[Taste]] |
| Making something people see | [[Art Direction]], [[Taste]] |
| Writing code, or something is broken | [[Technical Notes]], [[Known Problems]] |
<<TEAM_ROW>>
Find other notes with `python -I "08 Sessions/Tools/vault_map.py" <word>` or a text search. Do not list folders or read whole logs.
<<KNOWLEDGE>>
## Who decides what

<<DECIDES>>
- **Prices, odds, real money:** ask the user, always.
- **Publishing, pushing, uploading, deleting, changing a permission, buying:** ask the user each time, until a decision here says otherwise.
- **Locked decisions** ([[Decision Log]]) stand until the user changes them. If one is in the way, say so and propose a new decision that replaces it.

A permission from another project does not count here.

## Honesty

- Mark everything you filled in yourself with `> [!guess]`, so nobody takes it for a decision later. The user's words stay as they wrote them, in quotes.
- When a note is vague or contradicts another, say so. Log the question with your recommended answer.
- Say what you checked and what you did not. "Works" means you ran it. For a look: "rendered, the user judges by eye".
- You can read images. You cannot watch video or hear sound: work from frames, times and the user's words, and name that as the source.
- Look up how the engine behaves in its documentation or by trying it. Never make up an asset id, a limit or a fact about another game.
- Other games give ideas. Their names, art, characters, sounds and texts are not copied.

## Folders

| Folder | What is in it |
|---|---|
| `00 Inbox` | New drops from the user. Sort them: [[Inbox]] |
| `01 Vision` | [[Game Pillars]], [[Art Direction]], [[Taste]], [[Anti-Slop Checklist]] |
| `02 Design` | [[Core Loop]] and the game's systems<<TYPE_LIST>> |
| `03 References` | Other games and pictures, and what we take from them |
| `04 Decisions` | One note per settled choice, indexed in [[Decision Log]] |
| `05 Open Questions` | [[Open Questions Log]], [[Resolved Questions]] |
| `06 Technical` | [[Technical Notes]], [[Known Problems]] |
| `07 Roadmap` | [[Current Focus]], [[Idea Parking Lot]] |
| `08 Sessions` | How sessions work: rules, tasks, reports, tools |
| `99 Archive` | History. Nothing in it is current. Move things here instead of deleting them |

## Writing notes

- One idea per note, and only when there is something to say. Copy the matching file in `Templates/`.
- `status` is one of `idea`, `draft`, `designed`, `locked`, `implemented`, `cut`; hubs and logs use `active`.
- Names in Title Case. Decisions `DEC-0001 - Short Title`. Reports and tasks `YYYY-MM-DD - <session> - <Topic>`.
- A rule stands in one place. Elsewhere, link to it.
- Afterwards run `python -I "08 Sessions/Tools/vault_check.py"` and fix what it finds.
<<STORAGE>>
