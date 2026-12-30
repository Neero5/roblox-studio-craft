# roblox-studio-craft

A Claude Code plugin that turns a simple Roblox UI mockup (plus a prompt, and references when useful) into a **professional, on-identity UI: layout, look and motion**, for any Roblox game, instead of generic "AI slop", and builds **professional Roblox VFX** (abilities, hits, auras, reveals, cutscenes) sized and timed for how often they play. It also designs **sound effects** in the style of games you name, in layers, and lets you pick them by ear, and tunes **game feel**: animation, effects, sound and camera on one timeline, makes and checks **body movement**, and runs **design tournaments**: several designers, one shuffled page, you pick. It also designs, builds and checks **3D models**: creatures, characters and buildings, from the first rough body to the part in Studio. And one skill stands above the others: **game making**, which decides what gets made, in which order, and how you know it is fun.

It is built from real reference clips: each clip is turned into frames and measurements (`tools/extract.py`), torn down into a note (`evidence/`), and the rules distilled from them are ruled on by the owner before they enter a skill.

## Install (once per computer)
In Claude Code:
```
/plugin marketplace add Neero5/roblox-studio-craft
/plugin install roblox-studio-craft@roblox-studio-craft
```
Update later with `/plugin marketplace update roblox-studio-craft`.

## Call a skill by its full name
Plugin skills are namespaced: `/roblox-studio-craft:game-vault`, `/roblox-studio-craft:roblox-game-making`, `/roblox-studio-craft:roblox-ui-design`, `/roblox-studio-craft:roblox-vfx`, `/roblox-studio-craft:roblox-sfx`, `/roblox-studio-craft:roblox-game-feel`, `/roblox-studio-craft:roblox-animation`, `/roblox-studio-craft:roblox-models` and `/roblox-studio-craft:roblox-tournament`. Start a request with one of these to load the skill for certain.

## Optional: SyphoDev's VFX tools
The VFX skill can use the simulator, textures and Blender scripts from https://github.com/SyphoDev-yt/roblox-ai-skills (free licence; credit SyphoDev). Clone it anywhere and put its path in the game's profile ("External VFX tools"). Do NOT run its `install.sh` as is: it installs unnamespaced `roblox-vfx` and `roblox-ui` skills that would compete with ours. If you install it, delete those two folders from `~/.claude/skills` afterwards.

## Ready-made prompts
- `prompts/improve-vfx-category.md`: improve every effect of one category (win effects, abilities, pickups...): audit first, then build only what you pick.

## Use in a game
Copy `templates/project-profile.md` into the game's repo (for example `docs/ui-profile.md`), pick a genre profile and fill in the theme vocabulary. The skill reads it first.

## Layout
- `skills/game-vault/` asks a few questions, then creates an Obsidian vault for a new game: `scripts/create_vault.py` builds it from an answers file, `assets/` holds the notes and the vault's own tools
- `skills/roblox-game-making/` the whole game: identity, loop, fun, kits and enemies, economy, first minutes, balance, playtests, what the owner refused; rules G1 to G12 (adopted)
- `skills/roblox-ui-design/` the skill: `SKILL.md` (mockup to UI, build, audit) + `references/` (layout craft, core rules, the owner's picks and refusals with rules U1 to U8 (adopted), genre profiles, Roblox recipes, the opt-in full review loop)
- `skills/roblox-vfx/` the VFX skill: `SKILL.md` (design, build, audit an effect) + `references/` (rules X1 to X24 (adopted), the owner's picks, frequent and rare tiers, Roblox VFX recipes)
- `skills/roblox-sfx/` sound effects: one moment, a whole set, or an audit; style first (measured from games that sound right), rules S1 to S10 (adopted)
- `skills/roblox-game-feel/` one timeline per action; rules J1 to J15 (adopted)
- `skills/roblox-animation/` body movement: what really plays, make one, build it in; rules M1 to M9 (adopted)
- `skills/roblox-tournament/` asks what is needed (movement, effects, sound, shapes and names), how big and where to stop, then brief, versions, one shuffled page, picks, and a list of what is still missing
- `skills/roblox-models/` creatures, characters, buildings: body studies, building by script in Blender, parts and joints, the traps on the way into Roblox; rules F1 to F12 (adopted)
- `references/owner-taste.md` the owner's taste over several games, read by every skill
- `evidence/<area>/` teardown notes per clip, key frame sheets in `media/`, the owner's verdicts
- `tools/extract.py` clip -> contact sheets, motion graph, frame strips, bursts (needs ffmpeg, Python, Pillow, numpy)
- `tools/sfx.py` index a sound library, render layered sounds, measure them, put them on a clip, build a page to pick by ear
- `tools/pick_page.py` a page to pick from: films, sounds, pictures; shuffled, or new against today
- `tools/check_moves.py` checks movement files: loops that jump, joints that turn too far
- `tools/check_model.py` checks a `.glb` before the upload and moves its colours to the scale Roblox expects
- `templates/` teardown and project-profile templates
