---
name: roblox-tournament
description: "Hold a design tournament for a Roblox game: several designers each make their own version of an animation, effect, sound, voice, model, screen, logo or name, and the owner picks from a shuffled page. Asks what is needed first. Use only when the owner asks for a tournament or runs this skill."
---
# Roblox tournament

Goal: the owner gets to choose between finished things, and what he picks fits the real game. The craft lives in the other skills (`roblox-animation`, `roblox-vfx`, `roblox-sfx`, `roblox-ui-design`); this one runs the competition.

**A tournament costs many sessions.** Running this skill is a yes to being asked, not yet a yes to the cost. The cost is confirmed with the brief (step 2).

## Step 0: read before asking

Do this quietly, then ask better questions.

1. The game's profile, decision log and what he already picked. Picked things are frozen.
2. `../../references/owner-taste.md`, once.
3. **The coverage table:** every character (or screen, or weapon) against every moment: idle, move, each skill, hurt, stunned, beaten, arrival, exit, and for each whether movement, effect, sound and voice are *picked*, *built*, *borrowed from something else* or *missing*. Read the code for what really plays, not only the notes. The gaps are your suggestions for question 2.

## Step 1: tell him how it goes, then ask

First four short lines, so he knows what he is in for:

> I ask four things, then send a short brief and stop. After your go, each designer makes their own version from a different idea. You get one page, shuffled and without names, and pick a winner, a second, and any part you want from another. I build that mix and ask yes or no.

Then the questions, in one card if a question tool exists, else as one message. Skip what he already said. Put your recommendation first and say why in a few words.

1. **What are we making?** (several allowed) Movement. Effects. Sound and voices. Something still: a model, a screen, a logo, a name.
2. **Which ones exactly?** Offer the gaps from the coverage table, by name.
3. **How big?**
   - *One good version, yes or no.* Recommend it when the style of this area is already picked. Cheapest.
   - *Small: three ideas, made in this session.* For one thing, or when he wants to look around.
   - *Full: three to six designers.* For a new style, a big moment, or a whole set.
4. **Where do I stop for you?** After every round (recommended). Or only for the brief and the last page.

Ask a second round only for what would change the work: something that must not change, a direction he already has in mind, or a game that does it right. If he has none, each designer brings their own idea.

## Step 2: the brief, then stop

Write it from `references/brief.md`. Show him the short form, 15 lines at most: what will be made, what is locked, the real rule and numbers of each skill, each designer's starting idea in one sentence, how many sessions it takes, and every open question with your answer to it. **Start nothing before he says go.** A wrong brief makes a wrong winner.

**Several areas? This order,** because each one is cut to the one before: shape, movement, effect, sound, voice. One round per area.

## Step 3: build

- **Full:** one subagent per designer. Each gets the same brief, one different idea, and makes everything in the round. None sees the others. No subagents here? Make the versions yourself one after another, start each from its own idea and not from the last file, and tell him they are less independent.
- **Same stage for all:** camera, light, length, loudness, everything that is not judged.
- The areas differ in what to hand in and what to check: `references/areas.md`.

## Step 4: check before he looks

Play or step through every version. Look at the peak frame from the game's camera. Measure the sound. **Fix faults, not taste.** Leave out a version that breaks the rule of the skill, or repair it: the best of several wrong ones still wins a page.

## Step 5: the page

`python -I tools/pick_page.py spec.json -o page` builds it (`../../tools/README.md`). It shuffles every group, gives the files neutral names, keeps the key in `page.order.json` beside the folder, not on the page, and copies his answer as text. Always private.

- **To choose:** no names, no favourite. Ideas and weak points sit behind a button.
- **For yes or no:** the new version with a switch to what the game has today, everything else the same.
- "None of these" is always there and is a real answer. Then change the idea, not the details.
- Say on the page what is only a stand-in, and what nobody has checked.

## Step 6: his picks

Read them back through `page.order.json`. Take the winner, build in the part he asked for, and show the result once more as yes or no. A final round with two versions only if one question is truly open. **Keep the losers until everything is settled;** he compares again.

When a style is picked, its designer finishes the rest of the set, and he gets a plain yes or no page.

## Step 7: finish

1. **Coverage table again.** Every cell of the round is picked, refused, or named as still missing. Do not say "done" with an empty cell.
2. **Write it down the same day:** his exact words, what won, what lost and why it is kept, all times, all files, what nobody has checked.
3. **Hand it over so that others can use it.** Other sessions cannot watch video: add a sheet of about nine pictures per film with the second written on each (`tools/extract.py`, or from the frames). For the builder: which file plays when, in the game's own numbers.
4. Uploading, publishing and pushing: ask each time.
5. New taste goes into `../../references/owner-taste.md`, as *his words* or *from his picks*.

## Reference files (load only when needed)

| File | Load it when |
|---|---|
| `references/brief.md` | Writing the brief. |
| `references/areas.md` | Before a round: what each designer hands in, what to keep equal, what to check. |
| `references/lessons.md` | Before a full tournament: what worked and what went wrong so far. |
