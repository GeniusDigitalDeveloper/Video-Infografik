# Analisis Gaya Motion Designer Pro — "AI Motion Masterclass" (Kinetic Text, Glass UI, Timeline, Portfolio Grid)

Tarikh analisis: Jumaat, 30 Oktober 2026 (waktu Malaysia)
Salinan yang sama disimpan dalam setiap repo GitHub ustaz (Video-Claude, Video-Infografik, MUSIC-VIDEO).
Skill pembinaannya: `.claude/skills/motion-pro` (ada dalam setiap repo melalui kit skill).

Sumber: video Google Drive `Copy.mp4` (22.8 saat, 1280x720 landscape, 30fps, audio AAC stereo),
dilihat 2 frame sesaat (45 frame) dan frame utama dalam saiz besar. Iklan kursus
"AI Motion Masterclass" oleh pengajar lain. **Ini rujukan gaya sahaja**: jangan tiru nama,
logo, muka atau teks mereka.

Had analisis (jujur): masa dan easing di bawah ialah **anggaran dari 2 fps**, bukan nilai tepat.
Audio hanya diukur (ada lapisan bunyi berterusan dari 0.3s, tiada senyap); tidak diasingkan
antara muzik dan sound effect. Bila bina, laras dengan mata dan telinga.

---

## 1. Struktur video (7 babak, 22.8s)

| Masa | Babak | Apa berlaku | Teknik |
|---|---|---|---|
| 0.0–1.0 | Pembuka | Huruf "H" ditaip, "Hi, I'm an" + perkataan **"AI Motion"** dalam kotak penyerlah kuning | M2, M3 |
| 1.0–2.0 | Peralihan | Bulatan kuning gergasi mengembang, jadi bulatan avatar | M4 |
| 2.0–5.0 | Profil | Foto dalam bulatan kuning, lencana kecil, nama **ditaip** dengan kursor, tag "6+ Years" pop, butang "Let's Start" + kursor klik | M2, M5, M7 |
| 4.5–5.0 | Keluar | Seluruh kad kabur dan bergerak keluar dengan jejak gerakan (motion blur) | M11 |
| 5.0–8.0 | "What I Teach" | Tajuk besar + titik kuning, tajuk naik ke atas, 3 pil hitam masuk berperingkat | M2, M6 |
| 8.0–12.5 | Timeline | Tetingkap app gelap 3D condong naik, jadi rata, butang SCRIPT→VISUAL→ANIMATION→VOICE→FINAL VIDEO menyala berturutan, bar timeline memanjang, kamera tolak masuk penuhi skrin | M8, M9 |
| 12.5–16.5 | Portfolio grid | Kad menegak pelbagai warna meluncur, grid condong 3D dipan ke tepi, kad glass UI, telefon 3D, tipografi, watak | M9, M10 |
| 16.5–19.5 | Orbit | Grid kabur → bulatan hitam "AI" di tengah, 5 ikon satelit (Script, Voice, Sound, Visual, Motion) mengorbit | M11, M12 |
| 19.5–22.8 | CTA | Butang hitam "ENROLL NOW — harga" kuning, kemudian kunci tajuk **AI MOTION / MASTERCLASS** + sub-tajuk + URL | M2, M13 |

Ritma: purata satu babak setiap ~3 saat, dan **setiap elemen ada masuk dan keluar**. Tiada
elemen yang tiba-tiba muncul atau hilang.

---

## 2. Senarai lengkap skill dan cara edit (M1–M14)

Kod **M** supaya tak bercampur dengan T1–T14 dalam `analisis-gaya-video-brandlogistics.md`.

### M1. Latar mesh gradien lembut
Putih dengan 2–3 gumpalan kuning kabur besar di sudut, bergerak perlahan sepanjang video.
- Bina: 3 `div` bulat, `filter: blur(120px)`, warna kuning 25–35% legap, hanyut ±40px dalam 8s (ease sine).
- Kenapa penting: latar tak pernah statik, jadi tahan lama tanpa nampak sibuk.

### M2. Kinetic text (teks bergerak)
Lima variasi dalam satu video:
1. **Taip dengan kursor**: huruf muncul satu-satu dengan garis kursor berkelip (nama, "H"). 40–70ms setiap huruf.
2. **Kotak penyerlah (highlighter)**: perkataan kunci dalam kotak kuning; teks bertukar dengan **tutup baris (line mask)**, perkataan lama tolak ke atas, baru naik dari bawah.
3. **Tajuk besar + titik berwarna**: "What I Teach" lalu titik kuning pop di hujung (tanda baca jadi aksen).
4. **Tajuk mengecil dan naik** untuk beri ruang kepada kandungan, bukan hilang.
5. **Kunci tajuk akhir**: baris 1 hitam tebal, baris 2 di atas bar penyerlah kuning.
- Bina: pecah teks kepada huruf/perkataan, tiap satu `translateY(100%) → 0` dalam `overflow:hidden`,
  stagger 40–80ms, ease-out-expo. Font padat tebal (Poppins ExtraBold/Black).

### M3. Penyerlah bar (highlighter bar)
Blok warna di belakang kata kunci yang tumbuh dari kiri ke kanan (`scaleX 0→1`, origin kiri, 350–450ms),
teks di atasnya hitam. Digunakan di pembuka dan di kunci tajuk akhir.

### M4. Peralihan bulatan (circle mask reveal)
Bulatan warna aksen mengembang memenuhi skrin, kemudian mengecut menjadi **bingkai avatar**.
Satu bentuk berfungsi sebagai peralihan DAN elemen kandungan, jadi tiada potongan keras.
- Bina: `clip-path: circle(0% → 150%)` lalu bentuk akhir diganti oleh avatar bulat dengan bayang lembut.

### M5. Lencana / stiker terapung
Tag kecil ("6+ Years") pop di tepi avatar dengan putaran sedikit (−6°), overshoot spring, kemudian terapung
naik-turun 4px berterusan.
- Bina: `scale 0 → 1.15 → 1` (spring, damping rendah) + loop `translateY` sinus.

### M6. Pil / chip bertindan berperingkat
Pil hitam dengan ikon bulat kuning; tiap pil masuk 150–200ms selepas yang sebelumnya, **offset melintang
berbeza** (kiri, tengah, kanan) supaya nampak organik, bukan senarai lurus.
- Bina: stagger 0.15s, `y: 30 → 0, opacity 0 → 1`, ease back-out, bayang halus di bawah.

### M7. Kursor palsu + klik (UI storytelling)
Kursor sistem bergerak ke butang, **cincin riak** mengembang pada titik klik, butang berubah keadaan
(hitam → kuning). Memberi rasa "ini app sebenar". Digunakan juga di CTA akhir.
- Bina: SVG kursor ikut laluan lengkung (bukan garis lurus), 600–900ms, `ease-in-out`; riak `scale 0 → 2`, opacity 1 → 0.

### M8. Mockup app/timeline 3D (tetingkap gelap)
Tetingkap app gelap (titik merah/kuning/hijau, tajuk "AI Motion Studio") masuk **condong dalam perspektif**
(`rotateX/rotateY` ~25°), kemudian meluruskan dirinya.
Dalamnya:
- **Laluan pipeline** (SCRIPT → VISUAL → ANIMATION → VOICE → FINAL VIDEO): pil menyala kuning satu demi satu
  mengikut tempat main (playhead).
- **Timeline berlapis**: 5 trek, bar kuning/krim memanjang dari kiri (`scaleX`) dengan stagger; garisan playhead
  menyapu melintang; bentuk gelombang audio pada trek voice.
- **Panel kiri** (bar menu kabur) dan **panel kanan** (slider dengan titik kuning bergerak).
- **Pratonton tengah** menukar kandungan mengikut peringkat (storyboard → visual → bentuk).
- Akhirnya **kamera tolak masuk** (`scale 1 → 1.6`) hingga tetingkap penuhi skrin.
- Bina: satu `div` tetingkap dengan `perspective` pada induk; kandungan dalaman ialah HTML biasa, bukan gambar.

### M9. Glass UI (glassmorphism)
Kad lutsinar beku di atas gradien pastel: `backdrop-filter: blur(20–30px)`, isian putih 35–55%,
sempadan 1px putih 60%, bayang lembut, sudut 24–32px. Contoh dalam video: suis toggle, slider, bola 3D
kuning di belakang kad, ikon bulat berwarna.
- Bina: latar gradien jelas berwarna (kalau latar putih, kesan glass hilang). Satu bentuk berwarna kabur di
  belakang kad. Elemen dalaman (toggle, slider) **bergerak** supaya kad terasa hidup.

### M10. Portfolio grid (galeri kad menegak)
- **Kad menegak** pelbagai warna pastel (hijau, ungu, krim, merah jambu), tiap satu ada **label kategori**
  (pil putih dengan titik kuning: "Glass UI", "Typography", "3D Motion", "Product Commercial", "Character Animation").
- **Kandungan berbeza dalam setiap kad**, memang hidup (teks bertukar, objek bergerak), bukan gambar mati.
- **Dua gerakan serentak**: kad meluncur masuk dari bawah dengan stagger, lalu keseluruhan grid dipan
  melintang dengan **condong 3D** dan sedikit zoom. Baris bergerak pada kelajuan sedikit berbeza (paralaks).
- Berakhir dengan grid mengecil dan **kabur masuk** ke babak seterusnya (bukan potongan).
- Bina: baris `flex` besar di dalam induk `perspective`, `translateX` dengan ease panjang (kelajuan hampir
  malar), `rotateY(-12°) rotateX(6°)`; tiap kad satu komposisi kecil sendiri.

### M11. Gerak kabur & jejak (motion blur / ghost)
Elemen yang keluar laju diberi **jejak kabur** ikut arah gerak (lihat kad profil keluar pada ~4.5s), dan
peralihan babak guna **kabur masuk/keluar** (blur 0 → 20px). Ini beza utama antara animasi "slide biasa" dengan
nampak "sinematik".
- Bina: `filter: blur()` dianimasi bersama `translate`; atau klon elemen opacity 0.3 dengan lengah 2–3 frame.

### M12. Diagram orbit (hub dan satelit)
Bulatan hitam di tengah ("AI" kuning), 2 elips nipis sebagai orbit, 5 ikon bulat putih berlabel mengorbit
perlahan. Menunjukkan "satu enjin, banyak keupayaan".
- Bina: setiap satelit `rotate(θ) translateX(r) rotate(−θ)` supaya ikon kekal tegak; elips ialah SVG nipis.

### M13. Kunci CTA akhir
Butang pil hitam "ENROLL NOW — harga" (harga berwarna kuning), URL kecil dengan ikon glob di bawah, kursor
klik butang. Tajuk produk tinggal sebagai **kunci tajuk** (M2.5). Beri 1.5–2 saat statik pada hujung supaya
boleh dibaca.

### M14. Sistem rekaan (kenapa nampak "pro")
- **Palet sangat terhad**: kuning `#F8D50A`, hitam `#111`, putih. Warna pastel hanya dalam kad portfolio.
- **Satu keluarga font** tebal geometri (Poppins), tiga saiz sahaja: tajuk besar, label kecil, mikro.
- **Bayang lembut berlapis**, tidak pernah garis keras. Sudut bulat konsisten.
- **Gerak konsisten**: sama jenis easing untuk semua masuk, sama untuk semua keluar.
- **Ruang kosong banyak**: satu perkara utama dalam satu masa.
- **Kandungan serantau**: kad portfolio guna tulisan Bengali menunjukkan skala (boleh tukar ke Jawi/Melayu).

---

## 3. Peraturan "smooth macam motion designer" (rumusan)

1. **Tiada easing linear.** Masuk: `expo.out` / `back.out(1.4)`. Keluar: `power2.in` (lebih pantas dari masuk, ~70%).
2. **Stagger sentiasa** 60–200ms untuk lebih dari satu elemen. Tak pernah muncul serentak.
3. **Overshoot kecil** (spring) pada lencana, pil dan butang. Bukan pada teks tajuk besar.
4. **Peralihan bertindih**: babak baru mula masuk ~0.3s **sebelum** babak lama habis keluar.
5. **Tahan 0.4–0.8s** selepas setiap reveal supaya mata sempat baca, kemudian keluar.
6. **Sentiasa ada gerakan halus** semasa tahan (apungan, drift latar, kursor) supaya tak beku.
7. **Kedalaman**: bayang berlapis, perspektif 3D, blur pada elemen jauh/keluar.
8. **Satu fokus setiap babak.** Maksimum 1 tajuk + 1 objek utama.
9. **Kamera maya**: `scale` dan pan perlahan pada seluruh babak (tolak masuk M8, pan M10).
10. **Audio ikut visual**: sound effect ringan (whoosh, pop, klik) pada setiap pop/peralihan, muzik latar sedikit
    lebih perlahan dari SFX.

---

## 4. Peta guna untuk video ustaz

| Jenis video | Guna | Elak |
|---|---|---|
| Promosi program/produk (cabutan bertuah, Pekaya Pahang) | Semua: M2, M5, M6, M7, M10, M13 | Tiada |
| Infografik (statistik, fakta) | M1, M2, M6 senarai pil, M12 hub-satelit | M10 penuh (terlalu berat) |
| Tazkirah pendek | M2 kata kunci, M6 poin, M13 CTA ringkas | M8/M10 (mengganggu ucapan) |
| Siri "belakang tabir" / cara buat | M8 timeline, M9, M10 | Tiada |
| Sirah/kisah | M1, M2 tenang | M7 kursor, M9 (terlalu teknologi) |
| Lirik nasyid | M1, M2 (sari kata) | M7, M8 |

Orientasi: video rujukan **landscape 16:9**. Untuk TikTok/Reels/Shorts, bina **1080x1920** dan susun semula:
elemen 3 lajur jadi satu lajur, pan melintang M10 jadi pan menegak.

Peraturan agama (terpakai pada semua): jangan visualkan Allah, nabi, malaikat atau sahabat; ayat Quran dan hadis
dipapar tenang tanpa gimik; tiada dakwaan duit.

---

## 5. Cara bina dengan tools sedia ada

- **HyperFrames** (HTML + GSAP, render ke MP4): sesuai M1–M13 kerana semuanya CSS/SVG/GSAP. Ikut aliran
  skill `video-ai`.
- **Remotion** (repo Video-Infografik): guna `spring()` dan `interpolate()` untuk M5/M6, `<Sequence>` untuk babak.
- Pelan babak dalam `scenes.json` seperti dokumen brandlogistics bahagian 6, tambah medan `"teknik": "M8"`.
- Simpan komponen yang boleh guna semula (butang+kursor, pil bertindan, tetingkap timeline, kad glass,
  orbit) sebagai blok supaya video seterusnya hanya tukar kandungan.
- Semak sendiri `snapshot` pada masa-masa utama sebelum render, kemudian render 30fps.
