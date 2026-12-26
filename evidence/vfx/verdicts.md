# VFX verdicts

## First ruling (2026-11-12): the owner's ratings of V01 to V10
| # | Rating | Owner's words |
|---|---|---|
| V01 | 4.5 | "It's very decent, specially for cutscenes and rare/late game attacks for RPGs or Roguelikes. I also put it because it seems like they somehow managed to get claude to use the roblox plugin called VFX studio" |
| V02 | 3.5 | "I suppose it's nice as opening animations, like the cutscene and vfxs, but it's a bit maximalistic, which isn't exactly my taste." |
| V03 | 4.5 | "Same as V01. But it also does well by adding those impact frames and the flame looks well done" |
| V04 | 5 | "Basically the model for all kind of abilities, it's small, reasonable vfx attack duration and doesn't get tiring to look at even after firing the ability multiple times. All ability like attacks that are used very often should follow this pattern. Not only that, the vfx it self looks very great, such as the details on the icicles, the fade in and fade out of the icicles, the particle burst that happens every cast, etc" |
| V05 | 4.5 | "I rather like the vfx themself, such as the professionalism, in other words, it's polished and immediately communicates its entire identity via colors, shapes, movements, details, etc" |
| V06 | 5 | "Very similar reason to V04. It's the kind of ability vfx that sticks. It's addicting to cast and looks impressive." |
| V07 | 4 | "But falls under the same critism as V02. But i like that spark effect as it disappears." |
| V08 | 4.5 | "Similar to V05. Now, as for the model, I'd say Opus' is slightly superior. Opus conveys each aura's identity slightly better. And for almost double the cost, just for a slight difference, Opus takes the upper hand" |
| V09 | 5 | "It's wonderful, the screenshakes add a lot to the impact, the details on the chains, crystal, room... all look very professional and the VFX of each moment really sells the feeling of power" |
| V10 | 4.5 | "Same as V05." |

**Model choice for VFX (V08):** Opus 5.5 over Fable 5.2: "Opus conveys each aura's identity slightly better. And for almost double the cost, just for a slight difference, Opus takes the upper hand".

## VFX rules X1 to X6 (proposed by Claude 2026-11-12, adopted by the owner the same day)
| # | Proposed rule | Evidence |
|---|---|---|
| X1 | **Budget by frequency.** An effect players trigger often (a basic ability, a hit) stays compact and short: about 1 s from impact to clean, close to the caster or target, never covering other players or the screen. Big, long and screen-level effects are for rare moments: an ultimate, a late-game attack, a cutscene, a rare reveal. | V04, V06 (5: "doesn't get tiring ... used very often should follow this pattern") vs V01, V03, V09 (rare and cinematic) |
| X2 | **Repeatable.** A frequent effect must still please on the twentieth cast: no long holds, no full-screen flash, the same readable shape each time with small variation (size, angle, spark count). | V04, V06 ("addicting to cast") |
| X3 | **The impact shape.** Anticipation, a 1 to 2 frame flash, a burst or ring, debris, then a soft fade. Every element fades or shrinks in and out; nothing pops on or cuts off. | V04 (charge 300 to 500 ms, flash 1 to 2 frames, gone in about 1 s; "the fade in and fade out of the icicles"), V06, V07 ("that spark effect as it disappears") |
| X4 | **Detail over quantity.** A few well-made elements (shaped shards, drawn flame, chains with real detail) beat many generic particles. Maximalism loses even when it looks impressive. | V04 icicles, V03 flame, V09 chains and crystal vs V02 (3.5) and V07 (4) "maximalistic" |
| X5 | **Identity at a glance.** Each effect is one named concept that its colour, shape, motion and details all express; one hue family plus a white core unless a hue carries meaning (rarity, element). | V05, V10, V08 ("immediately communicates its entire identity via colors, shapes, movements, details") |
| X6 | **Screen-level effects sell power, only at the peak.** Screen shake, impact frames, a darkened world or a colour inversion are allowed on rare or cinematic moments, briefly, at the hit. Never on frequent effects; off or reduced under Reduced Motion; no fast repeated full-screen flashes. | V09 ("the screenshakes add a lot to the impact"), V03 ("impact frames") |

Model note (from V08): give VFX work to Opus rather than Fable. Owner: "Opus conveys each aura's identity slightly better. And for almost double the cost, just for a slight difference, Opus takes the upper hand".
Tool note (from V01): the owner believes the creator had Claude drive a Roblox Studio VFX plugin; not verified here.

## Second ruling (2026-11-12)
Owner: "All rules approved. Use Fable to write the vfx skill". X1 to X6 are adopted.

## Third ruling (2026-11-12): the skill's open points
1. X1's 1 s: "Depends if it a ranged attack or melee attack. Naturally, if it's ranged, spare times are allowed, otherwise it'd make no sense to cut off ranged attacks for no apparent reason". (Melee: about 1 s from the hit; ranged: travel time is extra.)
2. Auras: "Depends on game type, like in an RPG like a dragon ball inspired game or cultivation (chinese novel's fantasy world) game or any games that feel rewarding to be stronger, auras should be visible to everyone and of course be active always when it's a cosmetic or a transformation."
3. Takeover length: "depends on attack type, which are things that are decided when designing the game in real time. But of course, it is always good to not take too long".
4. Who sees screen effects: "To convey impact, it's always better to be for everyone who's within the attack's effective range."
5. Screen shake and impact frames: "some abilities should have that too, always for attacks that are strong attacks. But obviously, it's only reserved for unspammable abilities, such as ultimates, heavy impact attacks, etc".

## Proposed rule X7 (Claude, 2026-11-12, from A/B test 1; for the owner's ruling)
| # | Proposed rule | Evidence |
|---|---|---|
| X7 | **One bright hero shape at the peak.** At the peak frame, one shape is clearly the brightest and crispest thing on screen (a glowing sigil, a flash core, a pillar) and carries the concept; every other layer is dimmer and supports it. Many mid-value translucent pieces with no bright core fail, however many there are. | A/B test 1: the owner preferred A's slam (a glowing white hexagon) over B's (many translucent crystals, no bright core); V04 (white bloom at the core), V06 (flash pillar), V01 (pillar core) |

## Proposed after A/B test 2 (Claude, 2026-11-12; for the owner's ruling)
| # | Proposed | Evidence |
|---|---|---|
| X1 addition | **Compact, but readable from the play camera.** A frequent effect's peak shape is at least about as tall on screen as the target character, seen from the game's default camera at a normal fighting distance. Check it from that camera, not a close-up. | A/B test 2: B's lance too small at 25 studs (B's own note); V04 (shards about a character's height) |
| E-check | **Leave the scene as found.** Do not change lighting, the baseplate, the spawn or the camera unless asked (propose instead); remove capture and debug hooks before reporting, or list each one that stays. | A/B tests 1 and 2: both sessions changed the scene and left hooks |

## Fourth ruling (2026-11-12)
Owner: "Adopt them all": X7 (one bright hero shape at the peak), the X1 addition (readable from the play camera) and the leave-the-scene check are adopted.

## Fifth ruling (2026-11-12)
Owner: "Adopt": frequent impacts stay visible for about 0.6 to 1 s after the hit (a floor for X1's timing).

## Sixth ruling (2026-11-13): ratings of V11 to V14
| # | Rating | Owner's words |
|---|---|---|
| V11 | 4.5 | "They could serve as example to as what's a good fire/electricity/ice vfx" |
| V12 | 5 | "I like how the beam actually leaves an aftermath trail, the appearing animation of it is also very cleanly done: first the four point spark slowly sparks up, then the 4 clovers like wings unfold outwards, and only after all that anticipation does the beam actually fire, a devastating attack. Not only that, the map it is on is also very very solid, that belongs to models I guess but worth mentioning, because I really like how it looks." |
| V13 | 4.5 | "Could serve as a general reference for melee attacks that have elemental effects like water, fire, electricity etc. Could also serve as animation reference too to be honest" |
| V14 | 4.5 | "Great ability effect, note the use of flash and impact frame as it sends the dummy out flying, that's the touch that makes it impactful" |

Notes for later areas: V12's map is a candidate reference for environment and models; V13 is a candidate animation reference.

## Seventh ruling (2026-11-14)
- V15 (Arcane Atelier): 5, "the animations are very fluid and the combat system is nice too. I also like the map design. The HUDs match the game well too." The damage tint the owner pointed out ("very very brief ... every time the bottom health bar drops ... a quite transparent red overlay") is measured and in the `rpg` UI profile. V15 is also noted as a candidate animation and map reference.

## Eighth ruling (2026-11-14): from the SyphoDev review
1. The eight rules: "Adopt all" (X8 to X15).
2. Flash exemption: "Yes, just like your reading" (the hit flash and impact frames may cut hard; everything else keeps a transition).
3. Use SyphoDev's tools when installed: "I'd say yes" (helpers only; our rules and cost rules decide).

# A second game: giants against soldiers (December 2026)

Unreleased, so not named here, and what is hidden in it is left out (square brackets in the quotes). Seen from high above, always dusk or night. Each item was a tournament: several designers, same models, same camera, shuffled.

## Ninth ruling (2026-12-23 and 24): effect styles
| Moment | Won | Lost | His words |
|---|---|---|---|
| Burning giant, basic attacks | Light and hard edges, every flying piece trails fire | Dark pieces and dust, as dark as the street | "Dozer 1, Kettle 2" |
| Soldier with a boiler | A thick beam of white steam, cold light where it hits | A thin bright lance (looks like a laser) | same |
| Skater | Burning jets in turquoise | A thin drawn line (the designer's advice) | "it looks cooler ... i don't think it'll clash with Dozer as long as it stays the cyan that it has" |
| Climber with a cable | Steel: twisted cable, sparks where it holds, dust where the giant lands | A live wire with lightning | "1 for spool" |
| Beam of a giant | Holes with burning edges: pure black with a sharp ivory rim | Solid pieces; flat cut paper | "Effect picks: Ring 1, Hands 3, Wave 2" |
| Burrow and burst | The same style, and the road jumps up in small slabs | Slabs and arms of earth; flat cut paper | "1 but with the burrow looks of 2, the little slabs jumping out is cool" |
| A flood | Solid, heavy, broken: thick crests with weight | Flat curling crests; black crests | see above |

- **Flat cut paper lost three times out of three** in this game.
- **He reads an effect as a rule of the game.** On the first burrow: "I'm not sure if the skill is somewhere you aim at or you can freely move around and spur up wherever, because if it's the latter, then the effect would be hard to replicate. Also, this makes the attack much more predictable compared to the other". The brief had been wrong about the skill. It was redone under the real rule.
- Two characters may share a kind of effect (fire) when the hue keeps them apart. Measure it, also for colour blindness.
- Darkening the whole city is kept for one ultimate, so that it stays an event ("Yes, the two questions follow your recommendation"). Agrees with X6.
- Time of day may change every round, "excluding the brightest times", because dusk and midnight "make it look cooler".

## Tenth ruling (2026-12-24): a boss arrives, a boss is beaten
- Arrival, six ideas: "winner 6, second 3, take a part from 1. However, I do like how 4 adds a bit of lore to the concept [...], which is the kind of thing that piques my interest, like adding lore in a subtle way". The world itself moved in the winner (ground and houses, not only light), and the final got the hidden detail of number 4. "Arrival final: version 1."
- Exit, six ideas: "winner 1, second 3. I like how 2's [mark] leaves out blank where the monster was, a nice attention to detail touch".
- On the final: "Problem is that the [mark] seems to appear a bit after it presses down with strength instead of exactly as the crushing press happens."
- Then: "attention to detail matters and I don't think a [mark] imprinted on the ground should move left and right along [with it] when it's stamped on the ground".
- Both are T1 in `references/owner-taste.md`: the mark comes in the same frame as the blow, and stays.

## Eleventh ruling (2026-12-26): the other three arrive
"Wait, why did we not design the arrival of" the other three? Only one of four bosses had been drawn, and nobody had said so. They were then made in one session, one version each, in the styles he had already picked for them, cut to sounds he had already accepted. **"The three arrivals. Yes to all of them."** Asked whether the pieces that roll over the street in those seconds should hurt or push anybody: **"Only for show"**.

Read as (Claude): with a picked style, one good version is enough. And a list of who has what comes before the word "done".

## X16 to X18 (proposed by Claude 2026-12-24, adopted by the owner the same day: "Yes")
| # | Rule | Evidence |
|---|---|---|
| X16 | **The mark belongs to the blow.** A print, crack or burn appears in the contact frame, not after it, and never moves, turns or slides afterwards. | His two corrections above |
| X17 | **Move the world, not only the light.** For the biggest moments the street, houses and lamps react (fold, jump, go dark, stand up again). | The winners of arrival, exit and burrow |
| X18 | **A warning shows danger, not the plan.** It says where to run from, and does not give away earlier than the rule of the skill where the attack will end. | "much more predictable" |
