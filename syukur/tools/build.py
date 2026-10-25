"""SYUKUR — 16 scenes in the minimal-kinetic style (templates/minimal-kinetic).

Scene times are FILM times in the voice as first timed; FILLER_CUTS (the "eee/emm/okey"
sounds removed afterwards) are remapped onto the edited voice by the kit.
Usage: python3 tools/build.py <project_dir>"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "templates", "minimal-kinetic"))
from kit import *  # noqa: E402,F401,F403

STARTS = [0, 9.6, 20.75, 32.45, 39.5, 48.5, 58.0, 66.85, 74.0, 80.0, 88.05, 96.4, 104.55, 112.45, 118.05, 122.85]
# fillers (eee/emm/okey) + the phrase "kita kena syukur" at 1:16 that the user asked to drop
FILLER_CUTS = [(2.78, 3.30), (23.58, 24.12), (25.28, 26.06), (76.38, 76.98), (78.90, 79.98), (123.16, 123.82)]
film = Film("SYUKUR", STARTS, end=135.6, voice_dur=130.28, cuts=FILLER_CUTS, bgm_volume=0.14, no_cut_whoosh={"s06"})
scene = film.scene

# ---------------------------------------------------------------- S01 hook (frame 0 = the hook)
bars = (f'<div class="cap" style="left:60px;top:70px;font-size:34px">Kita ada</div>'
        f'<div class="bar" style="left:60px;top:120px;width:640px;background:#ECEBE8"></div>'
        f'<div id="s01-b1" class="bar" style="left:60px;top:120px;width:640px;background:{INK}"></div>'
        f'<div class="cap" style="left:60px;top:200px;font-size:34px;color:{RED}">Orang lain ada</div>'
        f'<div class="bar" style="left:60px;top:250px;width:640px;background:#ECEBE8"></div>'
        f'<div id="s01-b2" class="bar" style="left:60px;top:250px;width:640px;background:{RED}"></div>'
        f'<div id="s01-eye" style="position:absolute;right:56px;top:40px">{ic(ICON["eye"], 74, RED)}</div>')
scene("hook",
      html=pill("s01-p", "Kadang-kadang…", 300) +
      words("s01-a", "Tak pernah rasa", 400, 120) +
      line("s01-b", "Cukup?", 520, 230, RED) +
      words("s01-c", "Asyik pandang rezeki orang", 800, 46, INK, font="s", cls="sm") +
      card("s01-card", 160, 880, 760, 340, bars),
      js="""
tl.fromTo("#s01-b", { scale: 0.96 }, { scale: 1, duration: 0.8, ease: "expo.out" }, 0);
H.pop("#s01-p", 0.2, 0.45);
H.words("#s01-a", 3.3);
H.bump("#s01-b", 4.4);
H.words("#s01-c", 5.7);
H.card("#s01-card", 6.0);
H.growX("#s01-b1", 6.4, 0.28, 0.8);
H.growX("#s01-b2", 7.3, 0.96, 1.2);
H.pop("#s01-eye", 7.0, 0.45);
""", sfx=[("pop", 4.42, 0.35), ("whoosh-short", 5.95, 0.14), ("pop", 7.32, 0.28)])

# ---------------------------------------------------------------- S02 nampak
GRID = [("s02-g1", "house", "Rumah", 365, 800), ("s02-g2", "hearts", "Keluarga", 715, 800),
        ("s02-g3", "health", "Kesihatan", 365, 1110), ("s02-g4", "bowl", "Rezeki", 715, 1110)]
scene("nampak",
      html=words("s02-h1", "Kita tak nampak", 300, 120) +
      line("s02-h1b", "Apa yang kita ada", 430, 96, RED) +
      words("s02-h2", "Asyik tengok", 300, 120) +
      line("s02-h2b", "Milik orang", 430, 130, RED) +
      "".join(icard(i, n, x, y, 280, lab) for i, n, lab, x, y in GRID) +
      icard("s02-eye", "eye", 540, 930, 360, None, 0.6, dark=True),
      enter="zoom",
      js="""
H.words("#s02-h1", 9.85);
H.line("#s02-h1b", 11.1);
H.pop("#s02-g1", 12.1); H.pop("#s02-g2", 12.9); H.pop("#s02-g3", 14.1); H.pop("#s02-g4", 15.0);
H.out("#s02-h1", 17.45); H.out("#s02-h1b", 17.45);
H.dim("#s02-g1", 17.6); H.dim("#s02-g2", 17.6); H.dim("#s02-g3", 17.6); H.dim("#s02-g4", 17.6);
H.words("#s02-h2", 17.65, "rise");
H.punch("#s02-h2b", 20.25);
H.pop("#s02-eye", 18.3, 0.55);
""", sfx=[("pop", 12.12, 0.25), ("pop", 12.92, 0.22), ("pop", 14.12, 0.25), ("pop", 15.02, 0.22), ("whoosh-short", 17.62, 0.14), ("pop", 20.27, 0.35)])

# ---------------------------------------------------------------- S03 jangan bandingkan
vs_l = f'<div class="ic">{ic(ICON["house"], 130)}</div><span class="lab">Hidup kita</span>'
vs_r = f'<div class="ic" style="gap:10px">{ic(ICON["house"], 130)}{ic(ICON["car"], 110)}</div><span class="lab">Hidup orang</span>'
CENTER = "display:flex;flex-direction:column;align-items:center;justify-content:center"
scene("bandingkan",
      html=pill("s03-p", "Nasihat &amp; pesanan", 280, num="!") +
      words("s03-a", "Jangan", 380, 120) +
      line("s03-b", "Bandingkan", 500, 170, RED) +
      card("s03-c1", 110, 760, 380, 320, vs_l, extra=CENTER) +
      card("s03-c2", 590, 760, 380, 320, vs_r, extra=CENTER) +
      f'<div id="s03-vs" style="position:absolute;left:480px;top:860px;width:120px;height:120px;border-radius:50%;background:{INK};color:#fff;font-family:var(--fd);font-weight:700;font-size:54px;display:flex;align-items:center;justify-content:center">VS</div>' +
      f'<div id="s03-x" style="position:absolute;left:90px;top:900px;width:900px;height:40px;border-radius:20px;background:{RED}"></div>' +
      words("s03-sub", "Rezeki &amp; kehidupan orang lain", 1150, 44, GREY, font="s", cls="sm"),
      enter="rise",
      js="""
H.pop("#s03-p", 22.1, 0.45);
H.slide("#s03-c1", 24.3, -160); H.slide("#s03-c2", 24.9, 160);
H.pop("#s03-vs", 25.3, 0.4);
H.words("#s03-a", 26.2); H.punch("#s03-b", 26.45);
tl.fromTo("#s03-x", { scaleX: 0, rotation: -8 }, { scaleX: 1, rotation: -8, duration: 0.35, ease: "power4.out" }, at(26.7));
H.dim("#s03-c1", 26.9, 0.5); H.dim("#s03-c2", 26.9, 0.5);
H.words("#s03-sub", 29.9);
""", sfx=[("whoosh-short", 24.3, 0.14), ("pop", 26.47, 0.38)])

# ---------------------------------------------------------------- S04 bahagia bukan tunggu
ROWS = ["Rumah besar", "Kereta mewah", "Gaji tinggi", "Segalanya…"]
rows = ""
for i, lab in enumerate(ROWS):
    last = i == len(ROWS) - 1
    tick = '<svg viewBox="0 0 40 40" width="38" height="38"><path d="M8 21 L17 30 L33 10" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
    box = (f'<span style="width:58px;height:58px;border-radius:14px;background:{RED if last else INK};display:inline-flex;align-items:center;justify-content:center;color:#fff;font-family:var(--fd);font-size:40px">'
           + ("?" if last else tick) + "</span>")
    rows += (f'<div id="s04-r{i}" style="position:absolute;left:56px;top:{46 + i * 88}px;display:flex;align-items:center;gap:24px;font-family:var(--fs);font-weight:800;font-size:40px;text-transform:uppercase;color:{RED if last else INK}">{box}{lab}</div>')
rows += (f'<div class="bar" style="left:56px;top:420px;width:540px;background:#ECEBE8"></div>'
         f'<div id="s04-bar" class="bar" style="left:56px;top:420px;width:540px;background:{RED}"></div>'
         f'<div id="s04-pct" style="position:absolute;right:46px;top:404px;font-family:var(--fd);font-weight:700;font-size:58px;color:{RED}">0%</div>')
scene("tunggu",
      html=line("s04-a", "Bahagia", 260, 150) +
      line("s04-b", "Bukan", 400, 150, RED) +
      words("s04-c", "Tunggu segalanya ada", 570, 50, INK, font="s", cls="sm") +
      card("s04-card", 170, 680, 740, 500, rows) +
      pill("s04-belum", "Belum cukup?", 1205, dark=True, x=380, size=36),
      enter="zoom",
      js="""
H.line("#s04-a", 32.7);
H.punch("#s04-b", 34.8);
H.words("#s04-c", 35.4);
H.card("#s04-card", 35.7);
H.slide("#s04-r0", 36.4); H.slide("#s04-r1", 36.95); H.slide("#s04-r2", 37.5); H.slide("#s04-r3", 38.2);
H.growX("#s04-bar", 36.4, 0.99, 2.3);
H.count("#s04-pct", 36.4, 0, 99, 2.3, (v) => v + "%");
H.shake("#s04-r3", 38.7);
H.stamp("#s04-belum", 38.85);
""", sfx=[("pop", 34.82, 0.35)] + TICKS(36.4, 2.3, 99, 10) + [("pop", 38.87, 0.3)])

# ---------------------------------------------------------------- S05 amanah
scene("amanah",
      html=words("s05-a", "Jangan tunggu,", 270, 110) +
      line("s05-b", "Jalankan", 390, 110) +
      line("s05-c", "Amanah", 500, 200, RED) +
      icard("s05-i1", "mosque", 270, 880, 240) + pill("s05-p1", "Sebagai Muslim", 845, dark=True, num="1", x=430, size=42) +
      icard("s05-i2", "gift", 270, 1160, 240) + pill("s05-p2", "Sebagai manusia", 1125, dark=False, num="2", x=430, size=42),
      enter="rise",
      js="""
H.words("#s05-a", 39.75);
H.line("#s05-b", 42.2);
H.punch("#s05-c", 43.6);
H.pop("#s05-i1", 45.9); H.slide("#s05-p1", 46.2, 120);
H.pop("#s05-i2", 47.1); H.slide("#s05-p2", 47.45, 120);
""", sfx=[("pop", 43.62, 0.38), ("pop", 46.22, 0.25), ("pop", 47.47, 0.25)])

# ---------------------------------------------------------------- S06 firman
AYAH1 = "لَئِن شَكَرْتُمْ لَأَزِيدَنَّكُمْ"
AYAH2 = "وَلَئِن كَفَرْتُمْ إِنَّ عَذَابِي لَشَدِيدٌ"
phone = (f'<div id="s06-a1" class="ar" style="top:90px">{AYAH1}</div>'
         f'<div id="s06-a2" class="ar" style="top:270px">{AYAH2}</div>'
         f'<div style="position:absolute;left:70px;right:70px;bottom:56px;height:10px;border-radius:5px;background:#ECEBE8"></div>'
         f'<div id="s06-prog" style="position:absolute;left:70px;right:70px;bottom:56px;height:10px;border-radius:5px;background:{RED};transform-origin:0 50%"></div>')
scene("firman",
      html=pill("s06-p", "Firman Allah SWT", 270, dark=True) +
      words("s06-t", "Surah Ibrahim : *7*", 370, 110) +
      card("s06-phone", 120, 540, 840, 540, phone, extra=f"border:12px solid {INK}") +
      icard("s06-book", "book", 540, 1190, 160, None, 0.6),
      enter="zoom",
      css="@font-face{font-family:'Amiri';src:url('assets/fonts/amiri-arabic-700.woff2') format('woff2');font-weight:700}"
          ".ar{position:absolute;left:30px;right:30px;text-align:center;direction:rtl;font-family:'Amiri',serif;font-weight:700;font-size:76px;line-height:1.8;color:#141414}",
      js="""
H.pop("#s06-p", 48.7, 0.45);
H.pop("#s06-book", 48.9, 0.5);
H.words("#s06-t", 50.9);
H.card("#s06-phone", 51.4);
tl.fromTo("#s06-a1", { opacity: 0, clipPath: "inset(0% 0% 0% 100%)" }, { opacity: 1, clipPath: "inset(0% 0% 0% 0%)", duration: 2.2, ease: "power1.inOut" }, at(52.4));
tl.fromTo("#s06-a2", { opacity: 0, clipPath: "inset(0% 0% 0% 100%)" }, { opacity: 1, clipPath: "inset(0% 0% 0% 0%)", duration: 1.6, ease: "power1.inOut" }, at(55.0));
tl.fromTo("#s06-prog", { scaleX: 0 }, { scaleX: 1, duration: 5.2, ease: "none" }, at(52.4));
""", sfx=[RISER(52.4), ("pop", 48.72, 0.22)])


# ---------------------------------------------------------------- S07 maksud
def maksud_card(cid, icon, big, sub, dark):
    fg = "#FFFFFF" if dark else INK
    return (f'<div style="position:absolute;left:50px;top:80px">{ic(ICON[icon], 170, fg)}</div>'
            f'<div id="{cid}-big" style="position:absolute;left:262px;top:64px;font-family:var(--fd);font-weight:700;font-size:96px;line-height:1.1;text-transform:uppercase;color:{fg}">{big}</div>'
            f'<div id="{cid}-sub" style="position:absolute;left:264px;top:200px;font-family:var(--fs);font-weight:800;font-size:40px;text-transform:uppercase;letter-spacing:0.02em;color:{RED}">{sub}</div>')


scene("maksud",
      html=pill("s07-p", "Maksudnya", 250, dark=False, num="?") +
      card("s07-c1", 110, 370, 860, 330, maksud_card("s07-c1", "up", "Bersyukur", "Allah tambah nikmat", False)) +
      card("s07-c2", 110, 760, 860, 330, maksud_card("s07-c2", "down", "Kufur", "Azab-Nya amat pedih", True), dark=True),
      enter="rise",
      js="""
H.pop("#s07-p", 58.05, 0.4);
H.card("#s07-c1", 58.1); H.line("#s07-c1-big", 58.4);
H.line("#s07-c1-sub", 60.4);
H.card("#s07-c2", 61.6); H.line("#s07-c2-big", 61.9);
H.line("#s07-c2-sub", 64.2);
H.shake("#s07-c2", 65.2);
""", sfx=[("whoosh-short", 58.12, 0.14), ("pop", 60.42, 0.3), ("whoosh-short", 61.62, 0.14), ("pop", 64.22, 0.3)])

# ---------------------------------------------------------------- S08 umat
scene("umat",
      html=words("s08-a", "Allah dah beritahu", 290, 104) +
      line("s08-b", "Kita semua", 410, 170, RED) +
      icard("s08-globe", "globe", 540, 790, 330, None, 0.66) +
      f'<div class="row" style="top:1020px"><span id="s08-p1" class="pill dark" style="font-size:42px;margin-right:18px">Umat manusia</span>'
      f'<span id="s08-p2" class="pill" style="font-size:42px"><i class="num">✓</i>Umat Islam</span></div>',
      enter="zoom",
      js="""
H.words("#s08-a", 67.0);
H.pop("#s08-globe", 67.6, 0.6);
H.spin("#s08-globe svg", 67.6, 74.4, 40);
H.punch("#s08-b", 71.0);
H.pop("#s08-p1", 72.4, 0.45); H.pop("#s08-p2", 72.85, 0.45);
""", sfx=[("pop", 71.02, 0.35), ("pop", 72.42, 0.22), ("pop", 72.87, 0.22)])

# ---------------------------------------------------------------- S09 syukur saja (tilted grid of blessings)
TILES = ["house", "hearts", "bowl", "gift", "health", "coins", "book", "car", "mosque", "globe",
         "house", "gift", "health", "bowl", "hearts", "coins", "mosque", "book", "gift", "car"]
tiles = "".join(f'<div class="tile">{ic(ICON[n], 92, RED if k % 5 == 2 else INK)}</div>' for k, n in enumerate(TILES))
scene("syukursaja",
      html=f'<div style="position:absolute;left:-180px;top:520px;width:1440px;height:1100px;transform:perspective(1400px) rotateX(52deg) rotateZ(-24deg)" data-layout-ignore>'
           f'<div id="s09-grid" class="grid">{tiles}</div></div>' +
      line("s09-k", "Apa yang Allah bagi…", 280, 50, GREY, font="s", cls="sm") +
      card("s09-card", 230, 560, 620, 420,
           f'<div id="s09-big" style="font-family:var(--fd);font-weight:700;font-size:200px;line-height:1;color:{INK}">SYUKUR</div>'
           f'<div id="s09-saja" style="font-family:var(--fd);font-weight:700;font-size:110px;line-height:1;color:{RED}">SAJA.</div>',
           extra=CENTER),
      enter="blur",
      css=".grid{display:grid;grid-template-columns:repeat(5,200px);gap:44px;padding:40px}"
          ".tile{width:200px;height:200px;border-radius:36px;background:#fff;display:flex;align-items:center;justify-content:center;box-shadow:0 18px 40px rgba(0,0,0,0.10)}",
      js="""
tl.fromTo("#s09-grid .tile", { opacity: 0, scale: 0.6 }, { opacity: 1, scale: 1, duration: 0.4, ease: "back.out(1.6)", stagger: 0.05 }, at(74.1));
tl.fromTo("#s09-grid", { y: 0 }, { y: -260, duration: 6.6, ease: "none" }, at(74.0));
H.line("#s09-k", 74.0);
H.card("#s09-card", 76.5); H.punch("#s09-big", 76.75); H.pop("#s09-saja", 77.55, 0.4);
""", sfx=[RISER(76.75), ("pop", 77.57, 0.3)])

# ---------------------------------------------------------------- S10 tambah (bar chart + counter)
chart = "".join(f'<div id="s10-c{k}" style="position:absolute;left:{60 + k * 115}px;bottom:70px;width:84px;height:{h}px;border-radius:18px;background:{RED if k == 3 else INK};transform-origin:50% 100%"></div>'
                for k, h in enumerate((110, 170, 240, 330)))
chart += (f'<div style="position:absolute;left:50px;right:50px;bottom:62px;height:6px;border-radius:3px;background:#E2E0DC"></div>'
          f'<div id="s10-n" style="position:absolute;right:56px;top:46px;font-family:var(--fd);font-weight:700;font-size:120px;line-height:1;color:{RED}">+0</div>'
          f'<div class="cap" style="right:60px;top:180px;font-size:32px">Nikmat</div>')
scene("tambah",
      html=line("s10-k", "Bila kita syukur…", 270, 50, GREY, font="s", cls="sm") +
      words("s10-a", "Allah *bagi lagi*", 350, 130) +
      card("s10-chart", 160, 560, 760, 520, chart) +
      words("s10-sub", "Walaupun bukan apa yang kita nak", 1140, 40, GREY, font="s", cls="sm"),
      enter="rise",
      js="""
H.line("#s10-k", 80.15);
H.card("#s10-chart", 80.9);
H.growY("#s10-c0", 81.4); H.words("#s10-a", 82.2, "rise");
H.growY("#s10-c1", 82.6); H.growY("#s10-c2", 83.45); H.growY("#s10-c3", 84.6);
H.count("#s10-n", 82.6, 0, 1, 0.2, (v) => "+" + v); H.count("#s10-n", 83.45, 1, 2, 0.2, (v) => "+" + v); H.count("#s10-n", 84.6, 2, 3, 0.2, (v) => "+" + v);
H.bump("#s10-n", 84.75);
H.words("#s10-sub", 85.8);
""", sfx=[("whoosh-short", 80.92, 0.14)] + [("click-soft", 82.62, 0.3), ("click-soft", 83.47, 0.3), ("click-soft", 84.62, 0.3)] + [("pop", 84.67, 0.35)])

# ---------------------------------------------------------------- S11 kufur
scene("kufur",
      html=icard("s11-warn", "warn", 540, 400, 240, None, 0.62) +
      words("s11-a", "Kalau *kufur…*", 580, 140) +
      words("s11-k", "Ketahuilah, azab Allah", 770, 50, INK, font="s", cls="sm") +
      line("s11-big", "Sangat pedih", 850, 170, RED) +
      pill("s11-p", "Kita kena tahu", 1090, dark=True, size=42),
      enter="zoom",
      js="""
H.pop("#s11-warn", 88.4, 0.5);
H.words("#s11-a", 88.75, "rise");
H.words("#s11-k", 90.9);
H.punch("#s11-big", 92.45); H.shake("#s11-big", 92.9);
H.pop("#s11-p", 93.6, 0.45);
""", sfx=[("pop", 88.77, 0.3), ("pop", 92.47, 0.4)])


# ---------------------------------------------------------------- S12 balasan
def row_card(cid, icon, num, top, bottom, y):
    return card(cid, 110, y, 860, 290,
                f'<div style="position:absolute;left:40px;top:45px" id="{cid}-ic">{ic(ICON[icon], 200)}</div>'
                f'<div style="position:absolute;left:280px;top:56px"><span class="pill dark" style="font-size:36px;padding:8px 22px"><i class="num">{num}</i>Balasan</span></div>'
                f'<div id="{cid}-t" style="position:absolute;left:280px;top:136px;font-family:var(--fd);font-weight:700;font-size:70px;line-height:1;white-space:nowrap;text-transform:uppercase;color:{INK}">{top} <span style="color:{RED}">{bottom}</span></div>')


scene("balasan",
      html=line("s12-k", "Balasan kufur", 280, 120) +
      row_card("s12-r1", "scale", "1", "Dosa di", "akhirat", 470) +
      row_card("s12-r2", "weight", "2", "Diuji", "di dunia", 820),
      enter="rise",
      js="""
H.line("#s12-k", 96.5);
H.card("#s12-r1", 96.9); H.line("#s12-r1-t", 98.6);
H.card("#s12-r2", 99.3); H.line("#s12-r2-t", 101.75);
tl.fromTo("#s12-r2-ic", { y: -260, opacity: 0 }, { y: 0, opacity: 1, duration: 0.7, ease: "bounce.out" }, at(101.75));
""", sfx=[("whoosh-short", 96.92, 0.14), ("pop", 98.62, 0.3), ("whoosh-short", 99.32, 0.14), ("pop", 101.77, 0.3)])

# ---------------------------------------------------------------- S13 syukurlah
scene("syukurlah",
      html=icard("s13-check", "check", 540, 390, 230, None, 0.7) +
      line("s13-a", "Syukurlah", 560, 170) +
      line("s13-b", "Apa yang kita ada", 760, 90, RED) +
      line("s13-k", "Apa yang kita nak…", 280, 50, GREY, font="s", cls="sm") +
      icard("s13-hg", "hourglass", 540, 520, 260, None, 0.62) +
      line("s13-c", "Tak semestinya", 760, 120) +
      line("s13-d", "Dapat terus", 890, 150, RED),
      enter="zoom",
      js="""
H.pop("#s13-check", 104.8, 0.5);
H.punch("#s13-a", 105.05);
H.line("#s13-b", 106.1);
H.out("#s13-check", 107.7); H.out("#s13-a", 107.7); H.out("#s13-b", 107.7);
H.line("#s13-k", 107.95);
H.pop("#s13-hg", 108.5, 0.5);
H.line("#s13-c", 110.3);
tl.to("#s13-hg svg", { rotation: 180, duration: 0.6, ease: "power2.inOut" }, at(111.4));
H.punch("#s13-d", 111.95);
""", sfx=[("pop", 105.07, 0.35), ("pop", 111.97, 0.35)])

# ---------------------------------------------------------------- S14 masa (vertical timeline)
NODES = [("s14-n1", "hourglass", "Masa hadapan", False), ("s14-n2", "calendar", "Akan datang", False), ("s14-n3", "door", "Dalam syurga", True)]
tline = f'<div id="s14-line" style="position:absolute;left:128px;top:90px;width:10px;height:520px;border-radius:5px;background:{INK};transform-origin:50% 0"></div>'
for k, (nid, icon, lab, hot) in enumerate(NODES):
    tline += (f'<div id="{nid}" style="position:absolute;left:58px;top:{60 + k * 230}px;display:flex;align-items:center;gap:34px">'
              f'<div style="width:150px;height:150px;border-radius:50%;background:{RED if hot else "#F3F2EF"};display:flex;align-items:center;justify-content:center">{ic(ICON[icon], 96, "#FFFFFF" if hot else INK)}</div>'
              f'<div style="font-family:var(--fd);font-weight:700;font-size:{82 if hot else 70}px;white-space:nowrap;text-transform:uppercase;color:{RED if hot else INK}">{lab}</div></div>')
scene("masa",
      html=line("s14-k", "Mungkin Allah beri…", 270, 54, GREY, font="s", cls="sm") +
      card("s14-card", 140, 380, 800, 760, tline),
      enter="rise",
      js="""
H.line("#s14-k", 112.7);
H.card("#s14-card", 113.0);
H.growY("#s14-line", 113.8, 3.0);
H.slide("#s14-n1", 114.4, 100); H.slide("#s14-n2", 115.6, 100); H.slide("#s14-n3", 116.75, 100);
H.bump("#s14-n3", 117.3);
""", sfx=[("pop", 114.42, 0.22), ("pop", 115.62, 0.22), ("pop", 116.77, 0.3)])

# ---------------------------------------------------------------- S15 hanya Allah tahu
scene("tahu",
      html=icard("s15-moon", "moon", 540, 380, 220, None, 0.66) +
      line("s15-a", "Hanya", 560, 120) +
      line("s15-b", "Allah", 680, 230, RED) +
      line("s15-c", "Yang tahu", 920, 120) +
      words("s15-d", "Apa yang kita perlukan", 1070, 48, GREY, font="s", cls="sm"),
      enter="blur",
      js="""
H.pop("#s15-moon", 118.3, 0.5);
H.line("#s15-a", 118.25);
H.punch("#s15-b", 118.8);
H.line("#s15-c", 119.9);
H.words("#s15-d", 120.4);
H.floaty("#s15-moon", 118.9, 123.2, 8, 2.2);
""", sfx=[("pop", 118.82, 0.35)])

# ---------------------------------------------------------------- S16 penutup (end card)
scene("penutup",
      html=icard("s16-logo", "moon", 540, 400, 240, None, 0.66) +
      line("s16-k", "Semoga perkongsian ini", 580, 46, GREY, font="s", cls="sm") +
      words("s16-a", "Memberi *manfaat*", 650, 110) +
      line("s16-k2", "&amp; menambah rasa", 800, 46, GREY, font="s", cls="sm") +
      line("s16-big", "Syukur", 860, 250, RED) +
      pill("s16-p", "InsyaAllah", 1110, dark=True, size=44),
      enter="zoom",
      js="""
H.pop("#s16-logo", 123.3, 0.55);
H.line("#s16-k", 124.2);
H.words("#s16-a", 127.3, "rise");
H.line("#s16-k2", 129.7);
H.punch("#s16-big", 131.05);
H.pop("#s16-p", 133.4, 0.45);
""", sfx=[("pop", 127.32, 0.25), RISER(131.05), ("pop", 131.07, 0.4)])


n_scenes, n_sfx = film.write(sys.argv[1])
print("scenes", n_scenes, "sfx", n_sfx)
