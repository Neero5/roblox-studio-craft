# roblox-studio-craft

A Claude Code plugin that turns a simple Roblox UI mockup (plus a prompt, and references when useful) into a **professional, on-identity UI: layout, look and motion**, for any Roblox game, instead of generic "AI slop", and builds **professional Roblox VFX** (abilities, hits, auras, reveals, cutscenes) sized and timed for how often they play. Animation and model skills are empty placeholders for now.

It is built from real reference clips: each clip is turned into frames and measurements (`tools/extract.py`), torn down into a note (`evidence/`), and the rules distilled from them are ruled on by the owner before they enter a skill.

## Install (once per computer)
In Claude Code:
```
/plugin marketplace add Neero5/roblox-studio-craft
/plugin install roblox-studio-craft@roblox-studio-craft
```
Update later with `/plugin marketplace update roblox-studio-craft`.

## Call a skill by its full name
Plugin skills are namespaced: `/roblox-studio-craft:roblox-ui-design` and `/roblox-studio-craft:roblox-vfx`. Start a request with one of these to load the skill for certain.

## Optional: SyphoDev's VFX tools
The VFX skill can use the simulator, textures and Blender scripts from https://github.com/SyphoDev-yt/roblox-ai-skills (free licence; credit SyphoDev). Clone it anywhere and put its path in the game's profile ("External VFX tools"). Do NOT run its `install.sh` as is: it installs unnamespaced `roblox-vfx` and `roblox-ui` skills that would compete with ours. If you install it, delete those two folders from `~/.claude/skills` afterwards.

## Ready-made prompts
- `prompts/improve-vfx-category.md`: improve every effect of one category (win effects, abilities, pickups...): audit first, then build only what you pick.

## Use in a game
Copy `templates/project-profile.md` into the game's repo (for example `docs/ui-profile.md`), pick a genre profile and fill in the theme vocabulary. The skill reads it first.

## Layout
- `skills/roblox-ui-design/` the skill: `SKILL.md` (mockup to UI, build, audit) + `references/` (layout craft, core rules, genre profiles, Roblox recipes, the opt-in full review loop)
- `skills/roblox-vfx/` the VFX skill: `SKILL.md` (design, build, audit an effect) + `references/` (rules X1 to X6, frequent and rare tiers, Roblox VFX recipes)
- `skills/roblox-animation/`, `skills/roblox-models/` empty placeholders
- `evidence/<area>/` teardown notes per clip, key frame sheets in `media/`, the owner's verdicts
- `tools/extract.py` clip -> contact sheets, motion graph, frame strips, bursts (needs ffmpeg, Python, Pillow, numpy)
- `templates/` teardown and project-profile templates
