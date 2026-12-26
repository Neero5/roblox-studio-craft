# Into Roblox

Two kinds of facts here. **Docs:** read on 2026-12-27, check again before relying on them. **Seen:** found out in Studio by sessions of one game between 23 and 26 December 2026, with their own models. An engine update can change it.

## Limits (docs)
- **20,000 triangles for one mesh.** A heavier one is cut down by Studio on import, and then you do not choose what is lost. The limit is for each mesh, not for the whole model.
- At most **4 bones** for a point. No shares on the root. Scale 1 and no turn on bones, root at 0, 0, 0.
- No holes and no surface without thickness are asked for. (Seen: open undersides nobody can see were imported without trouble.)
- **Detail drops with distance** when `RenderFidelity` is Automatic: full below 250 studs, middle up to 500, lowest beyond.
- **Collision:** `Box` is the cheapest, `PreciseConvexDecomposition` the dearest. For fights, plain invisible boxes on the server and the pretty model only on the screens worked well (seen).

Sources: create.roblox.com/docs, Mesh specifications, Meshes, Onboarding for artists.

## The traps (seen)

| What you see | Why | What to do |
|---|---|---|
| **Everything far too dark, reds nearly black** | Blender writes the colours on the points as light values, Roblox reads them as screen colours | `tools/check_model.py in.glb --to-roblox out.glb`, **exactly once.** Twice makes it pale |
| Studs too faint, or colours too dark with the stud picture on | Blender pictures multiplied the studs by 2. Roblox does not | Share the brightening out: part into the painted colours, the rest into the picture. A pale model gets less of it, or its light parts burn out |
| **No studs at all** | The mesh has no texture coordinates | Lay them out before the export, in studs, so that the pattern has one size everywhere. The checker says so |
| A shape that several parts share is too bright | It was brightened once for every part | Touch every mesh only once |
| Painted parts look grey or tinted | Parts arrive in medium grey, and that colour multiplies the paint | Set `Color` to white |
| Darkening with `Color` does nothing | The part has a picture on it. A `SurfaceAppearance` wipes the painted colours | A black `Highlight`, or less light |
| Glowing parts turn yellow, or bleach | Neon adds its own brightness to the paint | Tint them, and compare next to the accepted picture. Keep the extra light weak |
| **A part turns about its middle, not its joint** | After the upload the pivot is the middle of the box | Keep the joints in a file. Store on each part which joint it follows and how far it sits from it |
| Bones bend the wrong way, or land far off | The axes of the bones came in turned half round | Try one bone with one turn first. Wrap each step: `HALF:Inverse() * step * HALF`, with `HALF = CFrame.Angles(0, math.pi, 0)` |
| The front is the back | glTF looks to +z, Roblox to -z | Decide once for the whole game, and write it down |
| Parts have odd names | Parts that share a shape are named after the shape | The wrapper `<name>_Node` still has the right one. Rename them |
| Everything falls when you press Play | Parts arrive loose and solid | Anchored, no collision, no touch, no query, then switch on what is needed |
| Size is wrong | Another unit | 1 unit in the file is 1 stud. Compare the box with the list |

## The order
1. Check the file, convert the colours, read it back.
2. **Ask before the upload.** Look at Asset Privacy first: what goes up is up for good, a bad first version too.
3. Insert it in a test place in edit mode. Compare: number of parts, sizes, lowest point, front, colours against the picture, at every time of day.
4. Set the rules of the parts (white, anchored, Neon, shadows off on glow) with a script that can run again, not by hand.
5. Give each part its attributes: which joint, which offset, in which state it is seen. Hide what does not belong to the first state.
6. Play once. Then count: parts, triangles, draw calls, shadows. The shadows of many small houses were what grew most. Then a phone.

## Hand it over
The model, the list of parts and joints, the converted file, the sheet, the build script, the asset number, and what went wrong. Say which version is out of date. A list of file sums helps when a cloud folder carries it: files have been lost that way.
