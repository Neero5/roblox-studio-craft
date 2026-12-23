# Sources and licences

Checked on 2026-12-23. Licences change: read the source's own page before a new use, and write each source down in the recipe's `credits`.

## Order to search
1. **The game's own picked sounds** and the owner's folders.
2. **Roblox's library** (Creator Store, audio by the verified Roblox account). Free to use in experiences, no upload, no monthly limit. You get an id, not a file: it can be trimmed with `PlaybackRegion`, sped up and layered at run time, but not edited outside Roblox. In Studio, `AudioPlayer:GetWaveformAsync` lets you measure one.
3. **CC0 recordings.** Any use, no credit needed, may be edited and uploaded.
   - Kenney (kenney.nl): impact, RPG, interface, casino.
   - `github.com/Robj1925/free-sfx-library`: 7,863 files in one catalogue, each source's licence text included. Mixed quality; a few are AI-made (its LICENSE-NOTES says which).
   - `github.com/wyzowl/sfx-kit`: 320 clean synthesised sounds with a description of each. No recordings.
   - Freesound, filtered to CC0. CC BY needs a credit in the game. CC BY-NC is not for a game that earns money.
4. **Sonniss GDC bundles** (sonniss.com): large professional recordings, free, no credit. **Not** to be passed on as sounds, and not to train AI (licence 2.0, 27 August 2026). So: use them inside a game, never commit them to a public repo or share them in a pack. Upload to Roblox as private audio only.
5. **AI generators** (for example ElevenLabs): only on a plan whose terms allow commercial use, and only after the owner agrees.
6. **Record it.** A phone, a quiet room, keys, a drawer, a bag. Often the best source for pickups and cloth.

Never: sounds ripped from games, films, shows or videos; a pack behind a paywall that was not bought; a voice of a real person without their yes.

## Keep the library outside git
Index once: `sfx.py index <folder> -o library.json --licence "CC0"`. One index per licence, so nothing loses its label. The plugin ships no audio.
