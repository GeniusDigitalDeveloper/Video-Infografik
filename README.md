# Video-Infografik

## Zakat Emas: Kewajipan yang Jangan Diabaikan

Video infografik 60 saat (1920×1080, 30fps) dengan suara AI Bahasa Melayu, sari kata yang diselaraskan setiap perkataan, muzik latar dan kesan bunyi.

**Fail akhir:** [`output/zakat-emas.mp4`](output/zakat-emas.mp4)

| Scene | Masa | Kandungan visual |
|---|---|---|
| 1. Pembukaan | 0–7 s | "Tahukah anda?", jongkong emas jatuh, tajuk **ZAKAT EMAS** |
| 2. Kenali Kewajipan | 7–18 s | 3 faktor (jenis pemilikan, jumlah emas, syarat) + perbandingan emas simpanan ≠ emas perhiasan |
| 3. Fahami Nisab | 18–30 s | Cincin pengukur 0 → 85 g, syarat cukup nisab + haul (setahun Hijrah), cop **WAJIB ZAKAT** |
| 4. Cara Pengiraan | 30–45 s | Carta donut 2.5%, contoh RM10,000 × 2.5% = **RM250** |
| 5. Penutup | 45–60 s | Langkah semak & tunaikan di pusat zakat rasmi negeri, slogan *Sempurnakan Zakat, Sucikan Harta* |

### Cara ia dibina

1. **Suara AI** — `scripts/generate_voice.py` menggunakan Microsoft Edge Neural TTS (`ms-MY-OsmanNeural`, suara lelaki Bahasa Melayu). Kelajuan setiap scene dilaraskan supaya narasi muat dalam tempoh scene. Masa setiap perkataan disimpan ke `video/timeline.js` untuk menyelaraskan animasi dan sari kata.
2. **Muzik & kesan bunyi** — `scripts/build_audio.py` mensintesis pad ambien, chime dan whoosh (tiada aset berhak cipta), kemudian mencampurkannya dengan suara (muzik di-*duck* semasa narasi) ke `output/zakat-emas-audio.m4a`.
3. **Animasi** — `video/index.html` + `style.css` + `main.js`. Setiap bingkai dikira daripada masa `t` melalui `window.renderFrame(t)`.
4. **Render** — `scripts/render.js` merakam setiap bingkai dengan Playwright/Chromium (4 pekerja selari), mengekod dengan ffmpeg (H.264) dan menggabungkan audio.

### Jana semula

```bash
pip install edge-tts numpy
python3 scripts/generate_voice.py                 # atau --voice ms-MY-YasminNeural (suara perempuan)
python3 scripts/build_audio.py
node scripts/render.js                            # perlukan playwright + ffmpeg
```

Pratonton dalam pelayar: buka `video/index.html` (main secara langsung dengan audio), atau `video/index.html?t=25` untuk melihat bingkai pada saat ke-25. Tangkapan skrin pantas: `node scripts/snapshot.js 5 20 40`.

Fon: [Poppins](https://fonts.google.com/specimen/Poppins) (SIL Open Font License, lihat `video/fonts/OFL-Poppins.txt`).
