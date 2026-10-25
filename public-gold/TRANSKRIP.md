# PUBLIC GOLD — Transkrip

Ditranskrip daripada audio asal `PGA.mp4` (Whisper medium, Bahasa Melayu), dibetulkan dengan tangan
("Public Code" → Public Gold, "keuangan" → kewangan, "terancam" → terancang).
Masa ialah masa dalam suara yang sudah disunting (`assets/audio/voice.mp3`, 0:52.8).
Transkrip perkataan demi perkataan ada dalam `transcript.json`.

| Masa | Ucapan |
| --- | --- |
| 0:00 | Siapa dekat sini rasa kena tunggu gaji besar dulu, baru boleh menyimpan? |
| 0:04 | Eh, salah tu tuan-tuan. |
| 0:05 | Sebenarnya, kita tak perlu tunggu gaji besar pun untuk mula menyimpan emas. |
| 0:10 | Gaji kecil pun boleh menyimpan, ikut kemampuan masing-masing. |
| 0:13 | Tak kisahlah mula dengan serendah RM100 saja atau lebih. |
| 0:18 | Yang penting, kita kena bina tabiat menyimpan dan konsisten. |
| 0:22 | Tabiat ni tuan-tuan, sesuatu yang kita ulang secara konsisten sampai ia jadi kebiasaan. |
| 0:28 | Contohnya, setiap kali gaji, kita terus asingkan sedikit untuk simpanan sebelum mula berbelanja. |
| 0:34 | Bila dah terbiasa, kita akan lebih berdisiplin dalam menguruskan kewangan. |
| 0:38 | Kita nak bina kewangan yang lebih terancang untuk masa depan. |
| 0:42 | Jadi, jangan tunggu kaya baru nak mula. |
| 0:44 | Mula dengan apa yang kita mampu. |
| 0:46 | Kalau nak tahu lebih lanjut tentang simpanan emas di Public Gold, boleh DM saya. InsyaAllah saya bantu terangkan. |

## Suntingan suara

- Asal 0:57.1 → disunting 0:52.8 (−4.3 s). Suara asal dikekalkan; hanya potong, tiada sintesis.
- 16 jeda lebih ~0.34 s dipendekkan kepada ~0.26 s (`find_pauses.py voice16k.wav 0.26 0.34 5`; tetapan
  lalai 0.24/0.28/8 memotong hujung perkataan dalam rakaman ini, jadi dilonggarkan).
- Nafas/bunyi bukan-ucapan 0.4 s antara "menyimpan?" dan "Eh," dibuang.
- Dengung rendah ("mmm") 0.45 s antara "baru nak mula." dan "Mula dengan…" dibuang; jeda ~0.3 s dikekalkan
  supaya kedua-dua ayat tak bercantum.
- Tiada ayat berulang dalam rakaman ini. Calon filler lain (hujung "menyimpan", "RM100") disemak semula:
  ucapan biasa, dikekalkan.
- Pembersihan ringan: high-pass 70 Hz, denoise lembut, compressor 2.5:1, loudness −16 LUFS.
