"""Find pauses to shorten. Prints a JSON list of [start, end] cuts that shrink every silence
longer than MIN_GAP down to KEEP seconds (half kept on each side).

Usage: python3 -I find_pauses.py <audio.wav 16k mono> [keep=0.24] [min_gap=0.28] [thr_over_floor_db=8]"""
import json
import sys
import wave

import numpy as np

wf = wave.open(sys.argv[1]); sr = wf.getframerate()
keep = float(sys.argv[2]) if len(sys.argv) > 2 else 0.24
min_gap = float(sys.argv[3]) if len(sys.argv) > 3 else 0.28
over = float(sys.argv[4]) if len(sys.argv) > 4 else 8
a = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16).astype(float) / 32768
hop = int(0.02 * sr)
db = np.array([20 * np.log10(np.sqrt(np.mean(a[i:i + hop] ** 2)) + 1e-9) for i in range(0, len(a) - hop, hop)])
db = np.convolve(db, np.ones(3) / 3, "same")
sil = db < np.percentile(db, 10) + over
cuts, i = [], 0
while i < len(db):
    if sil[i]:
        j = i
        while j < len(db) and sil[j]:
            j += 1
        a0, b0 = i * 0.02, j * 0.02
        if b0 - a0 >= min_gap:
            if a0 < 0.1:
                cuts.append([0.0, round(b0 - 0.15, 3)])
            elif b0 - a0 > keep + 0.05:
                lead = min(0.13, keep / 2)
                cuts.append([round(a0 + lead, 3), round(b0 - (keep - lead), 3)])
        i = j
    else:
        i += 1
print(json.dumps(cuts))
