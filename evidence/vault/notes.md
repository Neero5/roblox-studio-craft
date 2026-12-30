# What the owner's vaults taught about vaults

Read on 2026-12-31 for the skill `skills/game-vault/`. Four game vaults (not named), a design bible for a fifth game, two older memory vaults, and the LihFolk Vault V2. The owner asked for it: "create a skill that'll directly make claude create a vault for you after a few questions".

**He has not ruled on the skill or its defaults yet.**

## His words
- On old things in the way: "currently I do feel like there's a bunch of junk and legacy bad UI's that clot up our pipeline".
- On cost: "This workflow is often token heavy".
- On size: "How can we optimize the vault without losing any key features?"
- On who decides: "only asthetics choices need me, clear?" The skill's default asks him about rules of play too, because the later vaults do.

## What was found
| Found in | What | In the skill |
|---|---|---|
| all four | the same numbered folders, decision notes, question log, guess marks | kept |
| newest two | `AGENTS.md` is a full copy of `CLAUDE.md` | pointer only |
| newest | nine role briefs on the first day, none started that day | roles only when work waits |
| newest | the focus note says of its own first part that it is old, one day later | "Where things stand" is rewritten |
| second newest | the focus note has 8,581 words | the checker complains above 1,500 |
| second oldest | two sync programs on one folder, a saved picture vanished; which one took it is not proven | one program, and a warning before creating |
| second oldest | no history, so nothing could be deleted | archive, or git outside a sync folder |
| oldest | measured: long sessions cost most, reading files was 52% of tool output, the question log was the most-read file | search and add tools, lean start |
| second oldest | three models named in three weeks | the model stands in one place |
| design bible | ratings from 1 to 5, a low one had to say what to avoid | `Taste` with a list of refusals |
| LihFolk Vault V2 | a short router, an index of symptoms, labels for how a fact is known, "common mistakes" and a checklist in each note | reading table, `Known Problems`, the labels, the closing sections |

From LihFolk only the way of organising was taken: no text, picture or tool. Its licence forbids passing those on.

## Tested
The script made three vaults (one session, several roles, almost no answers): no broken links, every tool ran, a second run on the same folder was refused. Not tested: the interview with a real person, and a real game started from such a vault.
