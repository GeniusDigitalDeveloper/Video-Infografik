# SYUKUR — Nota semakan (PREVIEW, belum render final)

## Keputusan kreatif
- **Sumber**: suara asal sahaja (visual video asal tidak digunakan). 1080×1920, 30 fps, 2:15.6.
- **Gaya**: infografik animasi 2D flat, **tiada watak manusia** (atas permintaan; versi 3D dan versi berwatak telah dibuang). Hanya teks besar bergerak + ikon infografik: mata, teropong, rumah, kereta, syiling, neraca, tanda larangan, senarai semak, masjid, hadiah, glob dengan pin, Al-Quran atas rehal, bulan sabit, ribut, hati retak, batu ujian, lencana ✓, jam pasir, laluan masa, pintu syurga, lambang bulan-bintang. Palet: krim #FFF4E0, teal #13534F, emas #F2B33D, koral #E8664A, malam #10233F. Fon Nunito 900 + Amiri (Arab, `assets/fonts`).
- **Struktur**: 16 babak ikut isi ceramah (lihat jadual). Teks besar ikut poin utama, bukan sari kata penuh.
- **Peralihan**: iris, whip, wipe-up dan blur bergilir; setiap babak bertindih 0.35 s supaya tiada bingkai kosong.
- **Safe zone TikTok**: semua teks antara y 200–1330 px dan x 90–990 px; bawah 1330 px hanya bukit/hiasan.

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
- Suara: `assets/audio/voice.mp3` (disunting, −16 LUFS), volum 1.
- Muzik latar: `assets/audio/bgm.mp3`, dijana secara lokal dengan MusicGen (pad ambien + piano lembut, ~70 bpm, tiada dram/vokal), di-loop dengan crossfade; volum 0.16 di bawah suara, fade-out 3 s.
- SFX (Pixabay, bebas royalti, kredit di `assets/sfx/CREDITS.md`): whoosh pada setiap peralihan, pop bila ikon/chip muncul, sparkle pada ayat, "SYUKUR SAJA", "tambah nikmat" dan "SYUKUR" penutup, cinematic whoosh masuk ke ayat, bass impact pada "KUFUR". Jumlah 63 cue.
- **Bunyi diukur, bukan didengar.** Semak sendiri baki muzik/SFX dalam preview.

## Diukur
- `hyperframes check`: 0 ralat (lint, runtime, layout, kontras).
- Amaran dikekalkan: `line_unread` pada baris senarai semak s04 (kelihatan ~2 s; pemeriksa mengira tanda ✗ yang menutupnya sebagai "hilang").

## Paling lemah / boleh diperbaiki
- Ruang kosong antara tajuk dan ikon dalam beberapa babak (s12, s13 separuh kedua, s15).
- Muzik MusicGen berkualiti "cukup"; muzik sebenar (HeyGen catalog atau trek sendiri) akan lebih baik.

## Cara jana semula
`tools/build.py` menjana `index.html` + `compositions/*.html` Jika diedit di Studio, jangan jalankan semula, nanti edit tertimpa.
`python3 tools/build.py .` dari folder projek (perlukan `tools/art.py`, perpustakaan ikon SVG).
