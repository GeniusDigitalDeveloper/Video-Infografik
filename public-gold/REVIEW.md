# PUBLIC GOLD — Nota semakan (PREVIEW, belum render final)

## Keputusan kreatif
- **Sumber**: suara asal sahaja daripada `PGA.mp4` (visual asal tidak digunakan). 1080×1920, 30 fps, 0:55.
- **Gaya**: template `minimal-kinetic` (tatabahasa: Oswald 700 huruf besar, pil bernombor, kad bulat masuk
  condong lalu rata, ikon pepejal). Tiada watak manusia, tiada 3D.
- **Palet: tema `gold`** (dipilih ikut topik: simpanan emas). Latar hitam hangat `#2E261A → #0B0907`, teks gading
  `#FFF6E0`, aksen emas `#F2C14E` dengan gradien "emas cair" pada kata kunci (GAJI BESAR, EMAS, RM100, TABIAT,
  KEBIASAAN, BERDISIPLIN, TERANCANG, MULA, PUBLIC GOLD), kad hitam dengan garis halus emas, pil emas.
  Merah (`HOT`) hanya untuk yang "salah": SALAH!, tanda ✕ dan garisan potong "gaji besar" / "kaya".
- **Jongkong & syiling emas** sentiasa warna emas sebenar (2D flat, 5 tona kuning–perang `#FFF3C4 → #8F6418`):
  `goldbar` (s03, s04), `goldcoin` (s05), `goldstack` (s12).
- **Ikon baharu** dalam kit: `goldbar`, `goldstack`, `goldcoin`, `wallet`, `piggy`, `repeat`, `chat`, `target`, `plan`.
- **Safe zone TikTok**: semua teks antara y 200–1330 px dan x 90–990 px.

| Babak | Masa | Poin di skrin |
| --- | --- | --- |
| s01 hook | 0:00 | Siapa rasa… kena tunggu GAJI BESAR baru boleh simpan? (bar gaji + jam pasir) |
| s02 salah | 0:04 | EH, SALAH! (cop + tanda ✕) |
| s03 tak perlu | 0:05 | Tak perlu tunggu ~~gaji besar~~ untuk mula simpan EMAS |
| s04 gaji kecil | 0:10 | Gaji kecil pun BOLEH SIMPAN · ikut kemampuan (3 kad: 1 / 2 / 3 jongkong emas) |
| s05 RM100 | 0:13 | Mula dengan serendah RM0→RM100 SAJA! · atau lebih (syiling emas) |
| s06 tabiat | 0:18 | Kita kena bina TABIAT · 1 Menyimpan · 2 Konsisten |
| s07 kebiasaan | 0:22 | Sesuatu yang kita ULANG · grid 21 tanda ✓ · jadi KEBIASAAN |
| s08 contoh | 0:28 | Setiap kali gaji: bar gaji → 1 Simpan (emas) dulu, 2 Belanja (perang gelap) |
| s09 disiplin | 0:34 | Bila dah terbiasa… kita lebih BERDISIPLIN dalam urus kewangan |
| s10 terancang | 0:38 | Kewangan lebih TERANCANG · carta naik "masa depan" |
| s11 mula | 0:42 | Jangan tunggu ~~KAYA~~ baru nak mula → MULA dengan apa yang kita MAMPU |
| s12 CTA | 0:46 | Nak tahu lebih lanjut? Simpanan emas di PUBLIC GOLD · DM SAYA |

## Bunyi
- Suara: `assets/audio/voice.mp3` (lihat `TRANSKRIP.md` untuk suntingan), volum 1.
- Muzik latar: `assets/audio/bgm.mp3`, MusicGen lokal, prompt "calm premium ambient corporate… soft warm synth
  pads, gentle felt piano arpeggio, light subtle pulse, no drums, no vocals, 80 bpm", loop crossfade, volum 0.14,
  fade-out 3 s.
- SFX halus (Pixabay, `assets/sfx/CREDITS.md`):
  - **whoosh** pada setiap potongan babak dan bila kad masuk (0.10–0.18);
  - **pop** bila poin utama keluar (0.2–0.4);
  - **tick** (`click-soft`) 5 kali semasa RM0 → RM100 naik;
  - **riser** sebelum 2 reveal: "RM100" dan "MULA".

## Diukur
- `hyperframes check`: 0 ralat, 0 amaran (lint, runtime, layout, motion, kontras, kraf), juga bila diuji dengan tema
  `emerald`, `ember` dan `ocean`.
- Render draf: 55.0 s, −16.0 LUFS bersepadu, puncak −1.5 dBFS; muzik ~19 dB di bawah suara.
- Bunyi diukur, bukan didengar: semak baki muzik/SFX sendiri dalam preview.

## Paling lemah / boleh diperbaiki
- Babak s02 (SALAH!) hanya ~1.7 s: memang laju ikut ucapan, tapi padat.
- Muzik MusicGen berkualiti "cukup"; trek sebenar akan lebih premium.
- Nama "Public Gold" ditulis sebagai teks biasa (tiada logo rasmi digunakan).

## Cara jana semula
`python3 tools/build.py .` dari folder projek → `npx hyperframes@0.8.198 check` → render.
Draf: `npx hyperframes@0.8.198 render -q draft -o preview/public-gold-draft.mp4` (folder `preview/` tidak di-commit).
