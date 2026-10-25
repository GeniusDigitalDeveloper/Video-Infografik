"""Bina runut bunyi akhir: suara AI + muzik latar ambien + kesan bunyi (chime/whoosh).

Muzik & kesan bunyi disintesis sendiri (tiada aset berhak cipta).
Output:
  audio/music_sfx.wav          - muzik latar + kesan bunyi
  output/zakat-emas-audio.m4a  - campuran akhir 60 saat (suara di-'duck' atas muzik)

Guna: python3 scripts/build_audio.py   (jalankan generate_voice.py dahulu)
"""
import json
import re
import subprocess
import wave
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
SR = 44100
DUR = 60.0

src = (ROOT / "video" / "timeline.js").read_text(encoding="utf-8")
TL = json.loads(src[src.index("["): src.rindex("]") + 1])


def W(s, prefix, n=1):
    c = 0
    for w in TL[s - 1]["words"]:
        if re.sub(r"[^a-z0-9]", "", w["w"].lower()).startswith(prefix):
            c += 1
            if c == n:
                return w["t"]
    raise KeyError(prefix)


t = np.arange(int(SR * DUR)) / SR
rng = np.random.default_rng(7)


def note(freq):
    # Pad lembut: sinus + sedikit detune + harmonik ke-2 yang perlahan.
    return (np.sin(2 * np.pi * freq * t) + 0.6 * np.sin(2 * np.pi * freq * 1.003 * t + 1.3)
            + 0.15 * np.sin(2 * np.pi * freq * 2 * t + 0.4))


# Progresi kord mengikut scene (D mayor, suasana tenang & khusyuk).
hz = lambda m: 440 * 2 ** ((m - 69) / 12)  # noqa: E731
CHORDS = [
    (0, [50, 57, 62, 66, 69]),    # D  - Pembukaan
    (7, [47, 54, 59, 62, 66]),    # Bm - Kenali Kewajipan
    (18, [43, 50, 55, 59, 62]),   # G  - Fahami Nisab
    (30, [45, 52, 57, 61, 64]),   # A  - Cara Pengiraan
    (45, [43, 50, 55, 59, 66]),   # Gmaj7 -> D
    (53, [50, 57, 62, 66, 69]),   # D  - slogan penutup
]
pad = np.zeros_like(t)
for i, (start, notes) in enumerate(CHORDS):
    end = CHORDS[i + 1][0] if i + 1 < len(CHORDS) else DUR
    env = np.clip((t - start + 0.8) / 1.6, 0, 1) * np.clip((end + 0.8 - t) / 1.6, 0, 1)
    chord = sum(note(hz(m)) for m in notes) / len(notes)
    pad += chord * env
pad *= 0.8 + 0.2 * np.sin(2 * np.pi * 0.15 * t)          # gerakan perlahan
pad *= np.clip(t / 2.5, 0, 1) * np.clip((DUR - t) / 2.0, 0, 1)

# Arpeggio lembut (bunyi "kilauan") setiap separuh saat
arp = np.zeros_like(t)
for i, (start, notes) in enumerate(CHORDS):
    end = CHORDS[i + 1][0] if i + 1 < len(CHORDS) else DUR - 1.5
    k = 0
    for ts in np.arange(start + 0.5, end, 0.5):
        f = hz(notes[[2, 3, 4, 3][k % 4]] + 12)
        k += 1
        n0 = int(ts * SR)
        seg = np.arange(min(int(1.2 * SR), len(t) - n0)) / SR
        arp[n0:n0 + len(seg)] += np.sin(2 * np.pi * f * seg) * np.exp(-seg * 4.5) * 0.25

# Penapis lulus-rendah (domain frekuensi) supaya bunyi lebih lembut
def lowpass(x, cutoff):
    spec = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1 / SR)
    return np.fft.irfft(spec / np.sqrt(1 + (f / cutoff) ** 4), n=len(x))


pad = lowpass(pad, 1800)
arp = lowpass(arp, 3500)

music = 0.22 * pad + 0.10 * arp

# ---------- kesan bunyi ----------
sfx = np.zeros_like(t)


def add(sig, at):
    n0 = int(at * SR)
    n = min(len(sig), len(t) - n0)
    sfx[n0:n0 + n] += sig[:n]


def chime(freq=1318.5, dur=2.5, amp=0.22):
    s = np.arange(int(dur * SR)) / SR
    partials = [(1, 1), (2.76, .45), (5.40, .25), (8.93, .1)]
    sig = sum(a * np.sin(2 * np.pi * freq * r * s) * np.exp(-s * (2.2 + r * 0.9)) for r, a in partials)
    return amp * sig * np.clip(s / 0.004, 0, 1)


def whoosh(dur=0.7, amp=0.12):
    n = int(dur * SR)
    s = np.arange(n) / SR
    noise = rng.standard_normal(n)
    # sapuan jalur: purata bergerak berubah-ubah
    out = np.convolve(noise, np.ones(12) / 12, mode="same") - np.convolve(noise, np.ones(80) / 80, mode="same")
    env = np.sin(np.pi * s / dur) ** 2
    return amp * out * env


for sc in TL[1:]:
    add(whoosh(), sc["start"] - 0.45)
add(chime(1174.7, 3.0, 0.18), 0.3)                       # pembukaan
add(chime(1568.0), W(1, "mewajibkan") - 0.1)            # tajuk ZAKAT EMAS
add(chime(1318.5, 2.0, 0.15), W(3, "85") + 0.7)         # 85 gram
add(chime(987.8, 2.0, 0.2), W(3, "wajib") - 0.05)       # cop WAJIB ZAKAT
add(chime(1760.0, 2.0, 0.15), W(4, "peratus") + 0.4)    # 2.5%
for k in range(5):                                       # syiling RM250
    add(chime(2093 + 180 * k, 0.6, 0.07), W(4, "ringgit", 2) + 0.25 + k * 0.07)
add(chime(1174.7, 3.5, 0.2), W(5, "sempurnakan") - 0.1)  # slogan
add(chime(1568.0, 3.0, 0.12), W(5, "sempurnakan") + 0.05)

mix = music + sfx
mix = mix / max(1e-9, np.abs(mix).max()) * 0.6
stereo = np.stack([mix, np.roll(mix, int(0.012 * SR))], axis=1)  # sedikit lebar stereo
pcm = (np.clip(stereo, -1, 1) * 32767).astype(np.int16)
(ROOT / "audio").mkdir(exist_ok=True)
with wave.open(str(ROOT / "audio" / "music_sfx.wav"), "wb") as f:
    f.setnchannels(2)
    f.setsampwidth(2)
    f.setframerate(SR)
    f.writeframes(pcm.tobytes())

# ---------- campuran akhir dengan ffmpeg ----------
(ROOT / "output").mkdir(exist_ok=True)
cmd = ["ffmpeg", "-y", "-v", "error"]
for i in range(1, len(TL) + 1):
    cmd += ["-i", str(ROOT / "audio" / f"voice_s{i}.mp3")]
cmd += ["-i", str(ROOT / "audio" / "music_sfx.wav")]
n = len(TL)
parts = []
for i, sc in enumerate(TL):
    ms = int(round(sc["voiceStart"] * 1000))
    parts.append(f"[{i}:a]aresample=44100,aformat=channel_layouts=stereo,adelay={ms}|{ms}[v{i}]")
voices = "".join(f"[v{i}]" for i in range(n))
parts.append(f"{voices}amix=inputs={n}:normalize=0,volume=1.0,asplit=2[voice][key]")
parts.append(f"[{n}:a]volume=0.22[bg]")
parts.append("[bg][key]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=400[duck]")
parts.append(f"[voice][duck]amix=inputs=2:normalize=0,apad,atrim=0:{DUR},afade=t=out:st={DUR - 1.2}:d=1.2,"
             "loudnorm=I=-15:TP=-1.5:LRA=11[out]")
cmd += ["-filter_complex", ";".join(parts), "-map", "[out]", "-ar", "44100", "-c:a", "aac", "-b:a", "192k",
        str(ROOT / "output" / "zakat-emas-audio.m4a")]
subprocess.run(cmd, check=True)
print("Siap:", ROOT / "output" / "zakat-emas-audio.m4a")
