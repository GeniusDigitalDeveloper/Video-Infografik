---
name: video-infografik
description: Buat video infografik 9:16 gaya kolaj kertas (Remotion) dari satu topik. Guna bila pengguna minta "buat video infografik", "video awareness", atau beri topik untuk dijadikan video Reels/TikTok/Shorts.
---

# Video infografik gaya kolaj kertas

Projek ini ialah projek Remotion. Satu video = satu fail data dalam `src/videos/`.
Semua gaya (kad kertas koyak, blok warna, watak, cop, sari kata) sudah siap
dalam `src/components/` dan `src/visuals/`. Untuk video baru, **tulis data sahaja**,
jangan ubah komponen kecuali pengguna minta gaya baru.

## Langkah

1. **Skrip dulu, render kemudian.** Tulis skrip 4–6 babak (jumlah 25–40 saat) dan
   tunjuk kepada pengguna dalam bentuk jadual (babak, kicker, tajuk, sari kata).
   Kandungan agama/undang-undang mesti disemak pengguna sebelum render.
   Jangan reka fakta, hukum atau angka. Kalau tak pasti, tanya.
2. **Tulis data** dalam `src/videos/<slug>.ts` (ikut `src/videos/hibah-hutang.ts`)
   dan daftarkan dalam `src/videos/index.ts`. `id` = slug = nama komposisi.
3. **Semak jenis:** `npm run typecheck`
4. **Jana suara latar** (ElevenLabs, key `ELEVENLABS_API_KEY` sudah ada dalam environment):
   ```bash
   npm run voiceover -- <slug>
   ```
   Naratif setiap babak = medan `voice`, atau gabungan teks `captions` jika
   `voice` kosong. Skrip ini simpan MP3 dan `timing.json` dalam
   `public/voice/<slug>/`, kemudian tempoh babak dan masa sari kata diselaraskan
   dengan suara secara automatik. Babak yang tak berubah tidak dijana semula.
   Commit fail suara supaya render semula tak guna kuota.
5. **Semak frame pegun** sebelum render penuh (render penuh ambil masa ~5 minit
   bagi 30 saat):
   ```bash
   npx remotion still <slug> out/f100.png --frame=100
   ```
   Ambil satu frame lewat setiap babak (babak N bermula pada jumlah tempoh babak
   sebelumnya × 30 − 12 × N frame). Buka gambar dan semak teks tak terkeluar
   kad, sari kata tak lebih 2 baris, dan watak tak bertindih tajuk.
6. **Render:**
   ```bash
   npx remotion render <slug> out/<slug>.mp4
   ```
7. **Hantar MP4 kepada pengguna** (SendUserFile). Folder `out/` ada dalam
   `.gitignore`, jadi jangan commit MP4.
8. **Posting:** guna template "MCP" dalam repo `Video-Claude`. Ia jadualkan ke
   kelima-lima platform melalui Metricool. Video perlu link awam yang boleh
   dimuat turun terus.

## Struktur babak (`SceneSpec`)

| Medan | Panduan |
|---|---|
| `kicker` | 2–3 perkataan, cth. "Awareness · Hibah". Dipaparkan huruf besar. |
| `title` | Baris 1, hitam tegak. Maksimum ~22 aksara supaya muat satu baris. |
| `titleItalic` | Baris 2, hijau italik. Maksimum ~22 aksara. |
| `captions` | Sari kata dalam pil hitam. `at` = saat dari mula babak. Maksimum ~40 aksara setiap satu, selang ~2 saat. |
| `duration` | Saat. Biasanya `at` sari kata terakhir + 2–2.5 saat. |

Babak 1 = soalan atau hook ("Sebenarnya jawapannya..."). Babak terakhir = `cta`.

## Jenis visual

- `character`: watak angkat dua tangan memegang prop `left`/`right`, dengan cop
  pudar `stamp` di belakang. `look`: `{ variant: "kopiah" | "tudung", shirt, scarf }`.
- `steps`: senarai bernombor (3–5 item, ≤ 24 aksara). `highlight` = indeks yang ditonjolkan.
- `transfer`: pemberi serah `prop` kepada penerima, dengan label `fromLabel`/`toLabel`.
- `cta`: watak + nama akaun `handle` dalam label hijau.

Prop (`PropSpec`): `gift`, `heart`, `money`, `house`,
`{ kind: "note", label }` (kertas terakota) dan `{ kind: "document", label }`
(kertas hijau). Label prop ≤ 8 aksara, huruf besar.

Warna ada dalam `src/theme.ts` (`colors.green`, `colors.terracotta`,
`colors.mustard`, `colors.sage`).

## Tambah elemen baru

Bila topik perlukan visual yang tiada (cth. carta, timbangan, rumah besar),
tambah jenis baru dalam `Visual` (`src/types.ts`) dan `VisualView`
(`src/visuals/Visuals.tsx`), atau prop baru dalam `src/components/Props.tsx`.
Lukis dengan bentuk asas SVG dan palet sedia ada supaya gaya kekal sama.

## Suara latar

- Suara lalai: **Brian** (suara bawaan ElevenLabs). Akaun pengguna pelan free,
  jadi API hanya benarkan suara bawaan.
- Suara Melayu **Faizal** (`Wc6X61hTD7yucJMheuLN`) ada dalam akaun, tetapi perlu
  pelan berbayar. Bila pengguna sudah naik taraf, guna
  `ELEVENLABS_VOICE_ID=Wc6X61hTD7yucJMheuLN npm run voiceover -- <slug>` atau
  tukar `VOICE_ID` lalai dalam `scripts/voiceover.ts`.
- Pelan free ElevenLabs: kuota 10,000 aksara sebulan (~400 aksara setiap video).
  Lesen pelan free tidak termasuk penggunaan komersial.
- Ejaan memberi kesan kepada sebutan. Kalau sebutan salah, isi medan `voice`
  dengan ejaan fonetik dan biarkan `captions` dengan ejaan betul.
- Video tanpa suara: jangan jalankan `voiceover`. Tempoh dan masa sari kata
  diambil dari data.
- Jangan minta pengguna tampal key dalam chat.
