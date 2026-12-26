# Sound craft

**Status:** written by Claude on 2026-12-23 from general sound design practice and adopted by the owner on 2026-12-27. S4 and the pitch change in S5 are his own rulings. Verdicts: `evidence/sfx/verdicts.md`.

## The layers

| Job | What it does | Where it lives | Usual source |
|---|---|---|---|
| Tell | says something is coming | rises, 100 to 800 ms before | air, creak, charge; often reversed |
| Attack | says WHEN | 2 to 8 kHz, first 5 to 30 ms | a click, snap, crack |
| Body | says WHAT it is | 150 Hz to 3 kHz | a recording of the real material |
| Weight | says HOW BIG | 40 to 150 Hz, 80 to 250 ms | a synth thump that falls |
| Detail | makes it real | anywhere, quiet | rattle, debris, cloth, sparks |
| Tail | says WHERE you are | 0.2 to 2 s, fading | the room, a ring |

A click needs attack and a little body. A hit needs attack, body, weight. Only a rare moment needs all six. More than about six layers sounding at once is mud.

## Rules in full

- **S1 Every sound has a job.** Name it in one word: confirm, warn, reward, place, mood. If two sounds confirm the same press, one goes.
- **S2 Attack, body, tail.** Mute each layer in turn: if the sound does not change in the measurements or the ear, delete it.
- **S3 Land on the frame.** Contact sounds peak within 30 ms of the contact frame. A press answers in the same frame. Trim silence off the front of every file; 100 ms of it feels like lag.
- **S4 As real as the game looks** (the owner: "a bit too realistic which don't quite fit for our game"). Decide with him how far a sound may be from the real thing before building. In a cartoon or stud game, draw the shape first and add at most one recorded layer for texture. In a realistic game, look for a recording of the thing, then of the same material, then of a bigger or smaller one shifted in pitch (down 3 to 7 semitones is heavier, up is smaller). Synthesis fills what recordings lack: weight, air, rises, machines. **Studs alone do not decide it:** in a dark, serious game with detailed studded models he picked recordings for every attack and skill, and called synthetic soldier voices "like little minions ... maybe less like electric".
- **S5 Budget by frequency.**

| How often | Length | Size | Variants |
|---|---|---|---|
| all the time (clicks, steps, pickups) | 0.05 to 0.4 s | `ui`, `small` | 3 to 5, pitch +-0.6 to 0.9 semitones |
| many times a round (hits, doors, skills) | 0.2 to 1 s | `medium` | 3 |
| a few times a round | 0.5 to 2.5 s | `big` | 1 to 2 |
| rare (boss, reveal, win) | up to its whole length | `moment` | 1 |

- **S6 One hero at a time, only for rare moments:** an arrival, an ultimate, the final blow. 80 to 200 ms of near silence before it, and other sounds pulled down while it plays. Ordinary heavy hits do not get this: with many players the mix would pump.
- **S7 One meaning, one sound.** Rising = gained, falling = lost, is a promise: keep it across the game. The same recording may serve two actions only if they mean the same.
- **S8 Works on a phone.** If `low` is above 0.8 in the report, a phone player hears nothing: add body. Check `mono_loss_db`.
- **S9 Place it.** World sounds use an emitter with a distance curve. In a scary game direction is information, so a monster that plays the same in both ears is a fault.
- **S10 Never the only signal.** Pair with light, text, shake or animation.

## Loudness sizes (loudest 400 ms, LUFS)
`ui` -26, `small` -23, `medium` -20, `big` -17, `moment` -14, `loop` -32. The gaps matter more than the values: about 3 dB a step. Peaks stay under -1 dB. "Quieter than asked" in the report means the sound is all spike: give it body, not gain.

## Reading the report
`attack_ms` high on a hit: it swells instead of striking. `centre_hz` is brightness: clicks 2 to 6 kHz, heavy doors under 800. `hits` should match the design. The spectrogram of a good hit is a bright vertical edge that narrows downwards as it fades; a flat grey block is noise with no shape.

## Starting shapes
- **Button:** plastic or wood tick (hp 300) + a tiny tone at the pitch of the set. 60 to 120 ms.
- **Pickup:** cloth or hand grab + the object's own rattle + a soft thump scaled to weight.
- **Refusal:** two dull low knocks, no melody, never a loud buzzer.
- **Heavy door or shutter:** rattle that speeds up + slam (metal body, thump) + ring in the room.
- **Heavy hit or slam:** never bass alone. It sounds like a drum machine and a phone loses it: add a 50 to 70 ms crunch at 800 to 2,500 Hz.
- **Machine:** vary a rattle by about a semitone at random. Stepping the pitch up turns it into a tune.
- **Swing:** whoosh peaking at the fastest frame, thinner for a small weapon, plus a hint of the material.
- **Reward:** three rising notes of one instrument beat a whole fanfare for anything seen more than once a round.
- **Creature:** it almost speaks and never says a word: a mouth of its own kind (a lid, a loudspeaker, a crowd out of one mouth). All seven monster voices he picked are like this. Code may make it, because nobody knows how it sounds. A pitch in it is bent out of the voice itself, never a note laid on top ("should be their own voice, not actual notes").
- **Person:** a real recording, or no voice. Code-made ones were all refused.
- **A character's whole set:** one material for everything it does (fired clay; dry bone and steel; earth; wet bodies). A hard crack, then a thud. Let the surroundings answer: windows, covers, bricks.
- **Voice and attack together:** the voice leads, about as loud as the attack, starting 20 to 30 ms after the blow so that both fronts are heard.
- **Buttons, clocks and warnings of a serious game:** taken from things that stand in the world of the game (a crossing post, a ticket punch, a station clock), not from an interface library.
