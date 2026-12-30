# What the owner picked and refused in screens

Read this in Mode A, before the brief. It is what he said or chose in three finished rounds of UI work, turned into things to do. Evidence with his quotes: `../../../evidence/ui/verdicts-2026-12-30.md` and `verdicts-2026-12-24.md`. A ruling in the game you work on beats everything here.

**[W]** his words. **[P]** read out of his picks. **[C]** Claude's working-out or a number from one game: a start, not a rule. **U1 to U8 are adopted** (2026-12-30); their Check column is Claude's working-out.

## Refused, so do not offer it again
| Refused | Do instead |
|---|---|
| Neon dashboard: dark navy rounded tiles, thin glowing borders, typewriter letters [W] | A look from the game's own material (I1, C1) |
| "just a grid which looks kinda generic", text in every cell [W] | One hero object, big, with price and chances beside it. Keep the grid for things a player owns by the dozen |
| "just one flat card" as a banner [W] | The event dresses the banner: its own object, ground and colour, known before it is read |
| Flat front-view icons [W] | Solids: see Icons below |
| A message as "a simple card" in a game that has a system window [W] | The window of that system |
| A reskin when he asked for a new look [W] | Another idea of the page: other layout, other metaphor |
| Directions "trying too hard to be unique that it's unpractical" [W] | The known arrangement, own material |
| HUD "packed too tight" [W] | Wider and lower; let it breathe sideways |

## How to offer a look
- **He drew or described the arrangement:** keep it, one direction.
- **The arrangement is open and no style is picked:** two or three layouts that differ in *idea*, with real data, on one page, your recommendation marked. Say in one line that this costs more, then do it.
- **A style is picked already:** one good version, yes or no.
- Expect a mix ("A's deck slot and C's card catalog") and one change of mind. Name the parts of each layout so that he can point at them.
- "Rough" is a verdict on finish, not on the direction. Keep the layout and redo the surfaces, icons and spacing.
- When he refuses the same thing twice, write a numbered check into the game's profile so that no later session offers it a third time. [C]

## Rules U1 to U8 (adopted 2026-12-30)
| # | Rule | Check | From |
|---|---|---|---|
| U1 | **Two places, two looks, on purpose.** A safe place and a dangerous one may differ in material, type and motion, if the contrast is the point. Each has one identity (I1), and both share the icon family and the colour meanings. | Put both captures side by side: does the difference say "you are somewhere else now"? | [W] retro below "contrasts well with the main lobby" |
| U2 | **A pattern that stands for a real thing obeys it.** Studs, tiles, bricks, stitches: whole units, one spacing, never cut at an edge. Size the panel in whole units; a bar fills by whole units. | Measure by script: panel size divided by unit has no rest. | [W] "no stud shuold get cut off" |
| U3 | **Mine is never mixed with ours.** A list shows what belongs to the player, or says plainly whose each row is. | Cover the title: can you still tell whose it is? | [W] "so it's clear whats yours" |
| U4 | **Draw it for later.** Lay a list out for the number of items it will have in a year, and test each control with the largest number a player will ever have. | Fill it with three times the items. Spend 500 points: how many clicks? | [W] "later there'll be more upgrades"; "manually click a few hundred times" |
| U5 | **Time to read comes before pressure.** A timed choice gives enough time to read every option once, by a slow reader. | Read all options aloud. That long, at least. One game went to 8 s for three short tickets. | [W] "I could barely get to read what the 3 tickets did" |
| U6 | **What stands in the world obeys the world.** A panel in 3D has a size in studs, is hidden by what is in front of it, has a back, and does not grow as you walk away. A screen in disguise is worse than a screen. | Walk around it. Let a second player look at it from behind. | [W] "it just feels like a UI with extra steps" |
| U7 | **A reward travels to where it is kept.** Coins fly to the exact spot of the counter, and the counter rises as each one lands. The sum is safe on the server first. | Leave the game mid-flight: the money is there. | [W] fly "to where the cash icon is" |
| U8 | **No gap that looks like a fault.** A frame is whole from its first frame; nothing flashes on closing. | Step through the first five and last five frames. | [W] "Make sure there's not flickering on screens that close" |

## The faults he finds himself: look for these first
Every one of these reached him once. Go through them on the capture before he sees it.
1. A label whose dark edge melts into a dark card.
2. The outline of the selected thing drawn *under* its neighbours. The selected one is on top.
3. No room at the end of a scrolling list, so the last row sticks to the edge.
4. A row of buttons that is off centre since one was added or removed.
5. A narrow panel with free space beside it, while its content is squeezed.
6. A panel that ignores Roblox's own top bar: start level with its lower edge.
7. An arrow, marker or ping that points wrong or shows an empty label.
8. A key letter or icon centred by its box and not by what the eye sees. Align by eye, then look again at real size.
9. A window over the thing the player has to watch. Waiting bars go to the bottom edge.
10. Name tags drawn over players and monsters.

## Icons
Asked for as "Icons + full word" where there is room [W]. The finish that got "Yes, wonderful" in a stud world [P], for a 256 px picture [C]:
- a solid, turned a little, with a left and a lower or upper side about 13 and 9 px deep, the sides in a shifted hue and not in a darker grey;
- one dark tinted line around the **whole object** once, about 12 px, never around each part (this is icon art; C2 still holds for panels);
- a hard border between lit and shaded, one sharp shine;
- one family for the whole game. A currency icon from another set was noticed at once;
- judged at 48 px beside the others, not at 256 alone.
Colours inside an icon may ignore the screen's colour meanings.

## Colours that mean something
Keep a short list and never spend them on decoration: danger and closing, guidance, money, each rarity [P]. Colour never carries a meaning alone: add a word, a shape or a place.

## Screens that come and go
Picked in one toy game [P], numbers as a start [C]; they stay inside R1 to R3.
| Moment | What won |
|---|---|
| Window in the safe place | drops 48 px in 100 ms, no bounce, no scaling; side tabs slide out after it, 14 ms apart; all at rest by 182 ms; closes in 110 ms |
| Page to page | old and new travel together in the direction of the tab, 160 ms |
| Pixel or retro screens | three hard steps, 33, 66, 100 ms. Smooth easing breaks the look, so this identity overrides C6 for its wipes |
| Change of place | the picture closes and opens in the shape of the game's own unit, about 700 ms |
Always: start from where things are now, so that a second press half way is fine; the leaving screen takes no input from its first frame; draw a heavy screen once unseen, then start the clock.

## Phone
PC is finished first, unless he says otherwise [W]. Then [P, C]: action buttons on an arc around Roblox's jump button, read at runtime and not assumed; windows become a list on the left and one big thing on the right; nothing to press under 44 points; keep clear of Roblox's own corner and the safe insets; do not multiply sizes by the HUD scale a second time.

## Store pictures
Icon and thumbnails show **the player's own Roblox character** in the game's strongest moment: he swapped a drawn figure for "the actual roblox character" [W]. One thing fills a third to a half of the picture, few words, readable at 130 px. A set tells three things: the prize, the danger, the joke. Numbers on them are true [C].
