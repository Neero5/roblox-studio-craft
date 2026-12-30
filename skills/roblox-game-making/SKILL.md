---
name: roblox-game-making
description: "Roblox game making, the cornerstone skill: use when starting, planning, steering or reviewing a whole Roblox game or one of its systems. Ideas, identity, pillars, core loop, what makes it fun, kits and enemies, progression, economy, prices, first minutes, balance, playtests, scope, what to build next. Also when a game feels boring, repetitive, unfair, grindy or pay to win. Not for the look of one screen, effect, sound or model: those have their own skills."
---
# Roblox game making

Goal: a game people want to play again, made in an order that shows early whether it is fun. This skill owns **what** gets made, **in which order** and **how you know it is good**. The sibling skills own how each part looks, sounds and moves.

**Where it comes from:** about 680 decisions the owner took in three games: a stud horror collecting game, a round-based game of giants against soldiers, an open world RPG. Quotes: `../../evidence/game-making/verdicts.md`.
**Status:** G1 to G12 were written by Claude out of those decisions and adopted by the owner on 2026-12-30 ("All the new rules sound good to me"). The numbers in the references are still starting points. A ruling in the game you work on beats them. In the references, **[W]** is his word, **[P]** read out of his picks, **[C]** Claude's working-out.

## Cost rules (always)
- Light by default. No subagents unless he asks. A question about one system gets an answer about that system, not a new plan for the game.
- Ask before anything that takes long: a whole design round, a simulation, several directions.

## Step 0: read the game (once per session)
1. Its rules file, pillars, decision log and current focus (a vault or `docs/`). **What he decided is locked until he changes it.** Never decide again in silence; if you disagree, say so in one line.
2. `../../references/owner-taste.md`, once.
3. What really exists: the code, not only the notes. A design note that says "built" may mean plain boxes.
4. Nothing written down yet? Start at stage 1 below, and write down each answer as you get it.

## Which reference
| He asks | Load |
|---|---|
| A new game, a plan, what next, how to run the work | `references/workflow.md` |
| Is this fun? It is boring, repetitive, samey, lacks a loop. A new mode, floor, map | `references/fun.md` |
| A character, class, skill, enemy, boss | `references/fun.md`, section Kits and enemies |
| Too hard, too easy, a card is useless, play feedback came in | `references/balance.md` |
| Prices, currencies, rewards, rebirth, odds, first minutes, keeping players | `references/economy.md` |
| Any proposal at all, before you show it | `references/refused.md` |

## The order of work
Do not go on while the gate is open. Details and what to hand over: `references/workflow.md`.
| # | Stage | Gate |
|---|---|---|
| 1 | **Identity:** one sentence, the game he loved that it comes from, 3 to 5 pillars | He says yes to the sentence |
| 2 | **Root loop:** one round or trip on paper, with seconds | A child can repeat it after hearing it once |
| 3 | **Grey boxes:** the smallest playable piece of that loop | He has played it and wants another go |
| 4 | **Depth:** variety, kits, enemies, choices, one at a time, still in boxes | Each stays only if the round is more fun with it |
| 5 | **Look:** drawn or mocked, picked, then built (sibling skills) | He picked it; the game matches the picture |
| 6 | **Keeping:** progression, economy, first minutes, prices | Simulated, then he signs the table |
| 7 | **Friends play,** then one big polish pass | The list of stand-ins is empty |

## Rules (adopted)
- **G1 Identity first.** One sentence that could not describe fifty other games. Names, rewards and looks follow from it.
- **G2 Proven mechanic, fresh characters.** Take a system people already enjoy. Spend the originality on who you play, what you meet and where.
- **G3 Playable before perfect.** The next question about fun is answered by playing plain boxes, not by another page of design.
- **G4 A prize within half a minute, a bigger one for staying.** A short loop inside or beside the long one. One press starts the next go.
- **G5 Going on changes the play, not only the pay.** Deeper, later or rarer brings another route, rule or danger. A new skin is not content.
- **G6 Every addition brings a decision.** Take its numbers away: is there still something to choose? If not, leave it out.
- **G7 Do not forbid the fun thing, price it.** Best is a price that is also a tool: the loud jump that also lures.
- **G8 Fair means there is an answer.** Every danger can be seen or heard coming and has a way out that can be learned. Nobody loses control of their character twice in a row.
- **G9 Growth is felt.** Twice as strong must look, sound and hit like more. Test the smallest and the largest value side by side.
- **G10 Pay for deeds, not for time or money.** Earned by the objective, never by standing around. Robux buys looks, comfort and a little speed; never the win, never something essential.
- **G11 The first minutes are the best minutes.** Playing within 15 seconds, one line of text at a time, no way to lose, and a first prize that is truly good.
- **G12 It works with one player.** Then with two strangers, then with a full server. Design each count on purpose.

## The fun check (for any proposal, in ten lines)
Answer each with a sentence, not a tick. Two bad answers: rework it before he sees it.
1. What does the player decide here, every how many seconds?
2. How long until the first prize, and until the next?
3. What is different the tenth time?
4. What goes wrong in a funny or exciting way?
5. How does a beginner survive it, and what does a master do better?
6. How do I see it coming, and what is my way out?
7. What would another player see and envy?
8. Alone on an empty server: still good?
9. Can it be farmed asleep, or bought?
10. Remove the numbers: still interesting?

## What he decides, what you decide
**His:** identity, looks, sounds, names, how it feels, prices and odds, publishing, deleting, everything that cannot be undone. **Yours:** code, structure, starting numbers behind a switch, test methods. Take the option you would recommend, mark it as yours, go on.
**How to ask:** plain words, one decision per question, your recommendation first with a reason. Put pictures or something playable beside it whenever it is about looks or feel.

## Report
What changed or what you recommend, in two to six lines. Then: what was checked and how (played by him, by a script, only read), which numbers are your guess, the one thing he should play or decide next.

## Sibling skills
`roblox-ui-design` screens · `roblox-vfx` effects · `roblox-sfx` sound · `roblox-game-feel` one action that feels weak · `roblox-animation` movement · `roblox-models` creatures and buildings · `roblox-tournament` when he wants to choose between finished versions. A map builder skill, if one is installed, makes the place; this skill says what the place must do.
