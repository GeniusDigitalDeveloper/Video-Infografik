# SIMPAN GAJI — Nota semakan (PREVIEW, belum render final)

## Keputusan kreatif
- **Format (pilihan pengguna): penceramah + infografik.** Rakaman asal penceramah penuh skrin di bawah infografik
  (`assets/video/speaker.mp4`: grade "studio light", dipotong sama seperti suara supaya bibir/gerak tangan selari,
  punch-in 1.08 berselang pada setiap potongan untuk sorok jump cut, interpolasi gerakan ke **60 fps**, frame akhir
  ditahan 1.6 s). Satu lapisan gelap tetap di index.
- **Teks intro asal dibuang** (permintaan pengguna: "padam teks intro… guna gaya kau"): "DAH LAMA KERJA / Tapi /
  SIMPANAN MASIH TIADA" (0–4 s) dipadam terus dari rakaman (`tools/remove_title.py`: topeng huruf + bayang dicari
  berbanding plat bersih dinding dari saat ~8, diisi dengan plat itu yang dicahayakan semula setiap frame). Animasi masuk
  tajuk itu (0–0.85 s) melintas di atas kepala dan tidak boleh dibersihkan, jadi frame bersih pertama ditahan 0.85 s
  (penceramah berniqab, tiada isu bibir). Diganti intro gaya sendiri: cip mint "SATU SOALAN" → "SIAPA DAH BEKERJA?".
- **Signature baharu: "face bubble".** Setiap babak infografik penuh skrin dibuka dengan penceramah mengecil ke dalam
  bulatan bercahaya mint di atas (lubang bulat pada latar babak + video diskala serentak, jadi muka sentiasa dalam
  bulatan), dan ditutup dengan bulatan membesar semula. 6 kali, berselang dengan babak penceramah penuh — rentak
  "cakap ↔ tunjuk".
- **Palet: tema baharu `midnight`** (pengguna mahu warna berbeza daripada filem emas sebelum ini): biru malam
  `#17254F → #050A1C`, teks putih ais `#F2F7FF`, aksen **mint** `#5EF2C0` (gradien `#DDFFF3 → #1FBF8F`, warna "duit
  bertambah"), aksen kedua **amber** `#FFB547`, merah `#FF5A5F` untuk belanja/boros/baki jatuh. Jongkong emas kekal emas.
  Mint + biru malam juga jelas di atas lampu RGB bilik penceramah.
- **Angka**: tiada angka di skrin yang tidak disebut; carta hanya menunjukkan bentuk (jatuh / naik), tanpa nilai.

## Storyboard (playbook rule 1)

| Babak | Masa (asal) | Kata | Maksud | Peranti | Wow? |
| --- | --- | --- | --- | --- | --- |
| s01 hook | 0:00 | "Satu soalan… siapa dah bekerja… gaji masuk" | soalan / hook | panel kaca + punch "BEKERJA?" + **notifikasi bank** "Gaji dah masuk" ✓ | |
| s02 bulan | 0:06 | "hujung bulan… duit pergi mana?" | duit hilang | **face bubble** + **carta garis menjunam** (merah) + "?" + glitch | ✓ |
| s03 komen | 0:10 | "cuba komen kalau pernah rasa" | ajakan | **kotak komen ditaip** (typer) + butang hantar | |
| s04 masalah | 0:13 | "bukan tak cukup pendapatan, tapi cara menyimpan yang sesuai" | bukan A, tapi B | coretan merah + **venn** Cara simpan ∩ Diri kita = SESUAI + riser | ✓ |
| s05 ubah | 0:20 | "cuba ubah cara kita menyimpan" | perubahan | **papan split-flap** "UBAH / CARA SIMPAN" | ✓ |
| s06 bank | 0:24 | "duit dalam bank, mudah tergoda… terus beli" | godaan | ikon bank + **gauge godaan** → merah + tag Sale/Baru/Promo + stamp "BELI!" | |
| s07 emas | 0:31 | "simpan emas… gram demi gram" | kumpul sedikit-sedikit | **jalur 14 jongkong** jatuh mengisi slot (pictogram) | |
| s08 tambah | 0:36 | "lagi banyak kumpul… simpanan bertambah" | pertumbuhan | carta garis **naik** (cermin s02) + push kamera + percikan | ✓ |
| s09 asing | 0:41 | "asingkan simpanan terlebih dahulu setiap kali gaji" | dulu simpan | **slip gaji dikoyak**: keratan "① Dulu SIMPAN" tercabut | |
| s10 tukar | 0:44 | "sesuai matlamat & kemampuan, tukar sebahagian kepada emas" | syarat → hasil | 2 cip ✓ + **funnel** Gaji → Simpanan → Emas + jongkong + riser | ✓ |
| s11 disiplin | 0:49 | "pelbagaikan simpanan… berdisiplin… tak mudah boros" | 2 manfaat | 2 kad bernombor + perisai + coretan "BOROS" | |
| s12 tanya | 0:57 | "suka berbelanja atau kumpul simpanan?" | pilihan A/B | **jongkang-jongket** Belanja vs Simpan yang condong dua arah | ✓ |
| s13 CTA | 1:03 | "nak belajar simpan emas, DM saya" | CTA | butang **DM** dengan kapal terbang kertas + gelang berdenyut | |

Keluarga peranti: notifikasi, carta garis, typer komen, venn, split-flap, gauge, pictogram jongkong, slip koyak,
funnel, kad manfaat, jongkang-jongket, CTA (≥6 ✓). Berbanding PG TUTORIAL (filem sebelum): baru = face bubble,
carta garis, venn, split-flap, gauge, pictogram, slip koyak, funnel, jongkang-jongket (≥3 ✓); tiada peranti sama
berturut-turut; "wow" kira-kira setiap 10–15 s.

## Bunyi (gaya berbeza daripada filem sebelum)
- Suara 1.0. Muzik: trek baharu MusicGen lokal (piano elektrik hangat, pad berkaca, nadi lembut, tanpa dram),
  dicampur rendah di bawah suara (~15 dB bawah suara).
- SFX halus, set baharu: **whoosh-air** (angin lembut) setiap kali bubble mengecil/membesar, whoosh pendek bila kad masuk,
  **ping** jernih (bukan pop) untuk poin utama, **key-press/typing** untuk tick & papan flap, **riser-tail** (puncak
  tepat pada reveal) sebelum SESUAI dan EMAS, **sparkle** untuk jongkong, **chime** untuk DM, bass rendah halus pada "BELI!".

## Diukur
- `hyperframes check`: lulus; tinggal 2 amaran kecil yang dibiarkan (kontras label venn semasa babak sedang pudar
  keluar; huruf papan split-flap yang sedang berpusing).
- Snapshot setiap babak disemak (intro bersih, bubble, carta, venn, flap, gauge, jongkong, slip, funnel, jongkang-jongket, CTA).
- Kenyaringan: suara −16.2 LUFS, muzik −32.2 LUFS (16 dB di bawah suara).

## Paling lemah / boleh diperbaiki
- 0.85 s pertama ialah frame pegun (lihat di atas); boleh diganti dengan kad tajuk penuh skrin jika terasa.
- Peralihan bubble digunakan 6 kali; jika terasa berulang, sebahagian boleh ditukar kepada `wipe`/`push` biasa.
- Peranti baharu (bubble, split-flap, jongkang-jongket, slip koyak) masih dalam `tools/build.py` filem ini; perlu
  dipindah ke `kit.py` + galeri selepas pengguna meluluskan gayanya.
- Render final: 1080p60 `-q delivery --crf 12 --fps 60` (atau 4K60 jika diminta), selepas kelulusan.
