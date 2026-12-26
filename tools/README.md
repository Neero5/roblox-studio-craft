# extract.py

```
python -I tools/extract.py <clip.mp4> <out_dir> [--every 1.0] [--width 432] [--crop x,y,w,h] [--start s] [--end s] [--threshold 2.0]
```
Writes `sheet_*.png` (labelled contact sheets), `motion.png` (picture change per frame), `bursts.json` (start/peak/length in ms of each motion burst), `burst_*.png` (every frame of each burst) and `info.json`.

1. Whole clip, `--every 1.0`: what is in it.
2. `--crop` the game area (source pixels) to drop captions and watermarks.
3. Zoom: `--start/--end` around one moment with `--every 0.0334` (each frame at 30 fps). Labels show the time in the original clip.

Outputs go to a scratch folder, not the repo.

# sfx.py

Layers sounds and measures them. Needs ffmpeg, Python 3.9+, numpy, Pillow. Never downloads anything.

```
python -I tools/sfx.py index   <folder> -o library.json --licence "CC0"     read and measure a sound library once
python -I tools/sfx.py find    library.json "metal door" --max 2 --top 12   search it by words, length, hits
python -I tools/sfx.py render  recipe.json -o out --ogg                     build the sounds, write report.json
python -I tools/sfx.py measure out/*.wav -o pictures                        numbers, warnings, spectrograms
python -I tools/sfx.py mux     clip.mp4 out/slam.wav -o with-sound.mp4      put a sound on a clip
python -I tools/sfx.py page    options.json -o picker.html                  a page to pick by ear; shuffles the letters and writes picker.order.json, which says what each letter was (`--keep-order`, or `keep_order` in a group, for old against new)
```

**Recipe:** `{"base": "folder of the sources", "credits": [...], "sounds": {"id": SOUND}}`
- SOUND: `layers`, `size` (ui, small, medium, big, moment, loop) or `lufs`; optional `lp` and `drive` over the whole sound, `crush` [sample rate, bits] for a cheap old-game sound, `mono` true (one channel, for sounds placed in the world), `clip` true (made for a whole clip, so silence at the start is meant), `length`, `low_cut`, `room` {seconds, mix, bright}, `loop` with `loop_fade`, `variants` with `vary` {pitch, gain}.
- LAYER: `src` (a path, or a list that variants rotate through) or `synth`; `at` seconds, `align` "peak" to put its loudest point there, `gain` dB, `pitch` semitones, `trim` [from, to], `floor` dB (raise it to about -32 for takes with room noise before the sound), `hit` n (only the nth hit of a take with several), `dur`, `fade` [in, out], `decay`, `hp`, `lp`, `eq` [[hz, dB, octaves]], `drive`, `reverse`, `pan` -1 to 1, `mono`, `repeat` [offsets].
- `synth` kinds: `thump` (from, to, drop), `tone` (from, to, harmonics, decay), `bell` (hz, partials), `whoosh` (from, to, octaves, peak), `noise` (from, to, decay), `crackle` (rate, decay). All take `dur`.

**Report:** loudness is the loudest 400 ms (ITU-R BS.1770 filter; checked against pyloudnorm on 40 recordings, within 0.05 dB). `low` to `air` are shares of the energy. FAIL and WARN must be fixed or explained; NOTE is for judgement.

**Picker:** `{"title", "lead", "groups": [{"id", "title", "note", "options": [{"file", "text", "loop"}]}]}`. One self-contained page; the owner copies the picks as text.

# pick_page.py

Builds the page on which the owner picks between films, sounds, pictures or small web pages (`.html`). Needs only Python.

```
python -I tools/pick_page.py spec.json -o page [--seed 7] [--keep-order]
```
`spec.json`: `{"title", "lead", "note", "groups": [{"name", "text", "options": [{"file", "id", "poster", "idea", "weak"}]}]}`, paths relative to the spec.
- **Two or more options:** shuffled, numbered, with Winner, Second, None of these and a note. `idea` and `weak` hide behind a button.
- **One option:** Yes or No. `"today": "old.mp4"` adds a switch to what the game has now.
- `"file": ["a.png", "b.png"]` shows several in one option.
- Writes `page/` (put this online, privately) and `page.order.json` beside it: which number was whose. **The key never goes on the page.**

For sounds alone, `sfx.py page` makes one single file. This one is for everything that has a picture.

# check_moves.py

```
python -I tools/check_moves.py moves.json [name ...] [--turn 60] [--rig other.json]
```
Checks movement files (format: `skills/roblox-animation/references/movement-files.md`). WRONG has to be repaired, a note has to be looked at. It cannot say whether a movement looks right.

# check_model.py

```
python -I tools/check_model.py model.glb [--parts] [--no-studs] [--budget 60000]
python -I tools/check_model.py model.glb --to-roblox out.glb
```
Reads a `.glb` without Blender: size, triangles for each part, names, bones, painted colours, texture coordinates, open edges, mirrored parts. WRONG has to be repaired, a note has to be answered. `--to-roblox` moves the painted colours to the scale Roblox expects and refuses to do it twice. It knows only its own marks: a file that another tool has converted looks untouched to it.
