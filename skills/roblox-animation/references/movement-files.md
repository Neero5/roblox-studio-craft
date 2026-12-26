# Movement files

## Two ways into Roblox
| | Uploaded animation | Played by your own code |
|---|---|---|
| Made with | The Animation Editor, or a script that builds keyframes | Any script; the numbers lie in a module |
| Played by | `Animator:LoadAnimation`, an `AnimationTrack` | Your code writes `Transform` of each joint |
| Good for | Player characters, anything standard | Invented bodies, movements that stretch with the skill's numbers |
| The hit | A named event in the animation, heard with `AnimationTrack:GetMarkerReachedSignal(name)` | The clock of the skill itself |
| Needs | An upload, so ask the owner | No upload |

**The server decides the hit by its own clock** in both. An event in an animation starts sounds and effects, never damage.

## Facts from the documentation (read 2026-12-26, check again before relying on them)
- `Motor6D.Transform` is not replicated. Send what is played, not the poses.
- Changes are applied together after `RunService.PreSimulation`, just before physics.
- An `Animator` in the model overwrites `Transform` every frame, after `PreAnimation` and before `PreSimulation`. To lay something on top, change it in `PreSimulation`.
- For player characters `AnimationConstraint` takes the place of `Motor6D`. It has a `Transform` too.
- Reported on the developer forum, not confirmed: with Server Authority on, `Transform` cannot be changed while an animation plays.

Sources: create.roblox.com/docs, `Motor6D`, `AnimationConstraint`, Animation events; devforum.roblox.com/t/4846108.

## Writing one as a function of time
Python with numpy is enough. The helper that does nearly all of it:

```python
EASE = {"line": lambda u: u, "in": lambda u: u*u, "out": lambda u: 1-(1-u)**2, "both": lambda u: u*u*(3-2*u)}
def keys(t, *ks):
    """keys(t, (0, 5), (.4, 20, "in")): the value at t. The third entry is how it gets THERE."""
    if t <= ks[0][0]: return ks[0][1]
    for a, b in zip(ks, ks[1:]):
        if t <= b[0]:
            u = EASE[b[2] if len(b) > 2 else "both"]((t-a[0])/(b[0]-a[0]))
            return a[1]*(1-u) + b[1]*u
    return ks[-1][1]
```

A heavy blow on one joint, hit at 0.50 (degrees forward): `(0,0) (.10,5) (.30,-24,"out") (.37,-26) (.50,58,"in") (.57,63,"out") (.70,52) (1.08,14) (1.28,-5) (1.5,0)`. Read it: a small duck, up, the hang, down **with "in"** so that it is fastest at the hit, too far, back, once past rest, still.

- The other side of the body gets the same line a little later, but **all of them are down at .50.**
- **A long movement in pieces:** call (goes round), last warning, fall, travel (goes round), lie, get up. Each begins where the one before ends. The travelling piece is made for the speed of the skill, or feet and waves slide.

## The file `check_moves.py` reads
30 steps a second. Each step of a joint: `[x, y, z, qx, qy, qz, qw]`, its shift and turn against the joint above it, in studs. A joint that is missing stands still.
`{"moves": {"slam": {"seconds": 1.5, "loop": false, "steps": 46, "joints": {"Arm_L": [[...], ...]}}}}`

It finds: joints with a missing step, loops that jump at the seam (and it notes where they change speed there), a joint that turns more than 60 degrees in one step (the game may turn it the wrong way round), quaternions that are not one long. It notes one-off movements that do not begin and end at rest.

**Packing it smaller for the game?** Pack one of the movements that already work the same way first, and compare it with the game's own file, byte by byte. Then pack the new ones.

## What works against a new movement in old code
Look for these before saying it is finished:
1. A layer on top of everything: sinking when tired, leaning into a turn. The new movement may need a smaller share of it.
2. A state that lowers the body, and now the movement does it too: it sinks twice.
3. A part held in place by code (an eye that must stay a target). Then its way in the file is ignored.
4. A blend at the start and end that is longer than the wind-up: the hang disappears.
5. Things that start at the middle of the model instead of the hand (M7).
