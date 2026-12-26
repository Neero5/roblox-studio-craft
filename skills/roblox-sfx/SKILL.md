---
name: roblox-sfx
description: "Roblox sound effects: design, build, fill or audit them (abilities, hits, UI clicks, pickups, doors, monsters, ambience loops, sound for a VFX or gameplay clip). Finds the style first (from recordings of games that sound right), builds in layers, measures, and gives you a page to pick by ear. Not for music or voice acting."
---
# Roblox sound effects

Goal: every sound belongs to its action and its game, lands on the exact frame, and still pleases on the hundredth play. **You cannot hear.** Measurements catch faults (clipping, clicks, lateness, a hit with no weight); they never say a sound is good. The owner's ears decide, so every job ends with something to press play on.

## Cost rules (always)

- **Light by default.** No subagents unless the owner asks. One recipe, one render, one round of fixes, then their ears.
- **Small requests get small answers.** "Make it deeper" is one changed number in the recipe.
- **Ask before** uploading to Roblox, buying anything, or starting on a whole game's worth of sounds.

## Step 0: read the game (once per session)

1. The profile (`docs/ui-profile.md` or a file with `type: ui-profile`), its Sound block first: the sound world in a few words, what is refused, the loudness ladder, where sounds are played from. Missing? Draft it from `../../templates/project-profile.md` and ask in ONE short round.
2. **The owner's rulings win.** Sounds they already picked are frozen. Find the list of what is silent and what has a sound; if there is none, make it by reading the code (Mode B).
3. The game's existing sound code. Use it; never add a second sound system beside the first.
4. **The owner's taste.** Read `../../references/owner-taste.md` once: what he has said and picked over several games. The game's own rulings beat it.
5. Tools: `ffmpeg`, Python with numpy and Pillow. Commands: `../../tools/README.md`, section sfx.py.

## Pick the mode

- **A: one moment** (an ability, a clip, a boss attack, a cutscene).
- **B: a set** (fill a game's silent actions).
- **C: audit** what is there.

## Find the style first (adopted by the owner, 2026-12-23)

Do this once per game, before any set, and before a single moment in a game with no picked sounds. **The best of three wrong ones is still wrong:** the first full set for a stud game was 45 layered recordings, he picked from it, and then refused the lot as "a bit too realistic".

1. **Ask which game sounds right**, and for a screen recording of it. His references may already hold one with sound. "Roblox-like" or "cartoony" is not a brief; a recording is.
2. **Measure it.** Spectrograms next to the frame on screen: for a click, a window, a reward, a hit, write down the pitch path, length, layers and brightness. Take the shapes, never the audio. A ready profile: `references/profiles/stud-simulator.md`.
3. **Build six or seven moments in it**, lobby and danger both, two or three options each. Put your spectrogram beside the reference's.
4. **Only when he likes those, make the rest.** Two options per moment are then enough.

## Mode A: one moment

Keep a task list with these steps, so the owner sees where you are.

1. **Study the clip.** `tools/extract.py` for frame sheets and motion bursts, then zoom into each burst. Write a **cue table**: time in seconds, what happens, what material or force it is, how big. No clip? Use the effect's phase table or the animation's keyframes. Times come from frames, never from memory.
2. **Interview, one round, four questions at most** (`references/interview.md`). Say your reading of the moment first, so a wrong reading is corrected before any work. Put your recommendation first and say why. Skip what the profile or the request already answers.
3. **Brief, 10 lines at most:** the feeling in one line; the one sound people will remember (the hero); the material palette; the cue table with a role for each cue; where it goes quiet; loudness size; what is deliberately silent.
4. **Gather sources** (`references/sources.md`). Search with `sfx.py find`, measure what you shortlist, note each licence. How much is recording and how much synthesis follows the style (S4).
5. **Recipe, then render.** One JSON file, layers by job (`references/sound-craft.md`). Align hits by their PEAK to the frame of contact, not by their start.
6. **Measure and fix.** Read `report.json`, look at the spectrogram of the hero moments, fix every FAIL and WARN, and check each cue against the table: is there a peak within 30 ms of the frame? In a sound made of several parts, measure each part on its own: one more than about 16 dB under the loudest is as good as gone. Two rounds at most, then let the owner listen.
7. **Deliver.** The sound on the clip (`sfx.py mux`), the separate files, the recipe. For Roblox, export pieces the game can trigger, not one long file, unless the moment always plays whole.

## Mode B: fill a set

1. List every action, group those that can share a sound, and rank by how often it happens and how much it is missed. Work in batches of 15 at most.
2. Interview once for the whole set. A set is one family: same material palette, same room, one loudness ladder.
3. Offer **three real alternatives** per action (different ideas, not three pitches of one file), with a plain description of each. Build the page with `sfx.py page`, which **shuffles the letters** (adopted): unshuffled, the first box won 8 of 8; shuffled, 3 of 9. Do not say which is your favourite.
4. Wait for the picks. "None of these" and the note beside it are the most useful answers: change the idea, not the volume.
5. Build in only what was picked. He may take single sounds from another set; ask for them, and judge pairs (in and out, open and close) as pairs. Everything that can repeat quickly **changes pitch a little each time** (adopted; code and ranges in `references/roblox-audio.md`). Split every pick into files the game can trigger, and compare each piece with the demo he picked.
6. **Another listener is welcome, not in charge.** A model that hears audio finds real faults (check its numbers). When it and the owner disagree, the owner is right: he turned down all five of its repairs.

## Mode C: audit

Do not edit. Return a ranked list: silent actions, sounds that arrive late, one recording used for different meanings, stand-ins, sounds that ignore the volume setting, monsters or doors with no direction, loops with a click at the seam. The owner picks what to fix.

## Rules (S1 to S10; full text in `references/sound-craft.md`)

**Status:** S4 and the pitch change in S5 come from the owner's rulings in two games. The others were written by Claude and adopted by him on 2026-12-27. A ruling in the game beats them.

- **S1 Every sound has a job:** confirm, warn, reward, place, or set a mood. No job, no sound.
- **S2 Attack, body, tail.** Each layer does one job. Two layers with the same job: cut one.
- **S3 Land on the frame.** Peak on contact. Feedback to a press starts at once.
- **S4 As real as the game looks.** A serious game with detailed models starts from recordings, also when it has studs. A stud simulator or cartoon game starts from drawn shapes (pops, glides, plastic), with a recording only for texture. **Code may invent a creature's voice, never a person's.**
- **S5 Budget by frequency.** Often heard: short, soft, never twice the same pitch. Rare: may be big.
- **S6 One hero at a time, only for rare moments** (an arrival, an ultimate, the final blow): a breath of near silence before it is worth more than volume. Never before every heavy hit, or a busy fight pumps up and down.
- **S7 One meaning, one sound.** Danger never shares a recording with reward.
- **S8 Works on a phone.** The body between 150 Hz and 3 kHz carries it; deep bass is a bonus.
- **S9 Place it.** Things in the world come from where they are. Only the interface and the player's own body are flat.
- **S10 Never the only signal.** Every sound that matters also has something to see.

## Check before the owner listens

No FAIL or unexplained WARN. Every cue within 30 ms. The set sits on one loudness ladder. Frequent sounds under about 0.4 s. Loops join without a click. Licences noted for every source. No celebrity, song, film or other game's sounds. Then say plainly: "measured, not heard".

## Report

What to press play on, first. Then which sounds you trust least and why, anything that still lacks a good source, and the licences used.

## Reference files (load only when needed)

| File | Load it when |
|---|---|
| `references/interview.md` | Before asking the owner anything about sound. |
| `references/sound-craft.md` | Writing or fixing a recipe, or a rule's full text. |
| `references/profiles/stud-simulator.md` | The game is a stud, simulator or "Roblox-like" game. |
| `references/ambience.md` | Backgrounds that loop, and rare sounds on top. |
| `references/sources.md` | Looking for recordings, or any licence question. |
| `references/roblox-audio.md` | Uploading, or writing code that plays sound. |
| `../roblox-tournament/SKILL.md` | The owner asks for a tournament, or says yes to one. |
| `../roblox-game-feel/SKILL.md` | The sound must land together with animation, effects and camera. |
