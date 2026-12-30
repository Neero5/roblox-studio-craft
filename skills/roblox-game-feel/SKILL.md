---
name: roblox-game-feel
description: "Roblox game feel (juice): make an action land by putting animation, hit pause, camera, effects, sound and UI on one timeline. Use for attacks, hits, pickups, landings, doors, deaths and rewards that feel weak, floaty or late, or to audit them. Not for designing the effect, the sound or the screen itself: those have their own skills."
---
# Roblox game feel

Goal: the player does something and the game answers, at once and with the right weight. Most weak actions are not missing an effect. Their parts arrive at different moments. This skill owns **when** and **how much**; `roblox-vfx`, `roblox-sfx` and `roblox-ui-design` own what each part looks and sounds like.

**Status:** J1 to J8 were written by Claude and adopted by the owner on 2026-12-27 ("They all sound right"), J9 to J15 on 2026-12-30 ("Add all seven"). The starting numbers in this skill are still guesses. Rulings in the game and rules X1, X2, X6 of the VFX skill beat them.

## Cost rules (always)
Light by default, no subagents unless asked. Change timing before adding anything. One action at a time, then the owner plays it.

## Step 0
Read the game's profile (weight of the world, Reduced Motion, quality levels), the owner's rulings, `../../references/owner-taste.md` once, and the code that runs the action: who starts it, what the server confirms, where animation, effect, sound and camera are called. Draw the timeline **as it is now** before proposing anything.

## The timeline

Everything counts from **contact (0 ms)**. Write one row per part, for the action as it is and as it should be:

| Part | At | Length | Owner skill |
|---|---|---|---|
| Input answered (pose, sound or light) | the frame of the press | | |
| Tell (wind-up, rising sound) | -300 to -100 | | animation, sfx |
| Contact flash and attack of the sound | 0 | 30 to 70 | vfx, sfx |
| Hit pause on attacker and target | 0 | `references/timing.md` | here |
| Target reacts (flinch, squash, knockback) | 0, moving after the pause | | animation |
| Burst, debris, body of the sound | 0 to 50 | 200 to 300 | vfx, sfx |
| Camera | 0 | 100 to 400 | here |
| Number, bar, HUD | 0 to 80 | | ui |
| Tail, settle | from 300 | to about 1000 | all |

## Rules
- **J1 Answer the press at once.** Something visible or audible on the same frame, on the player's own screen, before the server has replied. The server decides the damage, never whether the button felt pressed.
- **J2 One contact frame.** Flash, sound peak, pause and flinch share it, within one or two frames (about 30 ms). Fix this before adding anything.
- **J3 Weight is contrast.** A heavy hit needs light ones beside it. Make a ladder of three or four sizes and give each action one.
- **J4 Spend by frequency.** What happens every second stays small and never moves the camera (X1, X2, X6).
- **J5 The target sells the hit.** If only one thing may be added, make the victim react.
- **J6 Never take control for long.** A pause or shake that makes a player miss their next move is a bug. In a game with many enemies, pause the two bodies, not the world.
- **J7 End clean.** Things overshoot and settle. Nothing stops dead, nothing lingers into the next action.
- **J8 Still clear with it off.** No shake, no flashes, no sound: the player can still tell what happened.

How to build J9 to J15: `references/answers.md`. Read it for blocks and parries, enemy warnings, aimed skills, combos, carrying, and any audit.
- **J9 Holding works, timing is the bonus.** A perfect block needs a new press, works every time, and cannot be got by tapping.
- **J10 A warning keeps its length.** Enemies may get faster; the time to react does not shrink.
- **J11 A press does what it shows.** What will happen, and where, is visible before the press. Pointing at a body means that body.
- **J12 Answer no as well.** A hit that cannot work says so. Silence reads as a bug.
- **J13 Heavy is not slow.** Weight goes into pose, sound and cost first, into speed last.
- **J14 One early press is kept, and cancelling never speeds up the chain.** Measure the chain in the running game.
- **J15 No silent actions.** Everything the player does, and everything that becomes ready or ends, gets an answer, sized by J4.

## Modes
- **Design or fix one action:** the two timelines, the size on the ladder, then the change with the most effect first. Code patterns: `references/timing.md`. Hand the look and the sound to their skills with the row's time and length as the brief.
- **Audit a game:** list the ten most frequent actions and the five most important ones. For each: size on the ladder, what is missing, what is late, one fix. Then list the actions with no answer at all (J15). Do not edit; the owner picks.
- **After a skill was changed:** go through its movement, effect, sound, voice, warning and icon. For each: still fits, needs a new time, or shows something the skill no longer does. Hand the owner the list. Things made for the old skill go on playing without any error, so nobody notices.

## Check
Capture the contact frame and the two around it: flash, flinch and pause together? Read the sound's `peak_at` and add its start time: within 30 ms of contact? Do the action ten times in a row: still good? Reduced Motion on: still clear? Then say what only playing can tell: weight, rhythm, annoyance.

## Report
The change in one line, the timeline before and after, what the owner should do ten times in a row.
