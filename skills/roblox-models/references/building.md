# Building a model by script

What worked: Blender without its window, driven by Python. The script is the model. Change a number, build again, take the same pictures. It also means that a second computer can build the same thing.

## The shapes
| For | Method | Watch out |
|---|---|---|
| Flesh, tar, stone, limbs that melt together | **Distance fields:** balls, capsules and rounded boxes blended with a soft minimum, then turned into a mesh | Too smooth looks like soap. Push folds, ridges and wrinkles along the way the body bends |
| Armour, scales, roof tiles | **Plates** laid one by one, each with a thickness and an edge, overlapping like tiles | A plate without thickness disappears from behind |
| Horns, claws, thorns, branches | **Tubes along a curve** with a radius that shrinks. 5 to 7 sides are enough | A perfectly round, even tube looks like a cable. Vary the radius a little |
| Crystals, broken stone | Prisms with a slanted tip, every facet its own tone | Some have to be broken |
| Houses | Rows of stones and slates, each its own small block, on the pattern of the studs | Whole studs on every stone, or the pattern looks cut |

**Big, middle, small.** Get the outline right with the big shapes alone. Middle shapes say how it is built. Small ones go where the camera and the eye rest: face, hands, the edge that is lit. Leave quiet areas between them.

**Not perfectly even** (X12). Every scale, tooth and brick differs a little in size, angle and tone.

## Colour
- **Painted into the points of the mesh.** One stud picture that repeats is multiplied on top, so one small texture serves the whole game.
- Darker below and in the gaps, lighter on top and on edges. It reads even in flat light.
- The darkest dark is not black, and unlit parts are darker than you think: otherwise nobody can tell lit from unlit by day.
- Look at it at every time of day the game has. Light changes hue: magenta turns red at dusk.

## Parts and joints
- **List the parts first,** from what has to move: body, jaw, upper arm, forearm, hand. Then sculpt.
- Each part's origin is its joint. Write the joints into a small file beside the model as well, because Roblox does not keep them (`into-roblox.md`). For each part: name, joint, what it hangs on, middle, size, triangles, whether it glows, in which state it is seen.
- Left and right may share a mesh. The state of one never depends on a copied name such as `Blade.001`.
- **What bends** (tail, wave, long arm) needs bones: at most four for a point, their shares add up to one.
- **Try the extreme poses early,** in grey: arm all the way back, jaw open, head turned as far as it goes. Measure where parts run into each other. **Long limbs bend in wide, open curves** (his words about an arm: "it bends way too much"). If the shape only works with a sharp fold, add a joint or change the shape. Looking is not enough: a head sat inside a drum by a hair, and only the numbers showed it.

## States
A building or a character is one model with parts that are shown and hidden, not three models.
- Names say the state: `Roof`, `RoofDamaged`, `Rubble`. The list beside the model says which are seen when.
- **What can come off is a part of its own,** with a real hole behind it, and something dark or furnished in the hole.
- Big buildings are **stacked from floors**: ground, middle, roof, and an open top that shows rooms. So they can lose one floor after another.
- What lies on the ground stays there when the rest moves.
- From the game's camera, whole, damaged and fallen are three different pictures.

## Sizes that worked in one game
Seen from high above, at most two giants on the street. They were accepted by eye. **None was measured on a phone.** They are a start, not a rule. The file of a building holds all its states, so it is about twice what is seen at once.

| | Triangles | Parts |
|---|---|---|
| A giant | 15,000 to 60,000, two up to 78,000 | 16 to 68, or 2 to 6 when bones bend it |
| A player's character | 9,000 to 12,000 | 7 to 14 |
| A small helper, a turret | 2,500 to 3,200 | 10 to 13 |
| A small house, whole | 2,300 to 2,700. Its rubble 650 | 9 seen at once |
| A big building, whole | 4,000 to 6,500 | about 10 seen at once |
| 54 buildings in one square | 149,000 | 483 |

Saving: first the undersides and backs nobody ever sees, then the number of sides on tubes, then small plates far from the camera. The outline last.

## The pictures
- The real street, the real camera, a soldier and a house for size. Never a lonely model on grey as the only picture.
- **Draw faces from one side only,** as Roblox does. It shows holes that Blender hides.
- Show it turning, or from eight directions, before you call it finished. A hole in a cheek was found that way.
- Say in the picture what is a stand-in.
