# Roblox audio

From Roblox's own documentation, read on 2026-12-23. Not yet tried in Studio by this plugin.

## Uploading (create.roblox.com/docs/audio/assets)
- mp3, ogg, wav or flac; under 20 MB and 7 minutes; 48 kHz or lower; one track, mono or stereo.
- 100 uploads per 30 days, 2,000 with a verified ID. **So render, let the owner pick, and upload only the picks.**
- New audio is private: grant the experience permission. It goes through moderation, so it may not play at once.
- Ask before every upload.

## Playing it
Roblox now recommends the audio objects and discourages `Sound`, `SoundGroup` and `SoundEffect`. A game that already uses `Sound` keeps using it: do not mix two systems in one feature without asking.

- `AudioPlayer`: `Asset` (`AssetId` is deprecated), `Volume` 0 to 10, `PlaybackSpeed` 0 to 20, `Looping`, `PlaybackRegion` and `LoopRegion` (NumberRange, seconds), `IsReady`, `:Play()`, `.Ended`.
- `AudioEmitter` in a part, `Wire` from player to emitter (3D). `AudioDeviceOutput` instead of an emitter = flat (interface).
- `AudioEmitter:SetDistanceAttenuation({ [distance] = volume })`, volume 0 to 1, with `DistanceAttenuationMode` on `Custom`.
- `AcousticSimulationEnabled` (emitter, listener and `SoundService`): walls muffle, corners bend. Worth proposing in a game with rooms and monsters; measure it on a phone first.
- `AudioFader` changes the level on the way. Put one between a category and the output, so the volume setting reaches everything.

**Quick repeats** (adopted, the owner: sounds triggered quickly "could have a slight pitch change to be less irritating to the ears"). Never the same file twice running, and a pitch that always moves by at least a quarter of its range:

```lua
local lastFile, lastPitch = {}, {}
local random = Random.new()

-- def = { ids = {...}, pitch = semitones either way }
local function pick(name: string, def): (string, number)
	local count, before = #def.ids, lastFile[name]
	local file = 1
	if count > 1 then
		file = if before then (before - 1 + random:NextInteger(1, count - 1)) % count + 1 else random:NextInteger(1, count)
	end
	lastFile[name] = file

	local offset, range = 0, def.pitch or 0
	if range > 0 then
		local old = lastPitch[name]
		repeat
			offset = random:NextNumber(-range, range)
		until not old or math.abs(offset - old) >= range / 4
		lastPitch[name] = offset
	end
	return def.ids[file], 2 ^ (offset / 12)
end
```

Ranges he kept: 0.6 to 0.9 for clicks, pickups, steps and hits; 0.2 to 0.25 for sounds that are notes, so they stay in tune; 0 for long musical endings. Sounds that climb (stacks of cash, keys, cards) play in order with a rise per step, not at random.

```lua
-- One world sound, cleaned up when done.
local function playAt(part: BasePart, name: string, def)
	local player = Instance.new("AudioPlayer")
	player.Asset, player.PlaybackSpeed = pick(name, def)
	player.Volume = def.volume or 1

	local emitter = Instance.new("AudioEmitter")
	emitter.DistanceAttenuationMode = Enum.DistanceAttenuationMode.Custom
	emitter:SetDistanceAttenuation({ [6] = 1, [def.far or 60] = 0 })

	local wire = Instance.new("Wire")
	wire.SourceInstance, wire.TargetInstance = player, emitter
	wire.Parent = player
	player.Parent, emitter.Parent = part, part

	local function clean()
		player:Destroy()
		emitter:Destroy()
	end
	player.Ended:Once(clean)
	task.delay(def.maxSeconds or 10, clean) -- Ended does not fire if it is stopped early
	player:Play()
	return player
end
```

## Rules for code
- **The client plays it.** The one who pressed hears it at once; the server tells the others.
- Preload the frequent ones (`ContentProvider:PreloadAsync`), or the first play is late.
- Numbers live in one table (`id, volume, pitch, far, category`), never at the call.
- Cap copies of one sound: 3 at once, and never twice within 50 ms.
- Every category goes through the player's volume setting, sounds started by the server too.
- Duck, do not shout: for a big hit, pull the others down 4 to 8 dB for its length.
