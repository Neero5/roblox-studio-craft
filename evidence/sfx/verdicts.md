# Sound and game feel: verdicts

## Proposed (Claude, 2026-12-23, awaiting the owner's ruling)
- **S1 to S10** (`skills/roblox-sfx/references/sound-craft.md`): from general sound design practice. No clip of the owner's has been torn down for sound yet.
- **J1 to J8** (`skills/roblox-game-feel/SKILL.md`): from general game feel practice; the hit pause comparison has a source, the starting numbers are guesses.

They are in the skills as defaults because the owner asked for working skills the same day, and each file says that nobody has ruled on them.

## Rulings
**Adopted (the owner, 2026-12-23: "Yes absolutely" to putting these lessons in the skill):** measure the games he means; settle the style on a few moments first; shuffle the options; change pitch on quick repeats. S4 is rewritten with it. S1 to S3, S6 to S10, the rest of S5, and J1 to J8 are still proposals.

## First use (Liminal Loot, 2026-12-23): the 15 most missed sounds
45 sounds, 311 layers, almost all CC0 recordings. The owner's interview answers: clear contrast between lobby and underground; uneasy and alone; monsters as "mascot gone wrong"; never generic mobile-game pings, a casino, or loud jump scares. **Picks (the owner, 2026-12-23):** buttons A, pick up C, put down A, monster hit B, cargo A, Janitor A, going down A, breaker A, lift A, shutter A, card pack not picked, class roll A, money A, messages A, light A. No reasons given. A was Claude's first guess each time, so 12 of 14 first guesses were taken; that may also mean the first box has an advantage. Next time: shuffle the order.

Learned while building, before anybody listened:
- **Check the balance of every part, not only the whole.** The ticks of one sound were 48 dB under its last hit and nothing in the totals showed it.
- **Home recordings start late.** Room noise before the sound hides from a -55 dB trim: raise `floor`, or take one `hit`.
- **A layer cut short needs a real fade.** Now automatic for `dur`.
- **Compare the cut pieces with the picked demo.** That showed the reader took 3 dB off every mono file (ffmpeg's upmix); fixed.

## The picks above are on hold (the owner, 2026-12-23, after picking)

"B was ok but the little flute sound pop doesn't fit at all. Like most sounds we have here are a bit too realistic which don't quite fit for our game to be honest, like we need more "roblox" like sfxs"

- Read as: B is the card pack (the one left open), and the flute is the slide whistle in it.
- The best of three is not the same as right. All three were layered recordings, so he could only pick the least wrong. **Settle the style first, on a few moments in clearly different styles, before making a full set.**
- "Real material first" is wrong for this game. How far a sound may be from the real thing belongs in the interview.
- Next: six moments in three styles (old Roblox, simulator pop, toy box). Not picked yet.


## What "roblox-like" means (the owner, 2026-12-23)

"When I say roblox-like i basically mean the sfx that most "stud slop" games have that are currntly popular on roblox"

Measured on his own recordings of two such games (spectrograms next to the frame on screen; nobody listened for this list):

| On screen | Shape |
|---|---|
| "+15K" on each rep | One sine pop, about 200 to 1,200 Hz upward in 30 to 40 ms, fastest at the start, with a full-range click at the front |
| Shop opens | Four pops in 130 ms peaking near 900, 2,200, 1,300 and 1,200 Hz, with thin bell tones at 2.5, 3.7 and 5 kHz |
| Click | 15 ms blip near 1.5 to 2.3 kHz and a fainter echo 35 ms later |
| Level up, "x6" | A run of 8 or more rising notes, about 45 ms each, strong 3rd harmonic, then a held bright chord |
| "x6" flies up | A glide from 450 to 1,050 Hz in 70 ms into a held chord, with a low sweep under it |
| Buying, the reveal | A fast upward strum of a bright chord with noise above 6 kHz, tail of about 0.9 s |

Method worth keeping: **ask for recordings of games that sound right, measure those, build to the shapes, and compare spectrograms.** No audio from the games is used. Not heard or picked by the owner yet.

## An outside listener: GPT-6.3 Astra (2026-12-23, asked by the owner)

It hears audio; Claude does not. Its scores for the first stud set (best of each pair): lobby 9, card pack 9, money 8.5, class roll 8.5, chest 8, monster hit 6.5, shutter 4.5. Its three measurements that were checked were right.

- **Too many sounds shared one vocabulary** (bubble, upward sweep, bright chord). It proposes three families: surface and UI, rewards, floors and monsters. This agrees with the owner's "clear contrast" and "mascot gone wrong".
- **Ordinary money does not get a fanfare.** Keep the chord for a milestone.
- **A hit or a slam that is nearly all bass is wrong twice:** it sounds like a drum machine, and a phone loses it. Put a 50 to 70 ms crunch at 800 to 2,500 Hz on top.
- **A heavy machine must not play a tune.** Vary the pitch of a rattle by about one semitone at random instead of stepping it up.
- Where it and the owner differ: it calls a boing on a hit a comedy sound (2.5 of 10), while the owner had picked a boing for the hit in the first round. The owner decides.

It is a second opinion, not a verdict. The owner has not picked from this set yet.

## Round 2 of the stud set: the owner's picks (2026-12-23)

"1 A, 2 A, 3 A, 4 A, 5 A, 6 A, 7 A, 8 A. This rounds they're much better"

- Buttons, chest, card pack, money and class roll: he kept the round 1 version every time and turned down all five repairs that followed the outside listener. The jelly bubble after the chest and the chord after the money stay.
- Monster hit: punch with a 60 ms crunch on top. Shutter: chunky toy garage door (plastic slats over a rattle, blunt slam).
- **He likes these fuller and more musical than the outside listener does.** Use the listener for faults, never to overrule him.
- All eight picks were the first box again. The letters are shuffled from now on.

## The rest of the stud set: the owner's picks (2026-12-23)

"1 B, 2 B, 3 B, 4 B, 5 A, 6 A, 7 B, 8 A, 9 B", with the letters shuffled. No sound rejected, no remarks.

- With shuffled letters he took A 3 times in 9, after 8 of 8 before. The first box probably did have an advantage. Shuffle always.
- What worked: measure the games he means, settle the style on seven moments, then make the rest in it. Two options were enough once the style was right.
- 64 files for 35 sounds were delivered. Not heard in the game yet.

## Quick repeats (the owner, 2026-12-23)

"Quick repeated sounds that can be triggered quckly one aftr another could have a slight pitch change to be less irritating to the ears."

- Built as a picker in code: never the same file twice running, and each pitch at least a quarter of the range away from the last. Ranges: 0.6 to 0.9 semitones for clicks, pickups, steps and hits; 0.2 to 0.25 for sounds that are notes, so they stay in tune; 0 for long musical endings.
- The amount is a guess until he has used the slider page.

- **Pitch change amount: 1** (the owner, after the slider page). The ranges above stand.

## Floor ambience (the owner, 2026-12-23)

"for the floors maybe a silent, eerie ambience sound would suffice, or for example, the yellow office, that obviously is insipired by the backrooms level 0 can simply have that lights flickering and humming sound"

- Eight loops made, two per area, not picked yet. Built from waves that fit the loop a whole number of times and from circular noise, so there is no seam.
- Checks that mattered: mix to one channel (a hum tuned slightly apart left and right cancels itself out on a phone), take away everything under 300 Hz, and play a monster's steps on top.
- Rare sounds belong to a place in the world (the broken lamp), not in the loop.
- **Both versions kept, one drawn per floor** (the owner: "both options for the 4 are nice, we could add variation by making each floor pick one of the two randomly"). Drawn from a run seed, so a whole squad hears the same. Pure chance gave five the same in a row in the first test, so a version plays at most twice running.
- A filter run from silence leaves a step at both ends of a loop: filter in a circle. Ogg adds a faint tick at the restart, FLAC does not.
