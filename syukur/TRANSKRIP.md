# SYUKUR — Transkrip

Ditranskrip daripada audio asal (Whisper medium, Bahasa Melayu; ayat Al-Quran disemak dengan model Arab).
Masa dalam jadual ialah masa sebelum filler dibuang (tolak ~0.5–3 s selepas setiap filler untuk `assets/audio/voice.mp3`, 2:10).
Transkrip perkataan demi perkataan ada dalam `transcript.json`.

| Masa | Ucapan |
| --- | --- |
| 0:00 | Kadang-kadang kita, kehidupan kita ini tidak pernah rasa cukup dan selalu memandang rezeki dan apa yang orang lain ada. |
| 0:09 | Kita tak nampak apa yang kita ada, apa yang Allah Ta'ala bagi kepada kita, yang sudah ada pada diri kita. |
| 0:15 | Kita tak pernah lihat pada benda itu. Kebanyakannya kita ini melihat apa yang orang ada. |
| 0:20 | Jadi, nasihat saya, pesanan saya, kehidupan kita ini, kita jangan bandingkan ataupun terlalu ikut kepada rezeki ataupun kehidupan orang lain. |
| 0:32 | Sebab apa? Sebab kehidupan kita ini bukan nak tunggu segalanya ada, barulah kita dapat kebahagiaan. |
| 0:39 | Nak tunggu segalanya ada, barulah kita dapat menjalankan amanah kita, kehidupan kita sebagai seorang Muslim, sebagai seorang manusia. |
| 0:48 | Firman Allah Subhanahu wa Ta'ala dalam Surah Ibrahim: |
| 0:52 | لَئِن شَكَرْتُمْ لَأَزِيدَنَّكُمْ ۖ وَلَئِن كَفَرْتُمْ إِنَّ عَذَابِي لَشَدِيدٌ (Ibrahim, 14:7) |
| 0:58 | Sekiranya kamu bersyukur, maka Aku akan tambah nikmat; dan sekiranya kamu kufur, maka ketahuilah azab-Ku amat pedih. |
| 1:07 | Jadi kat sini, nak kata Allah Ta'ala dah beritahu kepada kita semua, umat manusia, umat Islam, |
| 1:13 | apa yang Allah Ta'ala bagi kepada kita ini, syukur saja. Sebab apa? ~~Kita kena syukur.~~ Sebab apabila kita syukur, Allah Ta'ala bagi lagi, |
| 1:24 | Allah Ta'ala akan tambah lagi nikmat, walaupun bukan apa yang kita nak. |
| 1:28 | Kalau kita kufur apa yang Allah Ta'ala bagi, ketahuilah azab Allah Ta'ala itu sangat pedih. Maka kita kena tahu, kita akan dapat seksaan ataupun balasan dosa di akhirat kelak, |
| 1:40 | ataupun balasan yang mana Allah Ta'ala akan uji kita dengan perkara yang lain di atas dunia ini. |
| 1:44 | Jadi syukurlah apa yang kita ada ini. Apa yang kita nak di atas dunia ini, tak semestinya Allah Ta'ala akan bagi terus. |
| 1:52 | Kemungkinan Allah Ta'ala akan bagi di masa hadapan ataupun akan datang, ataupun dalam syurga nanti. |
| 1:58 | Sebab hanya Allah Ta'ala sahaja yang tahu apa yang kita perlukan dalam kehidupan kita. |
| 2:03 | Jadi semoga apa yang saya kongsikan ini memberikan manfaat dan memberikan kita ini bertambah rasa syukur kepada Allah Subhanahu wa Ta'ala. InsyaAllah. |

## Suntingan suara

- Asal 2:38 → disunting 2:10 (−28 s). Suara asal dikekalkan; hanya potong, tiada sintesis.
- Jeda lebih ~0.3 s dipendekkan kepada ~0.24 s; jeda sekitar ayat Al-Quran dikekalkan lebih panjang (0.45–0.55 s) supaya tidak tergesa-gesa.
- Perkataan berulang dibuang: "ketahuilah… **ketahuilah** azab Allah" (yang pertama dipotong, 1:44–1:47 dalam audio asal).
- Filler dibuang (5 tempat, 3.1 s): "ini, **eee**" (0:02), "saya, **eee**" dan "ini, **eee**" (0:23–0:25), "ini, **emm**" (1:16), "**okey/haa**" sebelum "jadi semoga" (2:00). Setiap sambungan disemak semula dengan transkripsi. Senarai: `tools/voice-filler-cuts.json` (masa sebelum potong filler).
- Atas permintaan pengguna: frasa "kita kena syukur" selepas "Sebab apa?" (1:16) dibuang; terus ke "sebab apabila kita syukur…".
- Pembersihan ringan: high-pass 70 Hz, denoise lembut, compressor 2.5:1, loudness −16 LUFS.
- Senarai segmen yang dikekalkan (masa asal): `tools/voice-keep-segments.json`.
