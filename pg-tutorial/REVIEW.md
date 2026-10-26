# PG TUTORIAL — Nota semakan (PREVIEW, belum render final)

## Keputusan kreatif
- **Sumber**: suara asal video sahaja; visual asal diabaikan. Bahagian senyap (rakaman skrin 43 s) dijadikan
  **8 langkah animasi teks** yang menerangkan apa yang dibuat di skrin (permintaan pengguna), dipendekkan ke 29 s.
- **Gaya**: template `minimal-kinetic` (minimalis). **Palet: tema `gold`** (topik simpanan emas Public Gold):
  latar hitam hangat, teks gading, aksen emas cair; jongkong & syiling sentiasa warna emas.
- **Tiada tangkapan skrin / logo sebenar**: telefon dan borang dilukis semula sebagai mock 2D minimalis
  (data contoh: "Nama anda", "DD-MM-YYYY"); hanya link `pg2u.my/PG02634238` dan kod PG02634238 dari video.
- **Angka**: RM100 dan ≈ 0.17 g diambil dari skrin video (0.1701 g pada masa rakaman) dengan nota
  "*ikut harga semasa"; "12 digit tanpa dash" dari gambar yang pengguna beri.

## Storyboard (playbook rule 1)

| Babak | Masa | Kata / tindakan | Maksud | Peranti | Wow? |
| --- | --- | --- | --- | --- | --- |
| s01 hook | 0:00 | "Ramai yang tanya… nak mula simpan emas" | soalan / hook | **chat bubbles** bertimbun + punch "SIMPAN EMAS?" | |
| s02 caranya | 0:04 | "saya tunjuk satu cara yang simple" | nombor/konsep | hero "1" + "Cara simple" + riser | |
| s03 L1 | 0:07 | tekan link di bio | tutorial app | **phone mock** profil + **tap** ripple + **rail 1/8** | ✓ |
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

## Bunyi
- Suara 1.0. Muzik: seed MusicGen yang sama (calm premium ambient corporate), envelope dibakar dalam `bgm.mp3`:
  0.14 di bawah suara, naik ke 0.30 semasa tutorial senyap (ramp 1 s), turun semula sebelum suara akhir; fade-out 3 s.
- SFX halus: whoosh pada potongan babak & kad, pop untuk tap/poin utama (0.14–0.38), tick semasa ring 0→100 %,
  odometer dan kotak IC diisi, riser sebelum tutorial bermula dan sebelum "SIAP!".

## Diukur
- `hyperframes check`: 0 ralat, 0 amaran. Snapshot setiap babak disemak.

## Paling lemah / boleh diperbaiki
- 8 langkah dalam 29 s padat (3.6 s/langkah); boleh dipanjangkan jika mahu lebih santai.
- Suara akhir "Bye!" kekal; boleh dibuang jika tak sesuai.
