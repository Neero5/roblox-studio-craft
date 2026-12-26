---
name: roblox-models
description: "Roblox 3D models: design, build, split, check and bring in creatures, characters, buildings and props (body studies, sculpting by script in Blender, moving parts and joints, damage states, stud skin, vertex colours, GLB, Studio import). Not for UI, particle effects, or clothing for sale on the Marketplace."
---
# Roblox models

Goal: a shape that is itself from the game's camera, at a glance and in black, that can move the way the game needs, and that looks the same in Roblox as in the picture the owner said yes to.

**Status:** written on 2026-12-27 out of one unreleased game: nine giants, four soldiers, a turret and nine buildings that he accepted, and twelve bodies that he did not take. His words are in `evidence/models/verdicts.md`. Rules marked *his* come from them. F7 widens a remark he made about one monster. The other seven were written by Claude and adopted by the owner on 2026-12-27 ("They all sound right"). **Nobody has measured any of these models on a phone.**

## Cost rules (always)
- **Early and rough beats late and finished.** He looks after the first few rough shapes, not after the last one.
- No subagents unless he asked for them. Blender pictures small while you search, large once at the end.
- **An upload stays in Roblox for good.** Ask first, unless the game's own rulings allow it. Never overwrite a delivered model: give the new one a new name.

## Step 0: read the game
1. `../../references/owner-taste.md` once, then the game's rulings on look, colour and what was refused.
2. **The camera:** tilt, field of view, distance. Set it up in Blender with the true numbers before the first shape.
3. **True sizes:** street, house, player character. Put them into every picture.
4. What the model has to do: which parts move, which states it has (whole, damaged, fallen, awake, beaten), what the code already moves.
5. Which style: stud toy, or detailed with studs as a skin, or no studs. He has asked for each of them in a different game.

## Mode A: a new body
1. **A sentence for each body:** what it is and what it seems to want. No name for a thing that stands in a shop (F1).
2. **Three or four body studies,** clay, no colour, true size, on the real street: once from the game's camera, once from the height of a player. **Stop and let him react.** The one time this step was skipped he saw twelve bodies at once, and all twelve were wrong.
3. **All outlines in black,** the same scale, next to the characters that exist (F3).
4. The chosen one in detail: big shapes, then middle ones, then small ones where the camera looks. Then colour and light.
5. **The sheet:** game camera large, player's height, two or three details, side, back, from above, black shape, every state. On one picture, with one sentence.
6. Cut into parts, set the joints, check the file, bring it in (below).

Several designers for a body: `../roblox-tournament/SKILL.md`.

## Mode B: from an accepted drawing
Build it next to the drawing, in the same views. Say where you left it and why. Turn the grey shape under the game's camera **before** adding detail: from above a crest hides an eye, and a ring hides its own legs.

## Mode C: a set (houses, props, crowds)
Make types, not tints: another roof, other walls, another outline from above. Mirrored copies double them. Every type keeps the same plot, the same part names and the same states, so that the code can swap one for another. Plan the places so that no two alike stand side by side.

## Mode D: check or repair what is there
Run `tools/check_model.py`, look at it in Studio in the game's light, and list what is wrong. Do not rebuild anything he has accepted.

## Rules
- **F1 A being, not an object.** For anything alive: posture, weight, something inside, and you can see where its attention is. If it could be a tool, furniture or a building, it fails. If nobody can say what it wants, it fails.
- **F2 Invented** (*his*). No real animal, no known character. Can you name the animal? Start again. One familiar part, used wrongly, is fine.
- **F3 Black at 100 pixels.** From the game's camera, beside the whole cast, nobody mixes two of them up. It comes after F1, never instead of it: the twelve bodies that failed had perfect outlines.
- **F4 The game's camera first, then every side** (*his*: he looked at the back and found a box). No side is left unfinished, no part ends like a crate.
- **F5 Studs are a skin** in a detailed game (*his*), one even pattern that lies on the shape. In a stud toy game they are the shape.
- **F6 A few parts, made well** (T6). Detail follows how the thing is built or grown: plates overlap, ribs end somewhere, roots come out of something.
- **F7 What makes it alive is always visible** (*his*). It may get smaller. It goes out only when it is beaten.
- **F8 Variation is not a polish step** (*his*). Think of what the camera sees most. From above that is the roof.
- **F9 What breaks has an inside.** Rooms, beds, desks, rafters. He liked the beds best.
- **F10 Look at the outline once with a silly mind,** closed, open, from above and from behind. One design was refused for exactly that.
- **F11 Cut where it moves.** One mesh for each thing that moves by itself, overlapping at the joint so that no gap opens. Glowing parts are always separate. Decide it before the detail.
- **F12 Every colour has an owner.** Check whose it is already, what marks danger, and how it looks to colour-blind players. He may overrule it, then write down that he did.

## Before it goes in
1. `python -I tools/check_model.py model.glb` (`../../tools/README.md`). WRONG is repaired, every note is answered.
2. Read the exported file back into an empty scene: the same parts, places, sizes and colours.
3. **Colours moved to the scale Roblox expects,** exactly once: `--to-roblox`. Without it everything arrives far too dark.
4. The traps with pivots, bones, Neon and painted parts: `references/into-roblox.md`. Read it before the first import of a session.
5. In Studio: next to the picture he accepted, same view, in every light the game has.

## Report
The sheet first. Then triangles and parts, what differs from the drawing, the weakest view, and what nobody has checked: a phone, movement, a round.

## Reference files (load only when needed)

| File | Load it when |
|---|---|
| `references/building.md` | Building a shape by script, parts, joints, states, sizes that worked. |
| `references/into-roblox.md` | Exporting, importing, or when something looks wrong in Studio. |
| `../../evidence/models/verdicts.md` | Designing a new body: what he liked and refused, in his words. |
| `../roblox-animation/SKILL.md` | The model has to move. |
