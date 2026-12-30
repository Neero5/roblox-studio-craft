# Blocks, warnings, aim, answers, weight, rhythm

How to build J9 to J15. The rules are adopted (2026-12-30); **every number here is one game's value,** a start to try. Evidence: `../../../evidence/game-feel/verdicts.md`.

## J9 Timed defence
- Holding is the safe answer and always does something. Timing is the bonus: nothing comes through.
- A perfect one works every time, whatever else is going on. An exception feels like a bug.
- Only a **new press** can be perfect. A block that comes back by itself after a roll, a stagger or a menu is an ordinary one.
- Against tapping, pick one: the button must have been up for a moment first (0.5 s), or a try that stopped nothing cannot be perfect again for 1.5 s.
- Window: 0.5 s in a game seen from above with big slow blows; 0.2 s for a block and 0.15 s for a roll in a close fight. Add a fixed allowance for lag (0.1 s) on the server.
- A swing with less warning than a person can react to (0.32 s) is learned by rhythm. Then holding has to work.
- It is the moment people love: first to get its own sound, light and pause, last to be weakened. The player should feel it with closed eyes.

## J10 Warnings
- One length for the same kind of blow, 0.8 s in a chase game, at every speed and difficulty. Harder means faster movement, more enemies or worse places, never less warning.
- The reach of the blow stays the same too, or the side step stops working.
- Animation, sound and mark on the ground all run for exactly that time, read from the same config value.

## J11 A press does what it shows
- Before the press, show which of the possible things will happen, and where. A ring that runs out like a clock also shows how long is left to choose.
- Pointing at any part of a body means that body, and a bit beside it too. From a tilted camera a mouse on the chest hits the ground **behind** it, so test bodies before ground.
- Long flight to a moving target: follow it, or keep the flight short. A spot chosen 2 s earlier is empty on arrival.
- Check: ten presses at a walking target. Every miss must be one the player can explain.

## J12 Answer no as well
- Immune, blocked, out of reach, still waiting, not enough stamina: each has its own small answer, on the target or on the button. If it lasts, show how long.
- Numbers on hits: only the player's own. Fast shots are added up for about half a second. Colour says what took the hit (body, armour, shield).

## J13 Heavy is not slow
- Show weight in the pose, the step, the sound, the settling and what breaks. A heavier class may move slower than a lighter one, but first try the speed at which it is fun.
- A load costs something the player can manage, such as stamina, instead of the speed needed to get away.
- If a load changes nothing the player can see, it looks broken: show the cost where it is paid.
- Carrying: arms and upper body hold still, the legs go on.

## J14 Rhythm
- Keep one early press, not a queue. Defence cuts the recovery; the next hit still waits its time, so cancelling never makes the chain faster.
- The last hit of a chain has the longest recovery.
- **Measure the chain in the running game** and compare it with the number the damage was worked out from.

## J15 Silent actions
Read the code and list every moment that answers with nothing. Easily missed: a button held until its ring is full; something **becoming** ready; something ending; a timer in its last seconds; another player doing something to you; the result screen; a passive that goes off. One row each: moment, what happens today, what fits. The sound skill fills the sounds, the owner picks.
