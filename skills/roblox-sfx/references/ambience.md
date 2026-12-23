# Backgrounds that loop

Worked out on eight loops for one game (2026-12-23). The owner kept all eight; not yet played in the game. In a lonely or scary place he preferred a quiet hum to music.

## Build
- **Split it in two:** a bed that loops (20 to 40 s, `loop` size), and rare small sounds played by code from a real place, such as the lamp that is broken. A drip baked into the loop is noticed on the third round.
- **No seam by design.** Give every wave a frequency that fits the loop a whole number of times, make noise and room by circular FFT, and filter in a circle too: an ordinary filter starts from silence and leaves a step at both ends.
- **Deliver loops as FLAC.** Ogg added a faint tick at the restart, FLAC did not. Uploads may be compressed again by Roblox: not checked.

## Check
1. Join the end to the start and measure the step and anything above 1.5 kHz there.
2. Mix to one channel. A hum tuned slightly apart left and right cancels itself on a phone.
3. Remove everything under 300 Hz: something must be left.
4. **Play the monster's steps on top.** A background that hides them is too loud.
5. Ask the owner to leave it on for two minutes while doing something else.

## Variation
Two beds per area, one drawn per floor or round (his idea). Draw from a seed the server shares, so a squad hears the same. Pure chance soon plays one version five times running: cap it at two.
