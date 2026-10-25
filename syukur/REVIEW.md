# SYUKUR — Nota semakan (FINAL dirender; juga dipecah kepada Part 1 & Part 2)

## Keputusan kreatif
- **Sumber**: suara asal sahaja (visual video asal tidak digunakan). 1080×1920, 30 fps, 2:11.4.
- **Gaya**: infografik kinetik minimal, ikut *tatabahasa* video rujukan pengguna (bukan kandungannya): latar kelabu-putih bersih, tipografi Oswald 700 huruf besar hitam dengan satu aksen merah #E5402A untuk kata kunci/nombor, pil hitam dan pil putih bernombor merah, kad putih bulat dengan bayang lembut yang masuk condong 3D lalu rata, ikon pepejal ringkas, grid kad condong (babak 9), carta bar + kiraan nombor, garis masa menegak. Tiada watak manusia. Fon: Oswald (tajuk), Montserrat 800 (label), Amiri (Arab, `assets/fonts`).
- **Struktur**: 16 babak ikut isi ceramah (lihat jadual). Teks besar ikut poin utama, bukan sari kata penuh.
- **Peralihan**: blur-dissolve, zoom-blur dan rise-blur bergilir (seperti rujukan); setiap babak bertindih 0.35 s.
- **Safe zone TikTok**: semua teks antara y 200–1330 px dan x 90–990 px; bawah 1330 px kosong.

| Babak | Masa | Poin di skrin |
| --- | --- | --- |
| s01 hook | 0:00 | Kenapa tak pernah rasa CUKUP? · Asyik pandang rezeki orang |
| s02 nampak | 0:09 | Kita tak nampak apa yang KITA ADA (Rumah, Keluarga, Kesihatan, Rezeki) → Tapi asyik tengok milik ORANG |
| s03 bandingkan | 0:20 | Nasihat & pesanan · Jangan BANDINGKAN (neraca + tanda larangan) |
| s04 tunggu | 0:32 | Bahagia BUKAN tunggu segalanya ada (senarai semak 99%) |
| s05 amanah | 0:39 | Jangan tunggu, jalankan AMANAH · sebagai Muslim · sebagai manusia |
| s06 firman | 0:48 | Firman Allah SWT · Surah Ibrahim : 7 (teks Arab) |
| s07 maksud | 0:58 | Jika BERSYUKUR → Allah tambah nikmat · Jika KUFUR → azab-Nya amat pedih |
| s08 umat | 1:07 | Allah dah beritahu kita SEMUA · Umat manusia · Umat Islam |
| s09 syukur saja | 1:14 | Apa yang Allah bagi… SYUKUR SAJA. |
| s10 tambah | 1:20 | Allah BAGI LAGI & tambah nikmat · walaupun bukan apa yang kita nak |
| s11 kufur | 1:28 | Kalau KUFUR… azab Allah SANGAT PEDIH |
| s12 balasan | 1:36 | Balasan dosa di AKHIRAT → atau DIUJI di dunia |
| s13 syukurlah | 1:44 | SYUKURLAH apa yang kita ada → tak semestinya dapat TERUS |
| s14 masa | 1:52 | Mungkin Allah beri… masa hadapan · akan datang · syurga |
| s15 tahu | 1:58 | Hanya ALLAH yang tahu apa yang kita perlukan |
| s16 penutup | 2:03 | Semoga memberi MANFAAT & menambah rasa SYUKUR · InsyaAllah |

## Bunyi
- Suara: `assets/audio/voice.mp3`: jeda dipendekkan, "ketahuilah" berulang, 5 filler (eee/emm/okey) dan frasa "kita kena syukur" (1:16, atas permintaan) dibuang, −16 LUFS, volum 1.
- Muzik latar: `assets/audio/bgm.mp3`, MusicGen lokal dengan prompt "calm premium ambient corporate… soft warm synth pads, gentle felt piano arpeggio, light subtle pulse, no drums, no vocals, 80 bpm", di-loop dengan crossfade; volum 0.14 di bawah suara, fade-out 3 s.
- SFX halus (Pixabay, kredit `assets/sfx/CREDITS.md`), ikut arahan pengguna:
  - **whoosh** bila teks/kad masuk dan pada potongan babak (volum 0.14–0.18);
  - **pop** bila poin utama keluar (0.22–0.4);
  - **tick** (`click-soft`) setiap kali angka naik: 99% (s04) dan +1/+2/+3 (s10, naik serentak dengan setiap bar);
  - **riser** sebelum 3 reveal: ayat Surah Ibrahim, "SYUKUR SAJA.", "SYUKUR" penutup.
  - Tiada sparkle, impact atau cinematic whoosh lagi.
- **Bunyi diukur, bukan didengar.** Semak sendiri baki muzik/SFX dalam preview.

## Diukur
- `hyperframes check`: 0 ralat, 0 amaran (lint, runtime, layout, kontras, kraf).

## Paling lemah / boleh diperbaiki
- Rujukan banyak guna tangkapan skrin UI sebenar; isi ceramah tiada UI, jadi kad/ikon menggantikannya.
- Muzik MusicGen berkualiti "cukup"; muzik sebenar (HeyGen catalog atau trek sendiri) akan lebih baik.

## Output
- Final: `renders/SYUKUR-final-1080x1920.mp4` (2:11, `-q delivery`, −16.3 LUFS) — tidak dalam git.
- Part 1 (1:07): 0:00 → "…azab-Ku amatlah pedih", outro fade hitam 1.5 s. Part 2 (1:14): bermula dengan "dan sekiranya kau kufur…" (sambungan Part 1) → akhir, outro fade hitam. Tiada intro. Jana semula: `tools/split_parts.sh`.

## Cara jana semula
`tools/build.py` menjana `index.html` + `compositions/*.html` Jika diedit di Studio, jangan jalankan semula, nanti edit tertimpa.
`python3 tools/build.py .` dari folder projek (ikon SVG ada dalam fail itu sendiri). Komponen gaya dalam `templates/minimal-kinetic/kit.py`; versi lama (flat berwatak, 3D) ada dalam sejarah git.
