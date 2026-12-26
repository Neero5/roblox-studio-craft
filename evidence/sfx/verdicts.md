# Sound and game feel: verdicts

## Proposed (Claude, 2026-12-23; all adopted by 2026-12-27, see Rulings)
- **S1 to S10** (`skills/roblox-sfx/references/sound-craft.md`): from general sound design practice. No clip of the owner's has been torn down for sound yet.
- **J1 to J8** (adopted on 2026-12-27, see Rulings; `skills/roblox-game-feel/SKILL.md`): from general game feel practice; the hit pause comparison has a source, the starting numbers are guesses.

They went into the skills as defaults because the owner asked for working skills the same day.

## Rulings
**Adopted (the owner, 2026-12-23: "Yes absolutely" to putting these lessons in the skill):** measure the games he means; settle the style on a few moments first; shuffle the options; change pitch on quick repeats. S4 is rewritten with it. S1 to S3, S6 to S10, and the rest of S5 were still proposals then.

**J1 to J8 adopted (the owner, 2026-12-27):** "They all sound right. Adapt them all", after reading each one in a short plain version, without a finished thing beside it. The starting numbers are still guesses.

**The rest adopted (the owner, 2026-12-27):** "Yes to all, S6 your way, A". That is S1, S2, S3, the rest of S5, S7 to S10, and that code may invent a creature's voice but never a person's. S6 only for rare moments, as Claude had suggested. **A** is his choice of which hits pause: only heavy ones, not every hit a little. Read in a short plain version, nothing was played.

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

## Monster voices, a tournament (the owner, 2026-12-24)

"Toybox Mimic 1, Hall Monitor 3, Peekaboo 1. I specifically like how some of them give me semi-voices, so you'll notice that all 3 contain some sort of semi-voice."

- Four designers with four starting ideas (broken clockwork, almost speech, playground rhythms, friendly sounds gone rotten), one 7 to 8 second scene per monster, shuffled per monster. He picked the "almost speech, never a word" set three times out of three without knowing it was one set.
- **Mascot monsters get a mouth.** Each its own kind: a lid, a cheap loudspeaker, a pull string doll.
- What worked: judging a whole encounter (far, near, notice, warning, blow), not single files; loudness evened out before he listened.

# A second game: giants against soldiers (December 2026)

Unreleased, so not named here, and what is hidden in it is left out. Serious, dark, detailed studded models, seen from above. Everything below was shuffled and evened out in loudness. Claude measured; only the owner listened.

## Voices of four giants (2026-12-24)
"Voice picks: Dozer 3, Ring 1, Hands 3, Wave 3." Later: "Now that I've taken a closer look, i think the voice for the hands 2'd be better."

- Four starting ideas. Each giant almost speaks and never says a word: a crowd out of one mouth, a crossing signal that learned to sing, knocks and creaks that nearly ask something, a mother with many small mouths. With the mascot monsters, all seven monster voices he picked are semi-voices. Not proof on its own: after the mascots the brief asked for it.
- These voices are made by code, and he liked them: nobody knows how such a creature sounds.
- Three pitches at the end of the last breath, first try: "it seems a bit forced, they sound like actual notes instead of their last breath tyep of sound. Like the 3 pitch changes should be their own voice, not actual notes". **A pitch in a voice is bent out of the voice itself, never a note laid on top.** The second try, three weak pushes of its own voice, was picked.

## Soldier voices: all twelve dropped (2026-12-24)
"They sound hella weird bro lmao, they're like little minions or something like that with those synthetic voices, maybe less like electric or whatever you call it."

- Same tools as the giants, opposite result. **Code can invent a creature. It cannot imitate a person.** For people: a real recording, or no voice. Until then their tools speak for them. (The rule about voices was adopted on 2026-12-27.)

## Attacks (2026-12-24)
"Attack picks: Dozer 3, The Ring 4, The Hands 4, The Wave 2, Kettle 2, Axel 3, Spool 4. Though I think the existing sounds for Kettle around sounds not bad"

- All from CC0 recordings this time. **In this game S4 means recordings,** the opposite of the stud game, and he did not refuse one of them.
- What won: *everything about a character is made of one material* (three of seven), *a hard crack, then a thud* (two), *the surroundings answer* with windows, covers and bricks (two). *Silence before the blow* won nothing as a style, but two of the winners have that silence inside.
- One character keeps the sounds the game already had.
- All other skills, 29 scenes by the winners: "Skill sounds. Yes to all of them." Later six more: "Yes to all of them." **Once a style is picked, its designer can finish the set without another comparison.**

## Voice against attack (2026-12-24)
"Balance picks: Dozer 2, The Ring 2, The Hands 2, The Wave 2." In all four the voice leads. In numbers: about as loud as the attack, still 1 dB under it in the first half second, and in three of the four starting 0.02 to 0.03 s after the blow, so that both fronts are heard.

## Arrival and exit (2026-12-24)
"Picks: The arrival 4, The exit 2."

- Arrival: the city goes dull and silent wherever the danger is, only tiny near sounds are left, and the big blows break into that.
- Exit: recorded as if the ear lay on the thing that does it, very near and dry, with everyday materials slowed down.
- The same two for three more giants: "Yes to all of them."

## Around the round: 30 sounds for screens and warnings (2026-12-24)
Three sets, and he answered for every sound: set 1 for 25 of them, five swaps from the two others.

- The set that won takes every sound from **things that stand in the world of the game**: a crossing post, a ticket punch, a station clock, a lamp, a shutter, a tram bell. The others were a workshop and a board game.
- He swapped both halves of one pair (a question that comes and goes) to the same set. **Pairs are judged as pairs.**
- Let him pick single sounds out of a set. Five of 30 is small, and he knew exactly which.

## Music for the stud game (made with an outside tool, 2026-12-24)
"Lift ride 1, Breakroom 2, A monster hunts you 3. The lobby will have to wait. It sounds too like childish and i cant even lie, it's a bit irritating lol"

- Even in a stud game the lobby loop must not be a nursery tune. It is the piece he hears longest.
