---
type: ui-profile
---
# <Game name>: UI profile (read by the roblox-ui-design and roblox-vfx skills)

**Identity:** <the UI's world in a few words a player could say, e.g. "red ninja clan", "marble sculpture studio"; not adjectives such as "clean" or "modern", not just the genre>
**Benchmark (optional, one game at most):** <a successful game whose execution to match> / **Principles borrowed:** <anchors, restraint, type, timing, hierarchy, in words. Never its art, logos, icon sets, exact layouts or trade dress>
**Genre profile:** <simulator | premium | rpg | horror | competitive | cosy | ...> (see the skill's `references/profiles/`)
**Audience and pace:** <who plays, how often panels open, session length>
**Signature motif (L8):** <one motif from the game's name or premise and where it appears>
**Primary action and back/close positions (L4, L5):** <e.g. primary bottom right, close top right>
**Theme vocabulary (where effects come from):** <materials, objects, motifs: e.g. marble, wood, chisel dust, confetti>
**Refused effects (off-theme):** <e.g. glitch, scramble text, neon>
**Generic tells kept on purpose:** <a tell from the genre profile's list, with the reason from the identity; or "none">
**Reduced Motion:** <what stays, what goes>
**Existing motion tokens:** <path to the game's motion table, e.g. a UIKit.MOTION module, and its values>
**Overrides of the genre profile:** <rule id: new value, with the owner's reason>
**References folder:** <path to this game's own references, e.g. an Obsidian vault folder of rated clips and stills; the skills open these BEFORE the plugin's shared library>
**Style guide / decision log:** <paths in the game's repo>

## VFX (read by the roblox-vfx skill; delete if the game has no effects)
**VFX quality levels:** <e.g. Full / Low / Off, what each drops, where the setting lives; or "none">
**Existing VFX modules and templates:** <paths: the effect table, the player module, the templates folder, the trigger remote>
**Frequent effects (compact, about 1 s, no screen-level layers):** <e.g. basic attacks, hits, pickups>
**Rare or cinematic effects (may go big; shake and impact frames at the peak):** <e.g. ultimates, hatches, win moments, cutscenes>
**Hue system:** <hue per element or rarity if the game has one, e.g. ice = pale blue, Legendary = gold; or "one hue family per effect">
**Auras and transformations:** <e.g. power-fantasy game: visible to everyone, always active, may be large; or: kept near the character's size>
**External VFX tools:** <path to a local clone of SyphoDev's roblox-ai-skills, if installed; or "none">
**Reduced Motion for VFX:** <e.g. no shake, no inversion, loops stopped, bursts kept>

## Sound and game feel (read by the roblox-sfx and roblox-game-feel skills; delete if not needed)
**Sound world:** <materials and character in a few words, e.g. "toy plastic and rubber in an empty office, slightly worn tape">
**Sounds right:** <a game whose sounds fit, and where a recording of it is>
**How real:** <like the real thing | exaggerated but physical | pure cartoon>
**Never sounds like:** <e.g. casino slot machine, orchestral trailer, gore>
**Loudness ladder:** <default: interface quietest, then small, medium, big, one rare moment on top; or your own>
**Sound code and table:** <path to the sound module and the list of ids; Sound objects or the newer audio objects>
**Picked sounds (frozen):** <path to the list the owner chose by ear>
**Source folders and licences:** <local sound libraries, each with its licence; never inside a public repo>
**Weight of the world:** <e.g. heavy and slow; snappy and toy-like>, **hit pause:** <none | heavy hits only | every hit>
