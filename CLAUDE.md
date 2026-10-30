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
