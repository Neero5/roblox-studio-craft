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

```lua
-- One world sound: variants, a little random pitch, cleaned up when done.
local function playAt(part: BasePart, def)
	local player = Instance.new("AudioPlayer")
	player.Asset = def.ids[math.random(#def.ids)]
	player.Volume = def.volume or 1
	player.PlaybackSpeed = 2 ^ ((math.random() * 2 - 1) * (def.pitch or 0.6) / 12)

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
