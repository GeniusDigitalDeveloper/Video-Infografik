"""Jana hf/data.js dari notepad ustaz.

- Teks Arab diambil TEPAT dari notepad (tiada taip semula).
- Setiap potongan terjemahan dan nota tafsir disemak wujud dalam terjemahan notepad.
- Masa = masa dalam fail sumber (O = video asal, R = rakaman semula 124 & 128-132);
  hf/index.html tukar ke garis masa audio akhir guna PIECES (pieces.json).
"""
import json, re, pathlib

HERE = pathlib.Path(__file__).parent
lines = [l.strip() for l in (HERE / "teks-ali-imran-122-132.txt").read_text(encoding="utf-8").splitlines() if l.strip()]
ARABIC = {122 + i: lines[2 * i] for i in range(11)}
TRANS = {122 + i: lines[2 * i + 1] for i in range(11)}
BR = re.compile(r"\(([^)]*)\)")

def plain(s):
    s = BR.sub("", s)
    return re.sub(r"\s+", " ", s).strip()

# [ayat, mula, tamat, [(teks terjemahan, masa)], [nota tafsir], [info...]]
# info: dict(type, t0, t1, ...)  — teks infografik hanya kata kunci dari terjemahan
A = [
  (122, 1.30, 18.95,
   [("Ketika dua puak dari kamu terasa lemah semangat kerana takut,", 1.3),
    ("padahal Allah Penolong dan Pelindung mereka;", 10.0),
    ("dan kepada Allah sahajalah hendaknya orang-orang yang beriman itu bertawakal.", 13.75)],
   ["pada hari peperangan Uhud itu", "untuk meneruskan perjuangan", "jika sudah demikian"],
   [dict(type="tafsir", t0=1.8, t1=9.7),
    dict(type="flow", t0=10.0, t1=18.6, nodes=[
        dict(icon="users", text="DUA PUAK LEMAH SEMANGAT", t=10.1),
        dict(icon="shield", text="ALLAH PENOLONG & PELINDUNG", t=11.1),
        dict(icon="heart", text="BERTAWAKAL", t=15.3, hi=True)])]),
  (123, 19.20, 34.0,
   [("Dan sesungguhnya Allah telah menolong kamu mencapai kemenangan dalam peperangan Badar,", 19.2),
    ("sedang kamu berkeadaan lemah.", 24.15),
    ("Oleh itu bertaqwalah kamu kepada Allah, supaya kamu bersyukur.", 28.0)],
   ["kerana kamu sedikit bilangannya dan kekurangan alat perang", "akan kemenangan itu"],
   [dict(type="flow", t0=19.6, t1=24.0, tag="BADAR", nodes=[
        dict(icon="star", text="ALLAH MENOLONG", t=20.3, hi=True),
        dict(icon="trophy", text="KEMENANGAN", t=22.7)]),
    dict(type="tafsir", t0=24.2, t1=27.8),
    dict(type="flow", t0=28.0, t1=33.7, nodes=[
        dict(icon="shield", text="TAQWA", t=28.1),
        dict(icon="heart", text="SYUKUR", t=31.6, hi=True)])]),
  (124, 1.45, 26.25,  # مُنزَلِينَ disambung dari rakaman lama (lihat build_audio.py)
   [("Ketika engkau berkata kepada orang-orang yang beriman:", 1.5),
    ("\u201cTidakkah cukup bagi kamu, bahawa Allah membantu kamu dengan tiga ribu", 4.8),
    ("tentera dari malaikat yang diturunkan?\u201d", 14.4)],
   ["Ingatlah wahai Muhammad", "untuk menguatkan semangat mereka"],
   [dict(type="tafsir", t0=2.0, t1=10.2),
    dict(type="counter", t0=10.4, t1=None, frm=0, to=3000, c0=10.9, c1=14.3, label="TENTERA MALAIKAT DITURUNKAN")], "R"),
  (125, 59.25, 83.6,
   [("Bahkan, jika kamu bersabar dan bertaqwa,", 59.3),
    ("dan mereka datang menyerang kamu dengan serta-merta,", 65.4),
    ("nescaya Allah membantu kamu dengan lima ribu malaikat yang bertanda masing-masing.", 69.8)],
   ["mencukupi. Dalam pada itu", "musuh"],
   [dict(type="tafsir", t0=59.6, t1=61.9),
    dict(type="flow", t0=62.1, t1=73.8, nodes=[
        dict(icon="heart", text="SABAR", t=62.4),
        dict(icon="shield", text="TAQWA", t=64.0),
        dict(icon="bolt", text="MUSUH MENYERANG SERTA-MERTA", t=65.4)]),
    dict(type="counter", t0=73.9, t1=83.4, frm=3000, to=5000, c0=74.0, c1=76.8, label="MALAIKAT YANG BERTANDA")]),
  (126, 83.80, 105.0,
   [("Dan Allah tidak menjadikan bantuan tentera malaikat itu melainkan kerana memberi khabar gembira kepada kamu,", 84.0),
    ("dan supaya kamu tenteram dengan bantuan itu.", 90.1),
    ("Dan pertolongan yang membawa kemenangan itu hanya dari Allah Yang Maha kuasa, lagi Maha Bijaksana.", 95.5)],
   ["ingatlah bahawa"],
   [dict(type="flow", t0=84.6, t1=95.2, nodes=[
        dict(icon="sun", text="KHABAR GEMBIRA", t=88.2),
        dict(icon="heart", text="HATI TENTERAM", t=90.2)]),
    dict(type="statement", t0=95.4, t1=104.8, big="KEMENANGAN HANYA DARI ALLAH", sub="MAHA KUASA · MAHA BIJAKSANA", tsub=101.6, tafsir=True)]),
  (127, 106.65, 121.9,
   [("Kerana Allah hendak membinasakan satu golongan dari orang-orang kafir", 106.8),
    ("atau menghina mereka,", 114.5),
    ("supaya mereka kembali dengan hampa kecewa.", 116.6)],
   ["Kemenangan Badar itu", "dengan kekalahan"],
   [dict(type="tafsir", t0=107.0, t1=110.3),
    dict(type="branch", t0=110.5, t1=121.7, top=dict(icon="users", text="ORANG KAFIR", t=110.6),
         left=dict(icon="x", text="DIBINASAKAN", t=111.2), right=dict(icon="down", text="DIHINA", t=114.9),
         result=dict(icon="back", text="KEMBALI HAMPA", t=116.7))]),
  (128, 67.85, 84.65,
   [("Engkau tidak berhak sedikitpun dalam urusan itu,", 67.9),
    ("sama ada Dia menerima taubat mereka ataupun Ia menyeksa mereka;", 70.9),
    ("kerana sesungguhnya mereka itu orang-orang yang zalim.", 80.2)],
   ["wahai Muhammad", "orang-orang yang ingkar", "kerana urusan mereka tertentu bagi Allah"],
   [dict(type="tafsir", t0=68.1, t1=72.5),
    dict(type="branch", t0=73.0, t1=84.5, top=dict(icon="sun", text="URUSAN MILIK ALLAH", t=73.0),
         left=dict(icon="check", text="TAUBAT DITERIMA", t=73.4), right=dict(icon="x", text="DISEKSA", t=75.5))], "R"),
  (129, 85.25, 107.8,
   [("Dan bagi Allah jualah segala yang ada di langit dan yang ada di bumi.", 85.3),
    ("Ia mengampunkan sesiapa yang dikehendakiNya, dan dia menyeksa sesiapa yang dikehendakiNya.", 92.5),
    ("Dan Allah Maha Pengampun, lagi Maha Mengasihani.", 102.7)],
   ["ingatlah"],
   [dict(type="flow", t0=85.6, t1=92.3, nodes=[
        dict(icon="star", text="LANGIT", t=87.9),
        dict(icon="globe", text="BUMI", t=90.6),
        dict(icon="sun", text="MILIK ALLAH", t=91.3, hi=True)]),
    dict(type="branch", t0=92.5, t1=102.5, top=dict(icon="sun", text="KEHENDAK ALLAH", t=92.5),
         left=dict(icon="heart", text="DIAMPUNKAN", t=93.0), right=dict(icon="x", text="DISEKSA", t=96.4)),
    dict(type="statement", t0=102.7, t1=107.6, big="MAHA PENGAMPUN", sub="MAHA MENGASIHANI", tsub=105.3)], "R"),
  (130, 109.15, 128.3,
   [("Wahai orang-orang yang beriman!", 109.2),
    ("Janganlah kamu makan atau mengambil riba dengan berlipat-lipat ganda,", 114.4),
    ("dan hendaklah kamu bertaqwa kepada Allah supaya kamu berjaya.", 122.15)],
   [],
   [dict(type="riba", t0=114.6, t1=121.9, tx=116.0),
    dict(type="flow", t0=122.2, t1=128.2, nodes=[
        dict(icon="shield", text="TAQWA", t=122.3),
        dict(icon="trophy", text="BERJAYA", t=125.9, hi=True)])], "R"),
  (131, 129.65, 137.7,
   [("Dan peliharalah diri kamu dari api neraka, yang disediakan bagi orang-orang kafir.", 129.7)],
   [],
   [dict(type="shield", t0=129.9, t1=137.6, tshield=131.1)], "R"),
  (132, 142.2, 152.95,  # bacaan kedua sahaja
   [("Dan taatlah kamu kepada Allah dan RasulNya, supaya kamu diberi rahmat.", 142.25)],
   [],
   [dict(type="flow", t0=142.4, t1=152.8, nodes=[
        dict(icon="check", text="TAAT ALLAH", t=143.4),
        dict(icon="check", text="TAAT RASUL", t=144.6),
        dict(icon="sun", text="RAHMAT", t=148.5, hi=True)])], "R"),
]

out = []
for row in A:
    n, t0, t1, tr, notes, infos = row[:6]
    src = row[6] if len(row) > 6 else "O"
    full_plain = plain(TRANS[n]).lower()
    full_raw = TRANS[n]
    for text, _ in tr:
        core = re.sub(r"[“”\"!?:;,.]", "", text).lower()
        words = core.split()
        # setiap perkataan mesti wujud dalam terjemahan notepad (tanpa kurungan)
        missing = [w for w in words if w not in re.sub(r"[\"!?:;,.()]", " ", full_raw.lower()).split()]
        assert not missing, (n, text, missing)
    for note in notes:
        assert note in full_raw, (n, note)
    out.append(dict(n=n, src=src, t0=t0, t1=t1, ar=ARABIC[n], tr=[dict(text=a, t=b) for a, b in tr], notes=notes, infos=infos))

(HERE.parent / "hf" / "data.js").write_text(
    "// Dijana oleh data/build_data.py — jangan sunting tangan\nwindow.PIECES = " + json.dumps(json.loads((HERE / "pieces.json").read_text())["pieces"]) + ";\nwindow.AYAT = " + json.dumps(out, ensure_ascii=False, indent=1) + ";\n",
    encoding="utf-8")
print("ok", len(out))
