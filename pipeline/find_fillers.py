"""List filler candidates ("emm", "aaa", "eee", "haa"): voiced stretches that no transcribed
word covers, and words held unusually long (a filler fused onto the word). Each candidate is
re-heard on its own so you can see what it is. Confirm the boundary with split_filler.py,
then cut with cut_audio.py.

Usage: python3 -I find_fillers.py <audio.wav 16k mono> <words.json from transcribe.py>"""
import json
import sys
import wave

import numpy as np
from faster_whisper import WhisperModel

wf = wave.open(sys.argv[1]); sr = wf.getframerate()
a = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0
data = json.load(open(sys.argv[2]))
words = [w for s in data for w in s["words"]] if data and "words" in data[0] else data
hop = int(0.02 * sr)
db = np.array([20 * np.log10(np.sqrt(np.mean(a[i:i + hop] ** 2)) + 1e-9) for i in range(0, len(a) - hop, hop)])
thr = np.percentile(db, 10) + 12
cov = np.zeros(len(db), bool)
for w in words:
    cov[int(w["s"] / 0.02):int(w["e"] / 0.02) + 1] = True
voiced = db > thr
m = WhisperModel("medium", device="cpu", compute_type="int8", cpu_threads=4)


def hear(t0, t1):
    s, _ = m.transcribe(a[max(0, int((t0 - 0.05) * sr)):int((t1 + 0.05) * sr)], language="ms", beam_size=5,
                        initial_prompt="Emm. Aaa. Haa. Umm. Eee.", without_timestamps=True)
    return " ".join(x.text.strip() for x in s)


i = 0
while i < len(db):
    if voiced[i] and not cov[i]:
        j = i
        while j < len(db) and voiced[j] and not cov[j]:
            j += 1
        if (j - i) * 0.02 >= 0.15:
            print(f"GAP  {i*0.02:7.2f}-{j*0.02:7.2f} -> {hear(i*0.02, j*0.02)!r}")
        i = j
    else:
        i += 1
for w in words:
    if w["e"] - w["s"] > 0.75:
        print(f"LONG {w['s']:7.2f}-{w['e']:7.2f} {w['w'].strip()!r} -> {hear(w['s'], w['e'])!r}")
