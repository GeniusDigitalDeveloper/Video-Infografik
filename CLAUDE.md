# Video-Infografik

Projek Remotion untuk video infografik 9:16 gaya kolaj kertas (akaun ustazizzul).

- Bila pengguna minta video infografik atau beri topik video, guna skill
  `.claude/skills/video-infografik`.
- Satu video = satu fail data dalam `src/videos/`. Komponen gaya ada dalam
  `src/components/` dan `src/visuals/`.
- Tunjuk skrip kepada pengguna dan dapatkan persetujuan sebelum render penuh.
- MP4 dirender ke `out/` dan tidak di-commit.
- Posting ke media sosial dibuat melalui template "MCP" dalam repo `Video-Claude`
  (kelima-lima platform melalui Metricool).
<!-- claude-kit:mula (diurus oleh Video-Claude/scripts/sync-claude-skills.sh, edit di sana) -->
## Panggilan pengguna

Sentiasa panggil pengguna **"ustaz"** dalam setiap balasan, dalam setiap sesi.
## Gaya teks video (tetap)

Semua teks dalam video ustaz guna **Poppins Bold** dan warna **biru air cerah** sahaja (cadangan
`#4FC3F7`, lebih cerah/aqua pun boleh, kekalkan satu keluarga biru air). Ini termasuk kapsyen,
tajuk, teks bergerak dan teks latar yang watak cakap.

Pengecualian: teks **dalam infografik** (label, angka, carta) ikut gaya infografik sendiri.
Jika teks latar watak sedang bercakap, ia kekal Poppins Bold + biru air cerah.
Terpakai untuk HyperFrames, Remotion dan FFmpeg, dalam semua repo.
<!-- claude-kit:tamat -->

## Gaya video AI (@brandlogistics) — tambahan

Rujukan gaya video motion graphic yang dianalisis dari 9 video TikTok @brandlogistics:
`docs/analisis-gaya-video-brandlogistics.md`. Ia mengandungi bank teknik T1–T14, bila
sesuai dan bila jangan guna ikut jenis video ustaz, dan cara bina.

Bila ustaz taip **"VIDEO AI"**, "template video AI" atau `/video-ai`, guna skill
`.claude/skills/video-ai`: beri template 5 perkara, kemudian bina video dengan
HyperFrames ikut dokumen itu.

Ini tambahan sahaja. Jangan ubah skill, framework atau tools yang sedia ada dalam repo
ini kerananya, kecuali ustaz minta.

## Gaya motion designer pro (kinetic text, glass UI, timeline, portfolio grid) — tambahan

Rujukan gaya dianalisis dari video "AI Motion Masterclass": `docs/analisis-gaya-motion-portfolio.md`
(teknik M1–M14: kinetic text, glass UI, timeline app 3D, portfolio grid, orbit, kursor klik, peraturan
smooth dan peta guna). Bila ustaz taip **"MOTION PRO"**, `/motion-pro`, atau minta teks bergerak, glass UI,
timeline atau grid portfolio yang smooth, guna skill `.claude/skills/motion-pro`.

Ini tambahan sahaja. Jangan ubah skill, framework atau tools sedia ada kerananya, kecuali ustaz minta.

## Aliran kerja jimat kredit: preview dulu, render lepas ustaz setuju — tambahan

Untuk setiap video (HyperFrames, Remotion, FFmpeg) ikut urutan ini, **tanpa pengecualian**:

1. **Preview sahaja dulu.** Bina draf murah: preview/lint/snapshot sahaja, resolusi rendah atau
   beberapa frame kunci. **Jangan render penuh** pada peringkat ini.
2. **Hantar storyboard edit bersama setiap preview.** Setiap kali tunjuk preview, sertakan
   storyboard dalam mesej yang sama: jadual ringkas (masa, babak, teknik, teks/visual, klip sumber,
   audio/SFX) supaya ustaz nampak apa yang akan dirender.
3. **Render penuh hanya bila ustaz sebut "render"** (atau arahan jelas yang sama maksud). Kalau
   ustaz minta ubah suai, ubah storyboard + preview semula, **jangan render lagi**.
4. Selepas render, beritahu lokasi fail dan tunggu arahan seterusnya (post melalui template "MCP").

Tools yang dipasang: **FFmpeg** (potong + mix video), **HyperFrames** (caption + grafik, guna
`npx --yes hyperframes@0.8.201`), **yt-dlp** (simpan reels, `pip install yt-dlp` kalau tiada
dalam sesi baru). Semak dengan `command -v ffmpeg yt-dlp` sebelum mula.

## Template post (panggilan "MCP")

Bila pengguna taip **"MCP"**, "template MCP" atau `/template-mcp`, guna skill
`.claude/skills/template-mcp` dan beri template 5 perkara ini (dalam code block):

```
1. Video Link : 
2. Caption : 
3. Tajuk YouTube : 
4. Tarikh & masa (waktu Malaysia) : 
5. Draft atau Terbit : 
```

Bila nombor 4 ialah "masa terbaik" atau "yang sesuai", ambil waktu terbaik dari
Metricool (`getBestTimeToPostByNetwork`) dan pilih satu masa untuk semua platform.

### Memilih masa post (realtime)

- Sentiasa semak masa sekarang dulu (`TZ=Asia/Kuala_Lumpur date`). Pilih slot
  terbaik yang **masih tinggal hari ini** (sekurang-kurangnya 30 minit dari sekarang),
  bukan 10 pagi esok secara automatik. Pindah ke esok hanya bila baki hari ini lemah.
- **Satu video sehari.** Lebih dari satu video = post berasingan pada hari
  berturut-turut: video 1 slot terbaik yang tinggal hari ini, video 2 slot terbaik
  esok (biasanya 10:00), dan seterusnya. Setiap satu ke kelima-lima platform.
- Langkah penuh ada dalam `.claude/skills/template-mcp/SKILL.md`. Analisis audiens
  dan jadual slot ada dalam `docs/laporan-analisis-medsos.md`.

Slot rujukan (skor gabungan FB+IG+TikTok+YouTube dari Metricool, Okt 2026):

| Hari | Slot terbaik (ikut urutan) |
|---|---|
| Isnin–Khamis | 10:00 → 12:00 → 18:00 → 16:00 → 17:00 |
| Jumaat | 10:00 → 16:00 → 18:00 (elak 12:00–14:30, solat Jumaat) |
| Sabtu–Ahad | 10:00 → 12:00 → 18:00 (semua lebih rendah ~50%) |
| Selepas 15:00 | 16:00 (YouTube/FB) dan 18:00 (TikTok/IG) |
| Selepas 19:00 | 19:00 masih boleh; selepas 21:00 lemah, pindah ke 10:00 esok |

## Metricool posting rules

Every time a post is scheduled through the Metricool MCP
(`createScheduledPost` / `createScheduledPostForReview`), it MUST go to **all**
connected platforms in one post — never just one or a few.

- Brand: `ustazizzul` — `blogId`: `7535342`
- Timezone: `Asia/Kuala_Lumpur` (use it in `publicationDate`)
- Required `providers` (all five, every time):

```json
[
  {"network": "facebook"},
  {"network": "instagram"},
  {"network": "threads"},
  {"network": "tiktok"},
  {"network": "youtube"}
]
```

Include the `networkData` for each of them:

- `facebookData`: `{"type": "REEL"}` for video
- `instagramData`: `{"type": "REEL"}` for video
- `threadsData`: `{}`
- `tiktokData`: `{"privacyOption": "PUBLIC_TO_EVERYONE"}`
- `youtubeData`: `{"title": "...", "type": "short" or "video", "privacy": "public", "madeForKids": false}`

Because YouTube, TikTok and Instagram are included, every post needs a **video**
in `media` and a **YouTube title**. If either is missing, ask the user before
scheduling instead of dropping a platform.

This rule is enforced by the PreToolUse hook in
`.claude/hooks/metricool_all_platforms.py`, which blocks any Metricool post that
is missing one of the platforms. If a platform is connected or disconnected in
Metricool, update `REQUIRED` in that hook and the list above.

