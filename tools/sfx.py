"""Design game sounds in layers, and measure what a model cannot hear.

Usage (needs ffmpeg, Python 3.9+, numpy, Pillow):
  python -I tools/sfx.py index   <folder> [<folder> ...] -o library.json --licence "CC0"
  python -I tools/sfx.py find    library.json "metal shutter slam" [--max 2.0] [--min 0.1] [--hits 1] [--top 12]
  python -I tools/sfx.py render  recipe.json -o <out_dir> [--only id,id] [--ogg]
  python -I tools/sfx.py measure <file> [<file> ...] [-o <out_dir>]
  python -I tools/sfx.py mux     <clip.mp4> <sound.wav> -o <out.mp4> [--keep-original -12]
  python -I tools/sfx.py page    options.json -o picker.html

The recipe format, the picker format and the meaning of every number: tools/README.md.
Nothing here downloads anything. Every source keeps the licence it was indexed with.
"""
import argparse
import base64
import html
import json
import math
import os
import random
import re
import subprocess
import sys
import tempfile
import wave

import numpy as np

SR = 48000
AUDIO = (".wav", ".ogg", ".mp3", ".flac", ".aif", ".aiff", ".m4a")
# Loudest 400 ms, K-weighted. Starting numbers, to be corrected by the owner's ear.
TARGETS = {"ui": -26.0, "small": -23.0, "medium": -20.0, "big": -17.0, "moment": -14.0, "loop": -32.0}
PEAK_CEILING = -1.0


# ---------- reading and writing ----------

def load(path, start=None, end=None):
    """Any audio file -> float array (n, 2) at SR."""
    ch = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries", "stream=channels", "-of", "csv=p=0", path],
                        stdout=subprocess.PIPE).stdout.strip()
    # One channel is copied to both ears. ffmpeg's own upmix would take 3 dB off.
    spread = ["-af", "pan=stereo|c0=c0|c1=c0"] if ch == b"1" else ["-ac", "2"]
    cmd = ["ffmpeg", "-v", "error", "-i", path, "-vn"] + spread + ["-ar", str(SR), "-f", "f32le", "-"]
    p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if p.returncode:
        raise SystemExit("cannot read %s: %s" % (path, p.stderr.decode("utf8", "replace").strip()[:200]))
    x = np.frombuffer(p.stdout, dtype=np.float32).reshape(-1, 2).astype(np.float64)
    a = int((start or 0) * SR)
    b = int(end * SR) if end else len(x)
    return x[a:b].copy()


def save(path, x, mono=False):
    """16-bit WAV with a little dither."""
    if mono:
        x = x.mean(axis=1, keepdims=True)
    rng = np.random.default_rng(1)
    d = (rng.random(x.shape) - rng.random(x.shape)) / 32768.0
    y = np.clip(x + d * (np.abs(x) > 0), -1, 1 - 1 / 32768)
    with wave.open(path, "wb") as w:
        w.setnchannels(x.shape[1])
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((y * 32767).astype("<i2").tobytes())


def encode(wav, out):
    args = ["-c:a", "libvorbis", "-q:a", "5"] if out.endswith(".ogg") else ["-c:a", "libmp3lame", "-q:a", "3"]
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", wav] + args + [out], check=True)


# ---------- signal helpers ----------

def db(v):
    return 20 * math.log10(max(float(v), 1e-9))


def amp(d):
    return 10 ** (d / 20.0)


def spectrum_filter(x, gain_of_freq, pad=0.05):
    """Zero-phase filter: gain_of_freq(freqs) -> gains."""
    n = len(x)
    if n == 0:
        return x
    m = n + int(pad * SR)
    size = 1 << (m - 1).bit_length()
    f = np.fft.rfftfreq(size, 1 / SR)
    return np.fft.irfft(np.fft.rfft(x, size, axis=0) * gain_of_freq(f)[:, None], size, axis=0)[:n]


def highpass(x, hz, order=2):
    return spectrum_filter(x, lambda f: 1 / np.sqrt(1 + (hz / np.maximum(f, 1e-3)) ** (2 * order)))


def lowpass(x, hz, order=2):
    return spectrum_filter(x, lambda f: 1 / np.sqrt(1 + (f / hz) ** (2 * order)))


def bell(x, hz, gain_db, octaves=1.0):
    def g(f):
        d = np.log2(np.maximum(f, 1.0) / hz) / (octaves / 2)
        return amp(1) ** (gain_db * np.exp(-0.5 * d * d))
    return spectrum_filter(x, g)


# ITU-R BS.1770 pre-filter, coefficients for 48 kHz (b0, b1, b2, a1, a2).
K_STAGES = ((1.53512485958697, -2.69169618940638, 1.19839281085285, -1.69065929318241, 0.73248077421585),
            (1.0, -2.0, 1.0, -1.99004745483398, 0.99007225036621))


def k_weight(x):
    def g(f):
        z = np.exp(-2j * np.pi * f / SR)
        h = np.ones(len(f))
        for b0, b1, b2, a1, a2 in K_STAGES:
            h = h * np.abs((b0 + b1 * z + b2 * z * z) / (1 + a1 * z + a2 * z * z))
        return h
    return spectrum_filter(x, g, 0.2)


def loudness(x):
    """Loudest 400 ms in LUFS. A shorter sound is padded with silence, as the ear integrates it."""
    k = k_weight(np.vstack([x, np.zeros((int(0.4 * SR), 2))]))
    e = np.cumsum(np.vstack([np.zeros((1, 2)), k ** 2]), axis=0)
    w = int(0.4 * SR)
    p = (e[w:] - e[:-w]) / w
    return -0.691 + 10 * math.log10(max(p.sum(axis=1).max(), 1e-12))


def true_peak(x):
    if len(x) == 0:
        return -180.0
    n = len(x)
    size = 1 << (n - 1).bit_length() if n > 1 else 2
    X = np.fft.rfft(x, size, axis=0)
    Y = np.zeros((size * 2 + 1, 2), dtype=complex)
    Y[:len(X)] = X
    return db(np.abs(np.fft.irfft(Y, size * 4, axis=0) * 4).max())


def envelope(x, ms=5):
    w = max(1, int(ms * SR / 1000))
    m = np.sqrt((x ** 2).mean(axis=1) if x.ndim == 2 else x ** 2)
    n = len(m) // w
    return np.sqrt((m[:n * w].reshape(n, w) ** 2).mean(axis=1)) if n else np.array([np.abs(x).max() if len(x) else 0])


def trim_silence(x, floor=-55):
    if not len(x):
        return x
    m = np.abs(x).max(axis=1)
    on = np.nonzero(m > m.max() * amp(floor))[0]
    return x[max(0, on[0] - int(0.001 * SR)):on[-1] + 1] if len(on) else x


def hit_starts(x):
    """Where each separate hit begins, in samples."""
    e = envelope(x, 5)
    e = np.concatenate([[0.0], e / max(e.max(), 1e-9)])
    out, last = [], -99
    for i in range(1, len(e)):
        if e[i] > amp(-14) and e[i] > e[max(0, i - 8):i].min() * 2.2 and i - last > 14:
            out.append(int((i - 1) * 0.005 * SR))
            last = i
    return out or [0]


def one_hit(x, number, longest=1.5):
    """Hit 1, 2, 3 ... of a take that holds several, until it has faded or the next begins."""
    h = hit_starts(x)
    k = min(max(number, 1), len(h)) - 1
    a = max(0, h[k] - int(0.006 * SR))
    b = h[k + 1] - int(0.006 * SR) if k + 1 < len(h) else len(x)
    y = x[a:min(b, a + int(longest * SR))]
    e = envelope(y, 5)
    top = int(e.argmax())
    quiet = np.nonzero(e[top:] < e.max() * amp(-40))[0]
    return y[:int((top + quiet[0] + 1) * 0.005 * SR)] if len(quiet) else y


def resample(x, rate):
    """rate 2.0 = twice as fast and an octave higher."""
    if abs(rate - 1) < 1e-6 or len(x) < 2:
        return x
    if rate > 1:
        x = lowpass(x, SR / 2 / rate * 0.95, 8)
    n = len(x)
    size = 1 << (n - 1).bit_length()
    X = np.fft.rfft(x, size, axis=0)
    Y = np.zeros((size * 2 + 1, 2), dtype=complex)
    Y[:len(X)] = X
    up = np.fft.irfft(Y, size * 4, axis=0)[:n * 4] * 4
    t = np.arange(int(n / rate)) * rate * 4
    grid = np.arange(len(up))
    return np.stack([np.interp(t, grid, up[:, c]) for c in (0, 1)], axis=1)


def fade(x, fin, fout):
    n = len(x)
    a, b = min(n, int(fin * SR)), min(n, int(fout * SR))
    x = x.copy()
    if a:
        x[:a] *= (0.5 - 0.5 * np.cos(np.linspace(0, math.pi, a)))[:, None]
    if b:
        x[n - b:] *= (0.5 + 0.5 * np.cos(np.linspace(0, math.pi, b)))[:, None]
    return x


def crush(x, hz, bits=8):
    """Cheap old game sample: hold each value at a low rate, with few steps."""
    k = max(1, int(round(SR / float(hz))))
    x = lowpass(x, hz * 0.45, 4)
    y = np.repeat(x[::k], k, axis=0)[:len(x)]
    top = max(float(np.abs(y).max()), 1e-9)
    q = 2 ** (bits - 1)
    return np.round(y / top * q) / q * top


def room(x, seconds, mix, bright=6000, seed=7):
    """A small space: early reflections plus a decaying noise tail."""
    rng = np.random.default_rng(seed)
    n = int(seconds * SR)
    t = np.arange(n) / SR
    ir = rng.standard_normal((n, 2)) * np.exp(-6.9 * t / seconds)[:, None]
    ir = lowpass(ir, bright)
    ir[:int(0.004 * SR)] = 0
    for ms, g in ((7, .5), (13, .4), (19, .3), (29, .25)):
        i = int(ms * SR / 1000)
        if i < n:
            ir[i] += g * np.abs(ir).max() * 4
    ir /= np.sqrt((ir ** 2).sum(axis=0)).max()
    m = len(x) + n
    size = 1 << (m - 1).bit_length()
    wet = np.fft.irfft(np.fft.rfft(x, size, axis=0) * np.fft.rfft(ir, size, axis=0), size, axis=0)[:m]
    out = np.zeros((m, 2))
    out[:len(x)] = x
    return out + wet * mix


# ---------- synthesis: for the parts no recording has ----------

def synth(spec, seed):
    kind = spec["kind"]
    d = float(spec.get("dur", 0.3))
    n = int(d * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)

    def sweep(a, b, curve=1.0):
        return a * (b / a) ** ((t / max(d, 1e-6)) ** curve)

    if kind == "thump":            # weight under a hit: a sine that falls
        f = spec.get("to", 45) + (spec.get("from", 140) - spec.get("to", 45)) * np.exp(-t * spec.get("drop", 28))
        y = np.sin(2 * math.pi * np.cumsum(f) / SR) * np.exp(-t * 5.0 / d)
    elif kind == "tone":           # blips and rises; harmonics = [1, .3, ...]
        f = sweep(spec["from"], spec.get("to", spec["from"]), spec.get("curve", 1.0))
        ph = 2 * math.pi * np.cumsum(f) / SR
        y = sum(a * np.sin(ph * (i + 1)) for i, a in enumerate(spec.get("harmonics", [1, .25, .1])))
        y = y * np.exp(-t * spec.get("decay", 4.0) / d)
    elif kind == "bell":           # struck metal, glass, plastic: partials with their own decay
        y = np.zeros(n)
        for i, (r, a) in enumerate(spec.get("partials", [[1, 1], [2.76, .5], [5.4, .25], [8.9, .12]])):
            y += a * np.sin(2 * math.pi * spec["hz"] * r * t + rng.random() * 6.28) * np.exp(-t * (4.0 + 2.2 * i) / d)
    elif kind in ("whoosh", "noise"):   # air: band-passed noise, centre moves from -> to
        z = rng.standard_normal(n + 4096)
        hop, win = 512, 2048
        w = np.hanning(win)
        y = np.zeros(n + 4096)
        f = np.fft.rfftfreq(win, 1 / SR)
        for i in range(0, n + 4096 - win, hop):
            p = min(1.0, i / max(n, 1))
            c = spec.get("from", 500) * (spec.get("to", spec.get("from", 500)) / spec.get("from", 500)) ** p
            g = np.exp(-0.5 * (np.log2(np.maximum(f, 1) / c) / spec.get("octaves", 1.0)) ** 2)
            y[i:i + win] += np.fft.irfft(np.fft.rfft(z[i:i + win] * w) * g, win) * w
        y = y[1024:1024 + n]
        pk = spec.get("peak", 0.5)
        if kind == "whoosh":
            y *= np.where(t < pk * d, (t / max(pk * d, 1e-6)) ** 2, np.maximum(0, 1 - (t - pk * d) / max(d - pk * d, 1e-6)) ** 2)
        else:
            y *= np.exp(-t * spec.get("decay", 5.0) / d)
    elif kind == "crackle":        # sparks, paper, static: random small clicks
        y = np.zeros(n)
        for i in rng.integers(0, max(1, n - 200), int(spec.get("rate", 60) * d)):
            k = np.arange(180)
            y[i:i + 180] += rng.uniform(.2, 1) * rng.choice([-1, 1]) * np.exp(-k / rng.uniform(4, 40)) * np.sin(k * rng.uniform(.2, 1.6))
        y *= np.exp(-t * spec.get("decay", 1.0) / d)
    else:
        raise SystemExit("unknown synth kind: %s" % kind)
    y = y / max(np.abs(y).max(), 1e-9)
    return np.stack([y, y], axis=1)


# ---------- rendering ----------

def layer_audio(L, base, variant, seed):
    if "synth" in L:
        x = synth(L["synth"], seed)
    else:
        src = L["src"]
        src = src[variant % len(src)] if isinstance(src, list) else src
        path = src if os.path.isabs(src) else os.path.join(base, src)
        a, b = L.get("trim", [None, None])
        x = load(path, a, b)
        if L.get("autotrim", True):
            x = trim_silence(x, L.get("floor", -55))
        if L.get("hit"):
            x = one_hit(x, L["hit"])
        x = x / max(np.abs(x).max(), 1e-9)
    if L.get("mono"):
        x = np.repeat(x.mean(axis=1, keepdims=True), 2, axis=1)
    if L.get("reverse"):
        x = x[::-1].copy()
    if L.get("pitch"):
        x = resample(x, 2 ** (L["pitch"] / 12.0))
    if L.get("dur"):
        x = x[:int(L["dur"] * SR)]
    if L.get("hp"):
        x = highpass(x, L["hp"])
    if L.get("lp"):
        x = lowpass(x, L["lp"])
    for hz, g, o in L.get("eq", []):
        x = bell(x, hz, g, o)
    if L.get("drive"):
        k = 1 + L["drive"]
        x = np.tanh(x * k) / math.tanh(k)
    # A layer cut short with "dur" fades over its last quarter, or it ends like a dropped plate.
    fi, fo = L.get("fade", [0.001, max(0.02, L["dur"] * 0.25) if L.get("dur") else 0.02])
    x = fade(x, fi, fo)
    if L.get("decay"):
        x = x * np.exp(-np.arange(len(x)) / SR * L["decay"])[:, None]
    p = L.get("pan", 0)
    if p:
        x = x * np.array([[min(1, 1 - p), min(1, 1 + p)]])
    return x * amp(L.get("gain", 0))


def render_sound(sid, S, base, variant=0):
    rng = np.random.default_rng(abs(hash_str(sid)) + variant * 101)
    v = S.get("vary", {})
    parts, end = [], 0
    for i, L0 in enumerate(S["layers"]):
        L = dict(L0)
        if variant:
            L["pitch"] = L.get("pitch", 0) + rng.uniform(-1, 1) * v.get("pitch", 0.6)
            L["gain"] = L.get("gain", 0) + rng.uniform(-1, 1) * v.get("gain", 1.0)
        x = layer_audio(L, base, variant, hash_str(sid) + i * 13 + variant * 101)
        for rep in L.get("repeat", [0.0]):
            at = L.get("at", 0.0) + rep
            if L.get("align") == "peak" and len(x):
                at -= np.abs(x).max(axis=1).argmax() / SR
            parts.append((max(0, int(at * SR)), x))
            end = max(end, parts[-1][0] + len(x))
    mix = np.zeros((end + 1, 2))
    for a, x in parts:
        mix[a:a + len(x)] += x
    if S.get("room"):
        mix = room(mix, S["room"].get("seconds", .3), S["room"].get("mix", .15), S["room"].get("bright", 6000))
    mix = highpass(mix, S.get("low_cut", 30))
    if S.get("mono"):
        mix = np.repeat(mix.mean(axis=1, keepdims=True), 2, axis=1)
    if S.get("crush"):
        mix = crush(mix, *S["crush"])
    if S.get("lp"):
        mix = lowpass(mix, S["lp"])
    if S.get("drive"):
        k = (1 + S["drive"]) / max(np.abs(mix).max(), 1e-9)
        mix = np.tanh(mix * k)
    if S.get("length"):
        mix = mix[:int(S["length"] * SR)]
    if S.get("loop"):
        n = int(S.get("loop_fade", 0.25) * SR)
        if len(mix) <= 2 * n:
            raise SystemExit("%s: too short to loop, needs more than twice loop_fade" % sid)
        r = np.linspace(0, math.pi / 2, n)[:, None]
        mix[:n] = mix[:n] * np.sin(r) + mix[-n:] * np.cos(r)
        mix = mix[:-n]
    else:
        env = envelope(mix, 5)
        on = np.nonzero(env > env.max() * amp(-50))[0]
        mix = mix[:min(len(mix), int((on[-1] + 4) * 0.005 * SR))] if len(on) else mix
        mix = fade(mix, 0.0008, min(0.03, len(mix) / SR / 4))
    want = S.get("lufs", TARGETS[S.get("size", "small")])
    gain = want - loudness(mix)
    mix = mix * amp(gain)
    tp = true_peak(mix)
    short_by = 0.0
    if tp > PEAK_CEILING:
        # A gentle limiter first: only the loudest tips. What is left comes off as plain gain.
        lim = amp(PEAK_CEILING - 0.3)
        over = min(tp - PEAK_CEILING, 4.0)
        k = lim * amp(-over * 0.6)
        m = np.abs(mix)
        mix = np.sign(mix) * np.where(m > k, k + (lim - k) * np.tanh((m - k) / max(lim - k, 1e-6)), m)
        tp = true_peak(mix)
        if tp > PEAK_CEILING:
            mix *= amp(PEAK_CEILING - tp)
        short_by = want - loudness(mix)
    return mix, short_by


def hash_str(s):
    h = 2166136261
    for c in s.encode("utf8"):
        h = ((h ^ c) * 16777619) & 0x7FFFFFFF
    return h


# ---------- measuring: the substitute for ears ----------

def features(x):
    x = np.asarray(x)
    pk = np.abs(x).max() if len(x) else 0
    if pk < 1e-6:
        return {"silent": True, "dur": round(len(x) / SR, 3)}
    env = envelope(x, 5)
    e = env / env.max()
    on = np.nonzero(e > amp(-40))[0]
    start, stop = on[0] * .005, (on[-1] + 1) * .005
    peak_i = int(e.argmax())
    rise = np.nonzero(e[:peak_i + 1] > amp(-20))[0]
    hits = len(hit_starts(x))
    m = x.mean(axis=1)
    size = 1 << max(12, (len(m) - 1).bit_length())
    P = np.abs(np.fft.rfft(m, size)) ** 2
    f = np.fft.rfftfreq(size, 1 / SR)
    tot = P[f > 20].sum() + 1e-20

    def share(a, b):
        return round(float(P[(f >= a) & (f < b)].sum() / tot), 3)

    mono = np.sqrt((m ** 2).mean())
    stereo = np.sqrt((x ** 2).mean())
    return {
        "dur": round(len(x) / SR, 3), "start": round(start, 3), "stop": round(stop, 3),
        "attack_ms": int((peak_i - (rise[0] if len(rise) else 0)) * 5), "peak_at": round(peak_i * .005, 3),
        "hits": hits, "lufs": round(loudness(x), 1), "true_peak": round(true_peak(x), 1),
        "centre_hz": int((P * f)[f > 20].sum() / tot),
        "low": share(20, 150), "body": share(150, 800), "mid": share(800, 3000), "bright": share(3000, 8000), "air": share(8000, SR / 2),
        "mono_loss_db": round(db(stereo) - db(mono), 1),
        "edge_start": round(db(np.abs(x[:24]).max() / pk), 0), "edge_end": round(db(np.abs(x[-24:]).max() / pk), 0),
        "dc": round(float(abs(x.mean()) / pk), 4),
    }


def warnings(F, loop=False, clip=False):
    if F.get("silent"):
        return ["FAIL silent"]
    w = []
    if F["true_peak"] > -0.3:
        w.append("FAIL clips (true peak %.1f)" % F["true_peak"])
    if not loop and F["edge_start"] > -12 and F["attack_ms"] > 0:
        w.append("WARN starts mid-wave: may click")
    if not loop and F["edge_end"] > -40:
        w.append("WARN cut off at the end: may click")
    if not loop and not clip and F["start"] > 0.02:
        w.append("WARN %d ms of silence before it starts: it will feel late" % (F["start"] * 1000))
    if F["dc"] > 0.02:
        w.append("WARN offset from zero")
    if F["mono_loss_db"] > 3.5:
        w.append("WARN loses %.1f dB in mono: phones and 3D emitters will thin it" % F["mono_loss_db"])
    if F["bright"] + F["air"] > 0.75:
        w.append("NOTE very bright: may be tiring if it plays often")
    if F["low"] > 0.8:
        w.append("NOTE almost all low: nearly silent on a phone speaker")
    return w


def spectrogram(x, path, title=""):
    from PIL import Image, ImageDraw
    W, H, top = 720, 260, 60
    m = x.mean(axis=1)
    win = 2048
    hop = max(1, (len(m) + win) // W)
    z = np.concatenate([np.zeros(win // 2), m, np.zeros(win)])
    fr = np.stack([z[i * hop:i * hop + win] for i in range(W) if i * hop + win <= len(z)])
    S = 20 * np.log10(np.abs(np.fft.rfft(fr * np.hanning(win), axis=1)) + 1e-7)
    S = np.clip((S - S.max() + 80) / 80, 0, 1)
    f = np.geomspace(40, 20000, H)[::-1]
    idx = np.clip((f / (SR / win)).astype(int), 0, S.shape[1] - 1)
    G = S[:, idx].T
    stops = np.array([[8, 8, 20], [70, 20, 110], [200, 50, 80], [250, 150, 40], [255, 250, 200]], float)
    p = G * 4
    i = np.minimum(p.astype(int), 3)
    rgb = stops[i] + (stops[i + 1] - stops[i]) * (p - i)[..., None]
    im = Image.new("RGB", (W, H + top + 18), (16, 18, 24))
    im.paste(Image.fromarray(rgb.astype("uint8")), (0, top))
    d = ImageDraw.Draw(im)
    for c in range(W):
        a, b = int(c * len(m) / W), int((c + 1) * len(m) / W)
        if b > a:
            v = np.abs(m[a:b]).max() * (top / 2 - 12)
            d.line((c, top / 2 + 6 - v, c, top / 2 + 6 + v), fill=(150, 200, 255))
    d.text((4, 1), title, fill=(240, 240, 240))
    for hz in (100, 1000, 10000):
        y = top + int(np.abs(f - hz).argmin())
        d.line((0, y, W, y), fill=(90, 90, 100))
        d.text((2, y - 11), "%d Hz" % hz, fill=(200, 200, 200))
    d.text((2, H + top + 3), "0 s", fill=(200, 200, 200))
    d.text((W - 50, H + top + 3), "%.2f s" % (len(m) / SR), fill=(200, 200, 200))
    im.save(path)


# ---------- commands ----------

def cmd_index(a):
    items, bad = [], 0
    for root in a.folders:
        for d, _, fs in os.walk(root):
            for f in sorted(fs):
                if not f.lower().endswith(AUDIO):
                    continue
                p = os.path.join(d, f)
                try:
                    x = load(p)
                    if len(x) > a.max * SR:
                        x = x[:int(a.max * SR)]
                    F = features(x)
                except SystemExit:
                    bad += 1
                    continue
                if F.get("silent"):
                    continue
                words = re.sub(r"[^a-z0-9]+", " ", re.sub(r"([a-z])([A-Z])", r"\1 \2", os.path.relpath(p, root)).lower())
                items.append({"path": os.path.abspath(p), "words": words, "licence": a.licence, **F})
    with open(a.out, "w", encoding="utf8") as h:
        json.dump(items, h)
    print("%d sounds indexed, %d unreadable -> %s" % (len(items), bad, a.out))


def cmd_find(a):
    items = json.load(open(a.library, encoding="utf8"))
    q = a.words.lower().split()
    out = []
    for it in items:
        toks = it["words"].split()
        s = sum(2 if w in toks else (1 if any(t.startswith(w) or (len(t) > 3 and w.startswith(t)) for t in toks) else 0) for w in q)
        if not s or it["stop"] - it["start"] > a.max or it["stop"] - it["start"] < a.min or (a.hits and it["hits"] != a.hits):
            continue
        out.append((s, it))
    out.sort(key=lambda p: (-p[0], p[1]["dur"]))
    for s, it in out[:a.top]:
        print("%d  %5.2fs hits %d  attack %3dms  centre %5dHz  low %.2f bright %.2f  %s  [%s]" % (
            s, it["stop"] - it["start"], it["hits"], it["attack_ms"], it["centre_hz"], it["low"], it["bright"] + it["air"], it["path"], it["licence"]))
    if not out:
        print("nothing found")


def cmd_render(a):
    R = json.load(open(a.recipe, encoding="utf8"))
    base = R.get("base", os.path.dirname(os.path.abspath(a.recipe)))
    os.makedirs(a.out, exist_ok=True)
    only = set(a.only.split(",")) if a.only else None
    report = {}
    for sid, S in R["sounds"].items():
        if only and sid not in only:
            continue
        for v in range(S.get("variants", 1)):
            name = sid if S.get("variants", 1) == 1 else "%s_%d" % (sid, v + 1)
            x, short_by = render_sound(sid, S, base, v)
            p = os.path.join(a.out, name + ".wav")
            save(p, x, S.get("mono"))
            if a.ogg:
                encode(p, p[:-4] + ".ogg")
            F = features(x)
            w = warnings(F, S.get("loop"), S.get("clip"))
            if short_by > 1.5:
                w.append("NOTE %.1f dB quieter than asked: the peak is the limit. Add body or length, not gain" % short_by)
            report[name] = {**F, "warnings": w}
            print("%-26s %5.2fs  %6.1f LUFS  peak %5.1f  attack %3dms  centre %5dHz  %s" % (
                name, F["dur"], F["lufs"], F["true_peak"], F["attack_ms"], F["centre_hz"], "; ".join(w) or "ok"))
    with open(os.path.join(a.out, "report.json"), "w", encoding="utf8") as h:
        json.dump(report, h, indent=1)


def cmd_measure(a):
    for p in a.files:
        x = load(p)
        F = features(x)
        print(os.path.basename(p), json.dumps(F))
        for w in warnings(F):
            print("  ", w)
        if a.out and not F.get("silent"):
            os.makedirs(a.out, exist_ok=True)
            spectrogram(x, os.path.join(a.out, os.path.splitext(os.path.basename(p))[0] + ".png"),
                        "%s  %.2f s  %.1f LUFS" % (os.path.basename(p), F["dur"], F["lufs"]))


def cmd_mux(a):
    has = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=index", "-of", "csv=p=0", a.clip],
                         stdout=subprocess.PIPE).stdout.strip()
    cmd = ["ffmpeg", "-v", "error", "-y", "-i", a.clip, "-i", a.sound]
    if a.keep_original is not None and has:
        cmd += ["-filter_complex", "[0:a]volume=%gdB[o];[o][1:a]amix=inputs=2:normalize=0:duration=longest[m]" % a.keep_original,
                "-map", "0:v", "-map", "[m]"]
    else:
        cmd += ["-map", "0:v", "-map", "1:a"]
    subprocess.run(cmd + ["-c:v", "copy", "-c:a", "aac", "-b:a", "192k", a.out], check=True)
    print("wrote", a.out)


PAGE = """<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>%(title)s</title><meta name="claude:search" content="%(title)s. A page for choosing game sounds by ear: press play on each option, pick one or none, leave a note, and copy the picks as text."><style>
:root{color-scheme:dark;--bg:#12141a;--card:#1b1f29;--line:#343b4b;--ink:#eef0f5;--dim:#aeb6c6;--pick:#f4eed2}
*{box-sizing:border-box;margin:0}body{background:var(--bg);color:var(--ink);font:16px/1.5 "Segoe UI",system-ui,sans-serif;padding:0 16px 150px}
main{max-width:980px;margin:auto}h1{font-size:26px;margin:28px 0 8px;text-wrap:balance}.lead{color:var(--dim);max-width:68ch}
section{background:var(--card);border-radius:10px;padding:16px;margin-top:14px}h2{font-size:18px}section>p{color:var(--dim);font-size:15px;margin:2px 0 12px}
.o{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:10px}.c{border:2px solid var(--line);border-radius:8px;padding:10px;display:flex;flex-direction:column;gap:8px}
.c:has(input:checked){border-color:var(--pick)}button{font:inherit;color:var(--ink);background:#2b3343;border:1px solid #4a556d;border-radius:8px;padding:10px 12px;min-height:44px;cursor:pointer;text-align:left}
button:hover{background:#38425a}button.on{background:var(--pick);color:#0a0c10}.p{display:flex;gap:10px;width:100%%;flex:1}.p b{flex:none}
label{display:inline-flex;gap:8px;align-items:center;min-height:32px;cursor:pointer}input[type=radio]{width:20px;height:20px;accent-color:var(--pick)}
.m{display:flex;justify-content:space-between;gap:8px;color:var(--dim);font-size:14px;flex-wrap:wrap}.n{margin-top:10px;display:flex;flex-wrap:wrap;gap:8px 16px;align-items:center;color:var(--dim)}
input[type=text]{flex:1;min-width:180px;font:inherit;font-size:15px;background:#12151d;color:var(--ink);border:1px solid var(--line);border-radius:6px;padding:7px 9px}
:focus-visible{outline:3px solid #7fb4ff;outline-offset:2px}footer{position:fixed;left:0;right:0;bottom:0;background:#0d0f14;border-top:1px solid var(--line);padding:10px 16px}
footer>div{max-width:980px;margin:auto;display:flex;flex-wrap:wrap;gap:8px 16px;align-items:center}#t{flex-basis:100%%;height:70px;background:#12151d;color:var(--ink);border:1px solid var(--line);border-radius:6px;padding:8px;font:14px/1.4 inherit}#t[hidden]{display:none}
</style></head><body><main><h1>%(title)s</h1><p class="lead">%(lead)s</p>%(body)s</main>
<footer><div><label>Volume <input type="range" id="v" min="0" max="100" value="80"></label><button id="copy">Copy my picks</button><span id="s" role="status"></span><textarea id="t" readonly hidden aria-label="Your picks as text"></textarea></div></footer>
<script>
const A=%(audio)s,$=s=>[...document.querySelectorAll(s)];let cur=null,btn=null,keep={};
const KEY=%(key)s;try{keep=JSON.parse(localStorage.getItem(KEY)||'{}')}catch(e){}
function stop(){if(cur){cur.pause();cur=null}if(btn){btn.classList.remove('on');btn=null}}
$('.p').forEach(b=>b.onclick=()=>{const same=btn===b;stop();if(same&&b.dataset.loop)return;cur=new Audio(A[b.dataset.k]);cur.volume=v.value/100;cur.loop=!!b.dataset.loop;btn=b;b.classList.add('on');cur.onended=stop;cur.play().catch(()=>{s.textContent='This browser blocked the sound. Press again.';stop()})});
v.oninput=()=>{if(cur)cur.volume=v.value/100};
function save(){keep={};$('section').forEach(x=>{const r=x.querySelector('input:checked'),n=x.querySelector('input[type=text]').value.trim();if(r||n)keep[x.id]=[r?r.value:'',n]});try{localStorage.setItem(KEY,JSON.stringify(keep))}catch(e){}s.textContent=$('section input:checked').length+' of '+$('section').length+' picked'}
$('section').forEach(x=>{const k=keep[x.id];if(!k)return;const r=[...x.querySelectorAll('input[type=radio]')].find(i=>i.value===k[0]);if(r)r.checked=true;x.querySelector('input[type=text]').value=k[1]||''});
document.addEventListener('change',save);document.addEventListener('input',save);save();
copy.onclick=()=>{save();const o='Sound picks:\\n'+$('section').map(x=>{const k=keep[x.id]||['',''];return x.querySelector('h2').textContent+': '+(k[0]==='-'?'none of these':k[0]||'not picked')+(k[1]?' ('+k[1]+')':'')}).join('\\n');t.hidden=false;t.value=o;t.select();(navigator.clipboard?navigator.clipboard.writeText(o):Promise.reject()).then(()=>s.textContent='Copied. Paste it in the chat.').catch(()=>{s.textContent=document.execCommand('copy')?'Copied. Paste it in the chat.':'Copy the text in the box.'})};
</script></body></html>"""


def cmd_page(a):
    O = json.load(open(a.options, encoding="utf8"))
    base = os.path.dirname(os.path.abspath(a.options))
    E = html.escape
    audio, body = [], []
    with tempfile.TemporaryDirectory() as tmp:
        order = {}
        for g in O["groups"]:
            cards = []
            options = list(g["options"])
            if not (a.keep_order or g.get("keep_order")):    # the first box gets picked more often
                random.Random("%s %s" % (O.get("title", ""), g["id"])).shuffle(options)
            order[g["id"]] = {"ABCDEFGH"[i]: o["file"] for i, o in enumerate(options)}
            for i, o in enumerate(options):
                p = o["file"] if os.path.isabs(o["file"]) else os.path.join(base, o["file"])
                if o.get("loop"):          # mp3 pads both ends, which would put a gap in every loop
                    play, kind = os.path.join(tmp, "x.wav"), "wav"
                    save(play, load(p))
                else:
                    play, kind = os.path.join(tmp, "x.mp3"), "mpeg"
                    encode(p, play)
                audio.append("data:audio/%s;base64," % kind + base64.b64encode(open(play, "rb").read()).decode())
                letter = "ABCDEFGH"[i]
                sec = len(load(p)) / SR
                cards.append('<div class="c"><button class="p" data-k="%d"%s><b aria-hidden="true">&#9654;</b><span>%s</span></button><div class="m"><label><input type="radio" name="%s" value="%s">Pick %s</label><span>%.1f s%s</span></div></div>' % (
                    len(audio) - 1, ' data-loop="1"' if o.get("loop") else "", E(o["text"]), E(g["id"]), letter, letter, sec, ", loops" if o.get("loop") else ""))
            body.append('<section id="%s"><h2>%s</h2><p>%s</p><div class="o">%s</div><div class="n"><label><input type="radio" name="%s" value="-">None of these</label><input type="text" aria-label="What is wrong or missing: %s" placeholder="What is wrong or missing?"></div></section>' % (
                E(g["id"]), E(g["title"]), E(g["note"]), "".join(cards), E(g["id"]), E(g["title"])))
    out = PAGE % {"title": E(O["title"]), "lead": E(O["lead"]), "body": "".join(body), "audio": json.dumps(audio), "key": json.dumps("sfx-" + O["title"])}
    with open(a.out, "w", encoding="utf8") as h:
        h.write(out)
    with open(os.path.splitext(a.out)[0] + ".order.json", "w", encoding="utf8") as f:
        json.dump(order, f, indent=1)     # which file each letter was
    print("wrote %s, %d sounds, %.1f MB" % (a.out, len(audio), len(out) / 1e6))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    p = sp.add_parser("index"); p.add_argument("folders", nargs="+"); p.add_argument("-o", "--out", required=True)
    p.add_argument("--licence", required=True); p.add_argument("--max", type=float, default=20); p.set_defaults(fn=cmd_index)
    p = sp.add_parser("find"); p.add_argument("library"); p.add_argument("words"); p.add_argument("--max", type=float, default=99)
    p.add_argument("--min", type=float, default=0); p.add_argument("--hits", type=int); p.add_argument("--top", type=int, default=12); p.set_defaults(fn=cmd_find)
    p = sp.add_parser("render"); p.add_argument("recipe"); p.add_argument("-o", "--out", required=True); p.add_argument("--only"); p.add_argument("--ogg", action="store_true"); p.set_defaults(fn=cmd_render)
    p = sp.add_parser("measure"); p.add_argument("files", nargs="+"); p.add_argument("-o", "--out"); p.set_defaults(fn=cmd_measure)
    p = sp.add_parser("mux"); p.add_argument("clip"); p.add_argument("sound"); p.add_argument("-o", "--out", required=True); p.add_argument("--keep-original", type=float); p.set_defaults(fn=cmd_mux)
    p = sp.add_parser("page"); p.add_argument("options"); p.add_argument("-o", "--out", required=True); p.add_argument("--keep-order", action="store_true"); p.set_defaults(fn=cmd_page)
    a = ap.parse_args()
    a.fn(a)


if __name__ == "__main__":
    sys.exit(main())
