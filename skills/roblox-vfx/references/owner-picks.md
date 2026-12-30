# What the owner picked and refused in effects

Read this in Mode A for a rare version of an object, a reveal, a danger area or the mood of a place. Evidence with his quotes: `../../../evidence/vfx/verdicts.md`, rulings 9 to 15. A ruling in the game you work on beats everything here.

**[W]** his words. **[P]** read out of his picks. **[C]** Claude's working-out or one game's numbers: a start, not a rule. **X20 to X24 are proposed and wait for his ruling;** say so if you rely on one.

| Refused | Picked instead |
|---|---|
| Rare = the same object with a coloured outline [W] | The whole surface changes (X20) |
| A flat box on the floor as a sight or danger area [W, a friend] | The true edge, cut by walls (X23) |
| An obstacle that appears from nowhere [W, a friend] | A thing of the place that warns first: a shutter rattles, then drops |
| Popup words that "look pretty flat currently and not exciting" [W] | Words with weight: they land with the beat they name |
| A camera cut and zoom in a loop that plays every half minute [W] | The same effects without the camera (X1) |
| Stand-in parts where a picked page showed detail [W] | The picked page, rebuilt (X24) |
| Flat cut paper, three times out of three, in a serious game [P] | Solid, heavy, broken pieces |

## X20, X21: a rare version of an object
1. **One recipe per rarity, fed by the object's own colours.** Sort its colours from light to dark and map them to the recipe's colours in the same order, so that the shape still reads.
2. **Every recipe has its own pattern and its own movement.** Four that were accepted together: black light with a flicker every few seconds; bad television reception with short jumps; black with a third of it gold; dark stone with glowing seams and a few floating shards. Test them in greyscale: still four different things?
3. **Solid stays solid.** A glowing surface that turns see-through reads as a fault.
4. **It moves rarely.** A flicker every 2 to 5 s is noticed; a constant one is noise (X2).
5. **Walk it through every state** (X21): on the ground, in the hand, in storage and back, on show, dropped, traded, after rejoining, on another player's screen. The rare look must come from the item's data, never from where it was last drawn.
6. **Budget** [C]: moving surfaces on the nearest six within 60 studs, the rest stands still. `SurfaceAppearance` maps could not be swapped at runtime in that project **(verify)**: prepare the versions in edit mode and clone. Reduced Motion: the pattern stays, the movement goes.

## X22: a reveal
The order he wrote himself, as beats:
| Beat | The player learns | On screen |
|---|---|---|
| 1 | something is in there | the container opens around the player, where they stand, not in a separate room |
| 2 | its outline | a dark figure only |
| 3 | how big | the size word lands, and in the same moment the figure grows to it |
| 4 | how rare | the burst of that rarity, the surface changes |
| 5 | what it is | now the light, the object, its name, its odds |
- Each beat is a small impact shape (X3), each a little stronger than the last. The rarest thing opens last when there are several; common ones ripple through quickly.
- The odds ("1 in x") are part of the show, "what makes this exciting to open" [W]. They must be the true odds.
- Skip is always there. Skipping never costs anything.
- Seen often: beats 1, 4 and 5 without camera work.

## X23: a danger area
- Compute the edge from the rule itself (rays from the eye, the real hit shape), stop it at walls, and draw that. An area that is nicer than the truth kills players who believed it.
- Readable on any floor [C]: three bands, dark outside, the danger colour, a pale core. Little colour on the floor inside.
- Give every state its own look: calm, noticed, hunting, searching (broken line), off.
- Every attack that hurts warns in the same language. One without it was reported at once: it "needs the red foreshadowing box as well, just like the other 3" [W]. See also X18 and X19.

## X24: from the page to the game
Before saying "built": the same moment, the same camera, page and game side by side. List every difference. If something is only a stand-in, say so in the first sentence, not in the last.

## The mood of a place
- "just been worked in yet long abandoned" [W]: half of the small things say *a minute ago* (a cup that steams, a chair turned away), the other half *years ago* (dust, a stopped clock).
- "less empty" [W]: small things between the big ones, and variation where the same thing stands twice (T5).
- Dark places are truly dark, so that a torch has a reason [P]; safe places are not blinding.
- Coloured light needs about 1.7 to 2.9 times the brightness of white to light a floor equally, and too much of it washes out pale walls [C]. Set each colour by eye against a white one.
- **Detail levels:** high adds "just little realistic touches here and there" [W]. Low takes away beauty, never information: warnings, sight areas and darkness stay equal. Measure first; a cheap touch belongs in both.
- What a player carries: the pose holds still while the legs run [W], and a big load turns see-through for the one who carries it [P].
