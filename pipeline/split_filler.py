"""Find where a word ends and a filler starts inside one window: prints, for each 0.1 s split,
what the head and the tail sound like on their own.

Usage: python3 -I split_filler.py <audio.wav 16k mono> <t0,t1> [<t0,t1> ...]"""
import sys, wave, re, numpy as np
from faster_whisper import WhisperModel
wf = wave.open(sys.argv[1]); sr = wf.getframerate()
a = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0
m = WhisperModel("medium", device="cpu", compute_type="int8", cpu_threads=4)
def hear(t0, t1, prompt="Emm. Aaa. Haa. Umm. Eee."):
    s, _ = m.transcribe(a[int(t0 * sr):int(t1 * sr)], language="ms", beam_size=5, initial_prompt=prompt, without_timestamps=True)
    return " ".join(x.text.strip() for x in s)
hop = int(0.01 * sr)
for spec in sys.argv[2:]:
    t0, t1 = map(float, spec.split(","))
    seg = a[int(t0 * sr):int(t1 * sr)]
    db = [20 * np.log10(np.sqrt(np.mean(seg[i:i + hop] ** 2)) + 1e-9) for i in range(0, len(seg) - hop, hop)]
    print(f"== {t0}-{t1} env(10ms):", " ".join(f"{d:.0f}" for d in db[::3]))
    for cut in np.arange(t0 + 0.15, t1 - 0.12, 0.1):
        print(f"   head {t0:.2f}-{cut:.2f}: {hear(t0, cut, 'Kita ini. Saya. Jadi.')!r:28} tail {cut:.2f}-{t1:.2f}: {hear(cut, t1)!r}")
