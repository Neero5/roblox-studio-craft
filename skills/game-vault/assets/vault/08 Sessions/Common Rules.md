---
type: tech
status: active
tags: [sessions]
---

# Common Rules

[[CLAUDE]] says who decides and how to stay honest. This note says how a session works.

## Start
1. The top of [[Current Focus]]. Your task note, if there is one, and what it links.
2. The latest report on the same topic in `08 Sessions/Reports/`.
3. Say in one or two sentences what you will do, then begin. No task given: say where things stand and ask what is next.

## Keep it light
Everything you read is sent again with every later step.
- Search first, then read the part you need. Never a whole log or folder.
- Look at pictures only when the task needs them.
- Change lines with an edit instead of rewriting a file.
- Shared notes ([[Current Focus]], the logs): read again right before you edit.

## Tools, in `08 Sessions/Tools/`
| Tool | For |
|---|---|
| `vault_map.py <words>` | find notes, one line each |
| `add_question.py` | a new question with the next number |
| `record_decision.py` | decision note, log row, answered question, all in one go |
| `vault_check.py` | broken links, missing properties, notes grown too long |

Run each without arguments for its help (`vault_check.py` just checks). Start them with `python -I`.

## Finish
1. Real work gets a report from `Templates/Session Report Template.md`: asked, done, run, **not** checked, to decide.
2. Rewrite "Where things stand" in [[Current Focus]] and add one line to its log.
3. Their choices go into [[Decision Log]], their likes and dislikes into [[Taste]].
4. Tell the user in two or three plain sentences.

Keep the report current while you work: your context may be cleared, and the report is all the next session has.
