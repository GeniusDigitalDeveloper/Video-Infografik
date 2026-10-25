"""Jana suara AI (Microsoft Edge Neural TTS, Bahasa Melayu) untuk setiap scene.

Output:
  audio/voice_s1.mp3 .. voice_s5.mp3   - narasi setiap scene
  video/timeline.js                    - masa mula scene + masa setiap perkataan (untuk sari kata & animasi)

Guna: python3 scripts/generate_voice.py [--voice ms-MY-OsmanNeural]
"""
import argparse
import asyncio
import json
import os
import ssl
import subprocess
from pathlib import Path

import certifi

# Dalam persekitaran dengan proksi TLS, guna CA bundle sistem jika ditetapkan.
if os.environ.get("SSL_CERT_FILE"):
    certifi.where = lambda: os.environ["SSL_CERT_FILE"]

import edge_tts  # noqa: E402  (mesti diimport selepas certifi ditetapkan)

ROOT = Path(__file__).resolve().parent.parent

# (tajuk scene, mula, tamat, offset suara dalam scene, kelajuan, skrip)
SCENES = [
    ("Pembukaan", 0, 7, 0.4, "+8%",
     "Tahukah anda? Emas yang dimiliki mungkin mewajibkan kita mengeluarkan zakat."),
    ("Kenali Kewajipan", 7, 18, 0.2, "+16%",
     "Zakat emas bergantung pada jenis pemilikan, jumlah emas dan syarat yang ditetapkan. "
     "Emas simpanan dan emas perhiasan yang dipakai mempunyai kaedah pengiraan yang berbeza."),
    ("Fahami Nisab", 18, 30, 0.2, "+20%",
     "Bagi emas simpanan, nisab lazimnya bersamaan 85 gram emas. Apabila cukup nisab dan haul, "
     "iaitu tempoh setahun Hijrah, zakat wajib dikeluarkan tertakluk pada syarat yang berkenaan."),
    ("Cara Pengiraan", 30, 45, 0.4, "+10%",
     "Kadar zakat emas ialah dua perpuluhan lima peratus. Contohnya, jika nilai emas yang wajib "
     "dizakatkan ialah sepuluh ribu ringgit, zakatnya ialah dua ratus lima puluh ringgit."),
    ("Penutup", 45, 60, 0.3, "+18%",
     "Jangan biarkan kewajipan ini terlepas pandang. Semak pengiraan emas anda dan tunaikan zakat "
     "melalui pusat zakat rasmi negeri. Sempurnakan zakat, sucikan harta. "
     "Semoga harta kita sentiasa diberkati Allah SWT."),
]


def duration(path):
    out = subprocess.check_output([
        "ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)])
    return float(out)


async def synth(i, text, voice, rate):
    comm = edge_tts.Communicate(text, voice, rate=rate, boundary="WordBoundary")
    words = []
    path = ROOT / "audio" / f"voice_s{i}.mp3"
    with open(path, "wb") as f:
        async for chunk in comm.stream():
            if chunk["type"] == "audio":
                f.write(chunk["data"])
            elif chunk["type"] == "WordBoundary":
                words.append((chunk["offset"] / 1e7, chunk["duration"] / 1e7))
    # Padankan masa perkataan dengan token asal (supaya tanda baca kekal dalam sari kata).
    tokens = text.split()
    assert len(tokens) == len(words), f"scene {i}: {len(tokens)} token vs {len(words)} perkataan"
    return path, [{"w": tok, "t": round(t, 3), "d": round(d, 3)} for tok, (t, d) in zip(tokens, words)]


async def main(voice):
    (ROOT / "audio").mkdir(exist_ok=True)
    timeline = []
    for i, (title, start, end, offset, rate, text) in enumerate(SCENES, 1):
        path, words = await synth(i, text, voice, rate)
        dur = duration(path)
        voice_start = start + offset
        print(f"Scene {i} {title}: suara {dur:.2f}s, mula {voice_start:.1f}s, tamat {voice_start + dur:.2f}s (had {end}s)")
        if voice_start + dur > end:
            print(f"  AMARAN: suara scene {i} melebihi tempoh scene; naikkan kelajuan.")
        timeline.append({
            "title": title, "start": start, "end": end, "voiceStart": voice_start,
            "voiceDur": round(dur, 3),
            "words": [{**w, "t": round(voice_start + w["t"], 3)} for w in words],
        })
    js = "// Dijana oleh scripts/generate_voice.py - jangan sunting secara manual.\nwindow.TIMELINE = " \
        + json.dumps(timeline, ensure_ascii=False, indent=1) + ";\n"
    (ROOT / "video" / "timeline.js").write_text(js, encoding="utf-8")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--voice", default="ms-MY-OsmanNeural",
                    help="ms-MY-OsmanNeural (lelaki) atau ms-MY-YasminNeural (perempuan)")
    asyncio.run(main(ap.parse_args().voice))
