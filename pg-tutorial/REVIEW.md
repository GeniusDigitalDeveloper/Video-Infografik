# PG TUTORIAL — Nota semakan (PREVIEW, belum render final)

## Keputusan kreatif (v2–v7, ikut maklum balas pengguna)
- **v7 — bahagian bercakap guna video asal penceramah** (permintaan pengguna): awal (0–6.6 s) dan akhir (59.2–68.5 s)
  memaparkan rakaman asal penuh skrin di bawah infografik (`assets/video/spk_intro.mp4`, `spk_outro.mp4`), dengan potongan
  "Ok" yang sama seperti suara, tajuk asal yang tercetak ditutup dengan tampalan langit bersih, lapisan gelap atas/bawah,
  tema `gold` (teks gading + emas terang atas video), teks hanya di langit (atas) dan badan (bawah), tidak menutup muka.
  Bahagian tutorial kekal latar cerah `gold-light`; peralihan ke/dari tutorial guna `iris`.
- **v8**: grade cahaya studio pada video penceramah (`eq=gamma=1.30:contrast=1.06:saturation=1.14:brightness=0.02,`
  `curves=m='0/0 0.22/0.30 0.5/0.6 0.8/0.86 1/0.98',colortemperature=6000:mix=0.35,unsharp`); satu lapisan gelap tetap di
  index (tidak lagi setiap babak — dahulu ia bertindih/berkelip semasa peralihan); teks atas langit diberi latar kaca gelap;
  "1 cara simple" dialih ke langit. Final: 1080p 60 fps, CRF 12.
- **Sumber**: suara asal di awal & akhir. Bahagian tanpa suara kini memaparkan **rakaman tutorial sebenar**
  (`assets/video/tutorial.mp4`, dikerat ke skrin telefon 504×1094; v4: **diperlahankan ke ~75 % kelajuan asal**
  supaya setiap tindakan jelas, 39 s asal (tolak skrin loading kosong) → 52.8 s; langkah panjang dapat 2 ayat penerangan)
  dalam bingkai telefon di tengah (v6: 364×790 — dibesarkan sedikit atas permintaan pengguna): kiri = nombor langkah + ikon,
  kanan = data penting (link, kod, 18+, 12 digit, RM100, ring, SIAP!), bawah = ayat animasi yang menerangkan
  tindakan dalam video, keluar serentak dengan video. Satu klip video kekal di posisi tetap merentas babak s03–s10 (overlay `Film.overlay`).
- **Palet: tema `gold-light`** (pengguna mahu cerah): latar krim/champagne `#FFFDF7 → #EEDFBE`, teks coklat gelap
  `#2A2014`, aksen emas tua dengan gradien `#D6A43C → #7A5310`; jongkong & syiling kekal warna emas.
- **Angka**: RM100 dan ≈ 0.17 g dari skrin video, dengan nota "*ikut harga semasa"; "12 digit tanpa dash" dari gambar pengguna.

## Storyboard (playbook rule 1)

| Babak | Masa | Kata / tindakan | Maksud | Peranti | Wow? |
| --- | --- | --- | --- | --- | --- |
| s01 hook | 0:00 | "Ramai yang tanya… nak mula simpan emas" | soalan / hook | **chat bubbles** bertimbun + punch "SIMPAN EMAS?" | |
| s02 caranya | 0:04 | "saya tunjuk satu cara yang simple" | nombor/konsep | hero "1" + "Cara simple" + riser | |
| s03–s10 | 0:07–0:40 | 8 langkah tutorial (rakaman sebenar) | tutorial app | **video dalam bingkai telefon** + **rail k/8** + nombor besar + penerangan; peranti kecil: chip link, 4 pil, chip Akaun Dewasa, kad kod PG02634238, **ring** 100 %, **cells** 12 digit, **odometer** RM100, **burst** "SIAP!" | ✓ |
| s04 L2 | 0:10 | website, 4 langkah mudah | proses | typer URL + **flow** 4 nod zig-zag | ✓ |
| s05 L3 | 0:14 | pilih Akaun Dewasa | pilihan | 2 kad pilihan + tap + check + marker "ikut IC" | |
| s06 L4 | 0:17 | isi borang → Proceed | borang | phone mock + 5 medan ditaip (typer) + tap | |
| s07 L5 | 0:21 | download app | progress | **ring** 0→100 % + ticks | |
| s08 L6 | 0:25 | login No. IC | input kod | **cells** 12 kotak ×2 + dash dipotong (HOT) + tap | |
| s09 L7 | 0:28 | beli GAP RM100 | jumlah wang | **odometer** RM100 + timbunan jongkong jatuh | ✓ |
| s10 L8 | 0:32 | pengakuan, bank FPX, bayar | checklist / ganjaran | senarai semak + **burst** syiling + stamp "SIAP!" + riser | ✓ |
| s11 senang | 0:35 | "Senang kan guna akaun emas GAP Public Gold?" | ringkasan | **orbit** 5 langkah sekitar "GAP EMAS" | ✓ |
| s12 CTA | 0:39 | "Apa tunggu lagi? Jom daftar sekarang. Bye!" | CTA | kad link + float | |

Keluarga peranti: chat, phone/tap, flow, choice cards, typed form, ring, cells, odometer, checklist+burst, orbit
(≥6 ✓). Berbanding PUBLIC GOLD (filem sebelum): baru = chat, phone/tap, rail, flow, ring, cells, odometer,
orbit, burst (≥3 ✓); signature berbeza (phone tutorial + rail, bukan jongkong). Entrances: zoom, push, rise,
flip, blur, iris (berputar).

- **Kod dealer PG02634238**: pop-up amaran MERAH (v6) muncul di atas telefon semasa kod ditaip (0:22): lantun masuk,
  cahaya merah berdenyut, riser + pop; kemudian mengecil dan berlabuh di sisi kanan hingga langkah tamat.

## Bunyi
- Suara 1.0. Muzik dua trek (MusicGen lokal), dicampur dalam `bgm.mp3` dengan crossfade 1 s:
  ambient corporate calm 0.17 di bawah suara (≈ −31 LUFS, ~15 dB bawah suara); trek tutorial ringan & bertenaga
  (plucks, perkusi lembut, 100 bpm) 0.82 semasa tutorial (≈ −19 LUFS bersama SFX, supaya tidak sunyi).
- Render draf: suara −16 LUFS, bahagian tutorial −19 LUFS, keseluruhan puncak terhad.
- SFX halus: whoosh pada potongan babak & kad, pop untuk tap/poin utama (0.14–0.38), tick semasa ring 0→100 %,
  odometer dan kotak IC diisi, riser sebelum tutorial bermula dan sebelum "SIAP!".

## Diukur
- `hyperframes check`: 0 ralat, 0 amaran. Snapshot setiap babak disemak.

## Paling lemah / boleh diperbaiki
- 8 langkah dalam 29 s padat (3.6 s/langkah); boleh dipanjangkan jika mahu lebih santai.
- Suara akhir "Bye!" kekal; boleh dibuang jika tak sesuai.
