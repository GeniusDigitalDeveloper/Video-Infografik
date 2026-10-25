# Video-Infografik

Video infografik 9:16 (Reels, TikTok, Shorts) gaya kolaj kertas, dibina dengan
[Remotion](https://www.remotion.dev/).

## Guna

```bash
npm install
npm run studio                                         # pratonton dalam browser
npx remotion render hibah-hutang out/hibah-hutang.mp4  # render MP4
```

## Struktur

| Folder | Isi |
|---|---|
| `src/videos/` | Data setiap video (babak, tajuk, sari kata, visual) |
| `src/components/` | Kad kertas koyak, latar, watak, prop, cop, teks |
| `src/visuals/` | Jenis visual: `character`, `steps`, `transfer`, `cta` |
| `src/theme.ts` | Palet warna dan font |
| `.claude/skills/video-infografik/` | Arahan untuk Claude membuat video baru |

Video baru: salin `src/videos/hibah-hutang.ts`, ubah kandungan, dan daftarkan
dalam `src/videos/index.ts`.
