---
name: roblox-animation
description: "Roblox body movement: design, build or audit animations of characters, monsters and moving objects (attacks, walk, idle, stunned, beaten, arrival), as code-driven rig movements or uploaded animations. Timed to the real numbers of the skill. Not for UI tweens or particle effects."
---
# Roblox animation

Goal: with the sound off, no effects and the camera of the game, you see **which** attack is coming, **when** it hits and **how heavy** it was.

**Status:** written on 2026-12-26 with the owner's yes to having this skill. Behind it are five attack movements of one giant and three boss arrivals, all accepted at first sight (`evidence/animation/verdicts.md`). The rules M1 to M9 were written by Claude and adopted by the owner on 2026-12-27 ("They all sound right"). Nothing of it has been tried in a round yet. His rulings in the game beat them.

## Cost rules (always)
- **Light by default.** No subagents, no whole character unless he asked for it. One movement, one film, one round of fixes.
- **Do not open Studio while another session uses it.** A movement can be written, checked and filmed without it.
- **Ask before** uploading an animation, or replacing a movement he has lived with.

## Step 0: read the game
1. The owner's rulings and `../../references/owner-taste.md`.
2. The skeleton: joints, what hangs on what, which way is forward, the rest pose.
3. The config of the skill: warning, hit, end, reach. **Copy the numbers.**
4. The code that plays movements. Two questions: what is laid on top of every movement (leaning, sinking, looking at something), and which parts are kept in place by code?

## Mode A: what really plays (start here, it is cheap)
Make a table out of the code, not out of the notes: skill, movement it plays, **own or borrowed**. Borrowed ones hide well. One monster attacked with its own death animation, and three orders shared one gesture, and nobody had written it down. Rank by how often it is seen. Do not edit. He picks.

## Mode B: make a movement
1. **One sentence** of what the body does, with a verb that no other skill of this character has: rears up and falls, cracks like a whip, loads like a catapult, stamps.
2. **The timetable:** duck, wind up, hang, hit, settle, rest, each with its second. The hit is the game's number.
3. **Write it** as a function of time (`references/movement-files.md`), big parts first: body, then limbs, then what hangs on them.
4. **Look at 8 to 12 frames from the game's camera,** with the frame of the hit among them. Fix. Twice at most.
5. **Check the file:** `python -I tools/check_moves.py moves.json`.
6. **Film it next to what plays today,** same effects, sound and camera. The owner judges the body. Offer half speed: many attacks last under a second.
7. **Say your weakest point,** and that it has not been in a round.

A whole set, or a new style: offer a tournament (`../roblox-tournament/SKILL.md`).

## Rules
- **M1 Every skill has its own movement.** Never the death, the stun or another skill's gesture. Two skills may share a walk.
- **M2 One outline each.** Fill the wind-up poses black, at thumbnail size, from the game's camera. If two of them can be mixed up, change one.
- **M3 The hit is one frame,** the one in the config. Body, effect and sound meet there (J2, X16).
- **M4 Down before up, back before forward.** A heavy body ducks, winds up, **hangs for a blink,** and falls faster than it rose. Then it goes a little too far and comes back.
- **M5 Not everything at once.** Loose parts follow 0.02 to 0.1 s later, one side before the other. Only at the hit is everything down together.
- **M6 From rest to rest.** A movement begins and ends in the rest pose, or in the first pose of the one that follows. The way back is part of it, so the code has nothing to patch.
- **M7 What is thrown leaves the body.** Measure where the hand or lip is at that second and start the thing there.
- **M8 A state is a pose.** Tired, stunned, lying there: seen on the body at a glance (T7), and still as large as what players have to hit.
- **M9 It stays in the picture.** The highest pose fits the game's camera. It may leave the picture for a moment, never at the hit. It does not hide the player it threatens. Only playing can settle the second half.

## Into the game
Which movement plays when, as a table in the game's own numbers ("0 to hit onto 0 to 0.5"). Then what in the code works against it: a layer that sinks the body, a part that is held in place, a mix that cuts off the hang. Details: `references/movement-files.md`.

## Report
What to look at first, the weakest one, which numbers came from the config, and what nobody has tried.

## Reference files (load only when needed)

| File | Load it when |
|---|---|
| `references/movement-files.md` | Writing, checking or building in a movement. |
| `../roblox-game-feel/SKILL.md` | The movement has to land together with effect, sound and camera. |
| `../roblox-tournament/SKILL.md` | A whole set or a new style. |
