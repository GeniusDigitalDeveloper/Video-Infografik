"""Word-level transcript with faster-whisper (Malay by default).

Usage: python3 -I transcribe.py <audio.wav 16k mono> <out.json> [model=medium] [lang=ms]
Reads the WAV with numpy (the installed PyAV is too new for faster-whisper's decoder)."""
import json
import sys
import wave

import numpy as np
from faster_whisper import WhisperModel

audio, out = sys.argv[1], sys.argv[2]
model = sys.argv[3] if len(sys.argv) > 3 else "medium"
lang = sys.argv[4] if len(sys.argv) > 4 else "ms"
wf = wave.open(audio)
a = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0
m = WhisperModel(model, device="cpu", compute_type="int8", cpu_threads=4)
segs, _ = m.transcribe(a, language=lang, word_timestamps=True, beam_size=5)
res = []
for s in segs:
    res.append({"start": s.start, "end": s.end, "text": s.text,
                "words": [{"w": w.word, "s": w.start, "e": w.end, "p": w.probability} for w in s.words]})
    print(f"[{s.start:7.2f}-{s.end:7.2f}] {s.text}", flush=True)
json.dump(res, open(out, "w"), ensure_ascii=False, indent=1)
