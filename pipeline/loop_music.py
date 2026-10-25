"""Crossfade-loop a music seed to the film length, fade in 2 s / out 4 s.
Then normalise: ffmpeg -i raw.wav -af "highpass=f=60,loudnorm=I=-18:TP=-2" -ar 48000 -ac 2 bgm.wav

Usage: python3 -I loop_music.py <seed.wav> <out.wav> <seconds>"""
import sys

import numpy as np
import soundfile as sf

a, sr = sf.read(sys.argv[1]); a = a[:int((len(a) / sr - 0.4) * sr)]
target, xf = int(float(sys.argv[3]) * sr), int(3 * sr)
fi = np.linspace(0, 1, xf)
out = a.copy()
while len(out) < target:
    out = np.concatenate([out[:-xf], out[-xf:] * np.sqrt(1 - fi) + a[:xf] * np.sqrt(fi), a[xf:]])
out = out[:target]
n = int(2 * sr); out[:n] *= np.linspace(0, 1, n)
n = int(4 * sr); out[-n:] *= np.linspace(1, 0, n)
sf.write(sys.argv[2], out, sr)
