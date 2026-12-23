# Sound and game feel: verdicts

## Proposed (Claude, 2026-12-23, awaiting the owner's ruling)
- **S1 to S10** (`skills/roblox-sfx/references/sound-craft.md`): from general sound design practice. No clip of the owner's has been torn down for sound yet.
- **J1 to J8** (`skills/roblox-game-feel/SKILL.md`): from general game feel practice; the hit pause comparison has a source, the starting numbers are guesses.

They are in the skills as defaults because the owner asked for working skills the same day, and each file says that nobody has ruled on them.

## Rulings
None yet.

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
