---
name: template-mcp
description: Beri template post Metricool (5 perkara) bila pengguna taip "MCP", "template MCP" atau /template-mcp, kemudian schedule post ke semua 5 platform bila template diisi.
---

# Template post Metricool

Bila dipanggil, balas dengan template ini dalam satu code block supaya senang di-copy:

```
1. Video Link : 
2. Caption : 
3. Tajuk YouTube : 
4. Tarikh & masa (waktu Malaysia) : 
5. Draft atau Terbit : 
```

Tambah satu baris pendek di bawahnya: kalau tak pasti masa, tulis "masa terbaik"
di nombor 4, untuk test pilih "Draft", dan kalau ada 2 video, isi 2 link di
nombor 1 (satu video sehari: video 1 hari ini, video 2 esok).

## Bila template dah diisi

1. Semak semua 5 perkara ada. Kalau ada yang kosong, tanya yang kosong sahaja.
2. Kalau nombor 4 ialah "masa terbaik" / "yang sesuai" / dibiarkan pada Metricool,
   pilih masa ikut **masa semasa (realtime)**, bukan esok pagi secara automatik:
   - Semak masa sekarang dulu: `TZ=Asia/Kuala_Lumpur date "+%A %Y-%m-%d %H:%M"`.
   - Panggil `getBestTimeToPostByNetwork` untuk facebook, instagram, tiktok dan
     youtube (brandId `7535342`, timezone `Asia/Kuala_Lumpur`) bagi baki hari ini.
     Threads tiada data waktu terbaik.
   - Kira skor gabungan setiap jam (nilai setiap platform dibahagi nilai maksimum
     platform itu, kemudian purata 4 platform). Hanya ambil jam yang sekurang-kurangnya
     30 minit selepas masa sekarang.
   - Pilih jam terbaik yang **masih tinggal hari ini**. Hanya pindah ke esok kalau
     semua jam yang tinggal hari ini lemah (skor < 40, biasanya selepas 21:00).
   - Elak jadualkan tepat pada waktu solat (Asar, Maghrib, Isyak); post 15–60 minit
     sebelum waktu solat lebih baik.
   - Beritahu pengguna masa yang dipilih dan sebabnya (skor setiap platform).
3. **Satu video sehari.** Kalau pengguna beri lebih dari satu video (contoh 2 link),
   setiap video ialah post berasingan pada **hari berbeza**, berturut-turut:
   - Video 1: slot terbaik yang masih tinggal **hari ini** (ikut langkah 2).
     Kalau baki hari ini lemah (selepas ~21:00), video 1 pergi ke esok.
   - Video 2: slot terbaik **hari berikutnya** (biasanya 10:00 pagi), video 3 hari
     selepas itu, dan seterusnya. Semak `getBestTimeToPostByNetwork` untuk hari itu.
   - Jangan letak dua video yang Claude jadualkan pada hari yang sama.
   - Setiap video tetap pergi ke kelima-lima platform.
   - Kalau caption atau tajuk YouTube hanya diberi sekali, tanya sama ada nak guna
     yang sama untuk semua video.
4. Schedule dengan `createScheduledPost` mengikut peraturan dalam `CLAUDE.md`:
   satu post, kelima-lima platform (facebook, instagram, threads, tiktok, youtube),
   `draft: true` jika pilih Draft.
5. Selepas berjaya, beri `plannerUrl` dan senarai platform yang termasuk.
