# Timing numbers and code

Each number says where it comes from. "Guess" means Claude's starting point, no evidence yet.

## Hit pause
| Size | Start at | Source |
|---|---|---|
| light, medium | none in a fight of many. In a duel game ask first, then try 0 to 60 and 60 to 100 ms | the owner's choice; the lengths are guesses |
| heavy, unspammable | 100 to 180 ms | guess |
| duel games, for comparison | 8, 12, 15 frames (133, 200, 250 ms) for light, medium, hard | Street Fighter V, [Jason de Heras](https://threadreaderapp.com/thread/1385104062157254660) |

Fighting games may freeze longer because two players share one fight. Devil May Cry 5 pauses on heavy attacks only, God of War on every hit (same source): it is a choice about the character of the game. **The owner chose on 2026-12-27, for a fight with up to nine players: only heavy hits pause.** Take that as the start for other games with many fighters, and ask in a duel.

## Camera
| Size | Shake | Source |
|---|---|---|
| light, medium | none | VFX rule X6 |
| heavy | 0.5 to 1.5 degrees, 200 to 400 ms, decaying | `../../roblox-vfx/references/tiers.md` (guess there too) |

A push in the direction of the hit reads better than a random rattle. Add it to the camera's CFrame after the normal camera update and take it off again; never write the player's aim.

## Other starts (all guesses)
Flinch 80 to 120 ms. Squash on landing 60 to 80 ms down, 120 to 200 ms back with a small overshoot. Damage number appears within 80 ms. Button press 50 ms down. Buffer a press made up to 150 ms too early.

## One table, one runner
Keep an action's parts in one row of data, so timing is tuned in one place.

```lua
-- Beats: when (seconds from contact) and what. Each function is the game's own.
local Beats = {
	HeavySlam = {
		{ at = 0.00, run = function(c) c.sound("SlamHit") end },
		{ at = 0.00, run = function(c) c.effect("SlamFlash") end },
		{ at = 0.00, run = function(c) c.pause({ c.attacker, c.target }, 0.12) end },
		{ at = 0.02, run = function(c) c.camera(1.0, 0.3) end, motion = true },
		{ at = 0.05, run = function(c) c.number(c.damage) end },
	},
}

local function play(name: string, context, reducedMotion: boolean)
	for _, beat in Beats[name] do
		if beat.motion and reducedMotion then
			continue
		end
		if beat.at <= 0 then
			beat.run(context) -- no task.delay for contact: it would slip a frame
		else
			task.delay(beat.at, beat.run, context)
		end
	end
end
```

```lua
-- Pause only these bodies, on this screen. Physics and the server go on.
local pausedUntil: { [AnimationTrack]: number } = {}

local function pause(models: { Model }, seconds: number)
	local untilTime = os.clock() + seconds
	for _, model in models do
		local animator = model:FindFirstChildWhichIsA("Animator", true)
		if not animator then
			continue
		end
		for _, track in animator:GetPlayingAnimationTracks() do
			local already = pausedUntil[track] ~= nil
			local speed = track.Speed
			pausedUntil[track] = untilTime
			track:AdjustSpeed(0.02) -- not 0: a hint of movement looks alive
			if already then
				continue -- the first pause restores the speed, later ones only make it longer
			end
			task.spawn(function()
				while pausedUntil[track] > os.clock() do
					task.wait()
				end
				pausedUntil[track] = nil
				track:AdjustSpeed(speed)
			end)
		end
	end
end
```
