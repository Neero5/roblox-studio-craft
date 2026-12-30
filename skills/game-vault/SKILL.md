---
name: game-vault
description: "Use when someone wants a vault, second brain, design bible or project memory for a game: 'make me a vault', 'set up a vault for my new game', starting a game idea that has nowhere to live yet, or a project whose notes and decisions keep getting lost between Claude sessions. Asks a few questions, then creates an Obsidian vault of plain markdown. Also adds role sessions to a vault made this way. Not for writing the design itself or for tidying an existing vault."
---
# Game vault

Goal: after a few questions the owner has a vault that a fresh Claude session can open and work from at once. What they said is in it in their words, what you filled in is marked, and nothing in it is empty decoration.

**Status:** written by Claude on 2026-12-31 out of the owner's own vaults. He has not ruled on it yet. Why each part is there: `references/why.md`.

## 1. Look before you ask
- Read what they already gave you: the message, dropped files, an idea note, a code folder they named.
- An older vault they point to: take over **how it works**, never its rules of play, prices, looks or permissions. Yes in one game is not yes in the next.
- Check that the place you will suggest is free, and which sync program works on it (`references/interview.md`, "Where").

## 2. Ask: two rounds, no more
Use `references/interview.md`. Skip everything you already know.
1. **One open question in chat:** the game in their own words, messy is fine, with games it should feel like and things they do not want. Keep the answer word for word.
2. **One round of buttons, four at most:** where it lives, what they want to decide themselves, one session or several, what exists already. Your recommendation first.

Everything else you fill in and mark as a guess, or put in the question log with your recommended answer. "Just make it" means: skip round 2 and use the defaults.

## 3. Write the answers file
Write `answers.json` in your scratch folder, shape and example in `references/answers-example.json`. Rules:
- `words` holds their text unchanged. Quote it, do not improve it.
- `"said": true` only for what they really said. Everything else is `false` and the vault shows it as a guess.
- `decisions` only for choices they made, with their words as the source. Your recommendation is a question, not a decision.
- `content_types`: the two to five kinds of thing this game has many of (monsters, towers, maps). Each gets a folder and a template with sections that fit **this** game.
- `pillars`: three to five, each with a test that a new idea can fail.
- `questions`: the three to eight that block the first playable version, each with options and your pick.
- `roles` only if they asked for several sessions, and only roles with work waiting now.

## 4. Create it
```text
python -I <this skill>/scripts/create_vault.py <answers.json> --dry-run
python -I <this skill>/scripts/create_vault.py <answers.json>
```
It refuses a folder that has something in it, warns about risky places, and runs the vault's own checker at the end. Fix what it reports in the answers file or the notes. No Python: copy `assets/vault/` by hand and fill every `<<NAME>>`.

## 5. Make it theirs
- Open `CLAUDE.md`, `Game Pillars`, `Core Loop` and `Taste` in the new vault and read them as a stranger. A sentence that would fit any game is rewritten or deleted.
- Files they gave you: copy them to `Attachments/`, list the folder to see that they arrived, and write a reference note for each. Never move their originals.
- They chose git: `git init` in the vault and one first commit. Pushing it anywhere needs its own yes.

## 6. Hand over
Say in plain words: where it is, how to open it (Obsidian, "Open folder as vault", no plugins needed), what you guessed, and the **one** question to answer first. Then the first message for a new session in that folder: "Read CLAUDE.md and tell me where we are."

## Several sessions later on
Put the roles in an answers file with the same `name` and `path`, then run the script with `--add-team`. It only adds files that are missing.

## Never
- Write into an existing vault, or move or delete one.
- Copy text, pictures or tools of a bought or licensed vault into it. Link to its place on the computer and say how to search it.
- Make briefs, folders or notes for later. An empty note looks like knowledge.
- Put game code in the vault, or the vault in the code's folder.
