"""PG TUTORIAL: "Macam mana nak mula simpan emas" — voice intro, an 8-step text-animation tutorial
for the silent screen-recording part (link in bio → website → 4 steps → adult account → form →
app → login → buy GAP → pay FPX), voice outro. minimal-kinetic kit, "gold" theme.

Times are FILM times in assets/audio/voice.mp3 (43.46 s): voice 0–6.6 s, silence (tutorial) to
35.7 s, voice 35.8–42.1 s. The music bed has its own envelope baked in (louder in the tutorial).
Usage: python3 tools/build.py <project_dir>"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "templates", "minimal-kinetic"))
from kit import *  # noqa: E402,F401,F403

STARTS = [0, 4.40, 6.80, 10.40, 14.00, 17.60, 21.20, 24.80, 28.40, 32.00, 35.60, 39.20]
# topic = gold savings -> "gold" theme; bgm volume 1.0 because bgm.mp3 already sits at 0.14 under the voice
film = Film("PG TUTORIAL", STARTS, end=44.5, voice_dur=43.464, bgm_volume=1.0, theme="gold")
scene = film.scene
LINK = "pg2u.my/PG02634238"
# typing runs pre-mixed from click-soft (assets/sfx/type*.mp3) so the film keeps few audio clips
SFX_DUR.update({"type4": 0.65, "type6": 0.92, "type12": 1.25})


def txt(text, x, y, size=28, color=INK, font="s", extra=""):
    fam = "var(--fd)" if font == "d" else "var(--fs)"
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;font-family:{fam};font-weight:{700 if font == "d" else 800};'
            f'font-size:{size}px;line-height:1.15;text-transform:uppercase;letter-spacing:0.02em;color:{color};{extra}">{text}</div>')


def button(bid, text, x, y, w, h=76, size=32):
    return (f'<div id="{bid}" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-radius:{h // 2}px;background:{ACC};'
            f'{CENTER};font-family:var(--fs);font-weight:800;font-size:{size}px;text-transform:uppercase;letter-spacing:0.03em;color:{ON2}">{text}</div>')


# ---------------------------------------------------------------- S01 hook: many people ask (frame 0 = question)
scene("hook",
      html=line("s01-k", "Ramai yang tanya saya…", 170, 50, GREY, font="s", cls="sm") +
      chatstack("s01-c", 160, 280, [("A", "Macam mana nak mula simpan emas?"), ("S", "Nak start simpan emas, macam mana ya?"),
                                    ("N", "Cara nak mula simpan emas?")]) +
      words("s01-a", "Macam mana nak mula", 860, 70) +
      line("s01-b", "Simpan emas?", 950, 170, ACC),
      js="""
tl.fromTo("#s01-k", { scale: 0.94 }, { scale: 1, duration: 0.7, ease: "expo.out" }, 0);
tl.fromTo("#s01-c .cb:first-child", { scale: 0.94 }, { scale: 1, duration: 0.7, ease: "expo.out" }, 0);
tl.fromTo("#s01-c .cb:nth-child(n+2)", { opacity: 0, scale: 0.5, y: 40 }, { opacity: 1, scale: 1, y: 0, duration: 0.45, ease: "back.out(1.7)", stagger: 0.7 }, at(0.9));
H.words("#s01-a", 1.52);
H.punch("#s01-b", 3.38);
""", sfx=[("pop", 0.92, 0.14), ("pop", 1.62, 0.14), ("pop", 3.40, 0.35)])

# ---------------------------------------------------------------- S02 one simple way
scene("caranya", enter="zoom",
      html=line("s02-k", "Saya tunjuk", 290, 56, GREY, font="s", cls="sm") +
      line("s02-n", "1", 370, 380, ACC) +
      words("s02-a", "Cara *simple*", 790, 140),
      js="""
H.line("#s02-k", 4.50);
H.punch("#s02-n", 4.98);
H.words("#s02-a", 5.30, "rise");
""", sfx=[("pop", 5.00, 0.35), RISER(6.80, 0.12)])

# ---------------------------------------------------------------- S03 L1: tap the link in bio (phone mock)
prof = (f'<div class="p1" style="position:absolute;left:147px;top:90px;width:150px;height:150px;border-radius:50%;background:{CARD};'
        f'box-shadow:inset 0 0 0 5px {ACC};{CENTER}">{ic(ICON["goldcoin"], 110)}</div>'
        + txt("@aliaidrisss", 0, 262, 32, INK, extra="width:444px;text-align:center").replace('<div ', '<div class="p2" ', 1)
        + txt("Dealer Public Gold", 0, 304, 28, GREY, extra="width:444px;text-align:center").replace('<div ', '<div class="p2" ', 1)
        + "".join(f'<div class="p3" style="position:absolute;left:{72 + (k % 2) * 30}px;top:{360 + k * 30}px;width:{300 - (k % 2) * 60}px;'
                  f'height:14px;border-radius:7px;background:{TRACK}"></div>' for k in range(3))
        + f'<div id="s03-chip" style="position:absolute;left:32px;top:470px;width:380px;height:64px;border-radius:32px;background:{CARD};'
          f'box-shadow:inset 0 0 0 3px {ACC};display:flex;align-items:center;justify-content:center;gap:10px;font-family:var(--fs);'
          f'font-weight:800;font-size:28px;color:{ACC}">{ic(ICON["link"], 34)}{LINK}</div>'
        + "".join(f'<div class="p4" style="position:absolute;left:{18 + k * 140}px;top:570px;width:128px;height:170px;border-radius:18px;'
                  f'background:{TRACK}"></div>' for k in range(3))
        + tap("s03-t", 222, 502))
scene("link", enter="push",
      html=rail("s03-r", 140, 8, 1) +
      words("s03-a", "Tekan *link* di bio", 220, 92) +
      phone("s03-ph", 540, 360, 480, 800, prof),
      js="""
H.rail("#s03-r", 6.95);
H.words("#s03-a", 7.10);
H.card("#s03-ph", 7.30);
H.pop("#s03-ph .p1", 7.65, 0.45);
tl.fromTo("#s03-ph .p2, #s03-ph .p3, #s03-ph .p4", { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.4, ease: "expo.out", stagger: 0.06 }, at(7.85));
H.pop("#s03-chip", 8.40, 0.45);
H.tap("#s03-t", 9.10);
H.bump("#s03-chip", 9.15);
H.cam(7.3, { scale: 1.04 }, 3.2, "none");
""", sfx=[("whoosh-short", 7.10, 0.20), ("whoosh-short", 7.30, 0.16), ("pop", 8.42, 0.24), ("pop", 9.12, 0.36)])

# ---------------------------------------------------------------- S04 L2: website opens, 4 easy steps (flow)
scene("website", enter="rise",
      html=rail("s04-r", 140, 8, 2) +
      words("s04-a", "Buka *website*", 220, 96) +
      typer("s04-u", LINK, 330, 44, ACC) +
      line("s04-k", "4 langkah mudah", 410, 44, GREY, font="s", cls="sm") +
      flow("s04-f", [(270, 560, "idcard", "Daftar akaun"), (810, 690, "download", "Download app"),
                     (270, 860, "check", "Pengesahan"), (810, 1010, "up", "Pengaktifan")], size=150, curve=-0.22),
      js="""
H.rail("#s04-r", 10.55);
H.words("#s04-a", 10.60);
H.type("#s04-u", 10.90, 26);
H.line("#s04-k", 11.50);
H.flow("#s04-f", [11.55, 12.05, 12.55, 13.05]);
""", sfx=[("whoosh-short", 10.60, 0.20)] + [("type6", 10.92, 0.14)] + [("pop", 11.57, 0.26), ("pop", 12.07, 0.24), ("pop", 12.57, 0.24), ("pop", 13.07, 0.34)])


# ---------------------------------------------------------------- S05 L3: choose the adult account (choice cards + tap)
def acct(cid, x, title, sub, hot):
    badge = (f'<div class="bd" style="position:absolute;right:26px;top:26px">{ic(ICON["check"], 70)}</div>') if hot else ""
    return card(cid, x, 420, 410, 560,
                f'<div style="position:absolute;left:0;right:0;top:80px;display:flex;justify-content:center">{ic(ICON["idcard"], 190)}</div>'
                + txt(title, 0, 300, 58, ACC if hot else INK, "d", "width:410px;text-align:center;white-space:nowrap")
                + txt(sub, 0, 400, 32, GREY, extra="width:410px;text-align:center") + badge
                + (tap(cid + "-t", 205, 200, 110) if hot else ""))


scene("dewasa", enter="flip",
      html=rail("s05-r", 140, 8, 3) +
      words("s05-a", "Daftar akaun *dewasa*", 220, 88) +
      acct("s05-c1", 110, "Akaun dewasa", "18 tahun ke atas", True) +
      acct("s05-c2", 560, "Akaun junior", "Bawah 18 tahun", False) +
      words("s05-b", "Nama penuh _ikut IC_", 1050, 44, INK, font="s", cls="sm"),
      js="""
H.rail("#s05-r", 14.15);
H.words("#s05-a", 14.20);
H.slide("#s05-c1", 14.50, -160); H.slide("#s05-c2", 14.70, 160);
H.tap("#s05-c1-t", 15.40);
H.dim("#s05-c2", 16.10, 0.4);
H.pop("#s05-c1 .bd", 15.60, 0.45); H.bump("#s05-c1", 15.60);
H.words("#s05-b", 16.20); H.mark("#s05-b", 16.70);
""", sfx=[("whoosh-short", 14.20, 0.20), ("whoosh-short", 14.50, 0.16), ("pop", 15.42, 0.36), ("pop", 15.62, 0.24)])

# ---------------------------------------------------------------- S06 L4: fill in the registration form (typed fields)
FIELDS = [("Nama penuh (ikut IC)", "Nama anda"), ("Tarikh lahir", "DD-MM-YYYY"), ("E-mel", "anda@email.com"),
          ("No. telefon", "01X-XXX XXXX"), ("Kod pengenalan", "PG02634238")]
form = ""
for k, (lab, val) in enumerate(FIELDS):
    y = 140 + k * 100
    last = k == len(FIELDS) - 1
    form += (f'<div class="ff" style="position:absolute;left:28px;top:{y}px;width:388px">'
             + txt(lab, 0, 0, 28, GREY)
             + f'<div style="position:absolute;left:0;top:36px;width:388px;height:56px;border-radius:16px;background:{CARD};'
               f'box-shadow:inset 0 0 0 3px {ACC if last else TRACK};display:flex;align-items:center;padding:0 18px;font-family:var(--fs);'
               f'font-weight:800;font-size:28px;color:{ACC if last else INK}"><span id="s06-v{k}" data-text="{val}"></span></div></div>')
form += button("s06-btn", "Proceed", 28, 660, 388, 72) + tap("s06-t", 222, 696)
scene("borang", enter="blur",
      html=rail("s06-r", 140, 8, 4) +
      words("s06-a", "Isi *borang*", 220, 100) +
      phone("s06-ph", 540, 360, 480, 800, form, url="publicgold.com.my"),
      js="""
H.rail("#s06-r", 17.75);
H.words("#s06-a", 17.80);
H.rise("#s06-ph", 18.00, 0.6);
tl.fromTo("#s06-ph .ff", { opacity: 0, x: -40 }, { opacity: 1, x: 0, duration: 0.35, ease: "expo.out", stagger: 0.08 }, at(18.20));
H.type("#s06-v0", 18.40, 30); H.type("#s06-v1", 18.85, 30); H.type("#s06-v2", 19.30, 30); H.type("#s06-v3", 19.80, 30); H.type("#s06-v4", 20.25, 30);
H.pop("#s06-btn", 20.30, 0.4);
H.tap("#s06-t", 20.80);
""", sfx=[("whoosh-short", 17.80, 0.20), ("whoosh-short", 18.00, 0.14)] + [("type4", 18.42, 0.14)] + [("type4", 18.87, 0.14)] + [("type4", 19.32, 0.14)] + [("type4", 19.82, 0.14)] + [("type4", 20.27, 0.14)] + [("pop", 20.32, 0.22), ("pop", 20.82, 0.36)])

# ---------------------------------------------------------------- S07 L5: download the app (progress ring)
scene("app", enter="zoom",
      html=rail("s07-r", 140, 8, 5) +
      words("s07-a", "Download app *Public Gold*", 220, 76) +
      ring("s07-g", 540, 680, r=230, width=40, label="Muat turun") +
      pill("s07-p", "Siap dipasang", 980, dark=True, num="✓", size=42),
      js="""
H.rail("#s07-r", 21.35);
H.words("#s07-a", 21.40);
H.pop("#s07-g", 21.70, 0.5);
H.ring("#s07-g", 21.90, 100, 1.8);
H.bump("#s07-g", 23.75);
H.pop("#s07-p", 23.90, 0.45);
""", sfx=[("whoosh-short", 21.40, 0.20)] + TICKS(21.90, 1.8, 100, 10, 0.24) + [("pop", 23.92, 0.38)])

# ---------------------------------------------------------------- S08 L6: log in with the IC number (12 boxes)
login = (txt("Username", 60, 50, 34, INK) + cells("s08-u", 430, 108, 12, 54, 8) +
         txt("Password", 60, 250, 34, INK) + cells("s08-p", 430, 308, 12, 54, 8) +
         f'<div id="s08-n" style="position:absolute;left:0;right:0;top:470px;display:flex;justify-content:center;align-items:center;gap:18px;'
         f'font-family:var(--fs);font-weight:800;font-size:38px;text-transform:uppercase;color:{ACC}">12 digit · tanpa '
         f'<span style="position:relative;display:inline-flex;width:70px;height:60px;border-radius:14px;background:{SOFT};{CENTER};color:{INK}">-'
         f'<span id="s08-x" style="position:absolute;left:4px;right:4px;top:26px;height:8px;border-radius:4px;background:{HOT};transform:rotate(-30deg)"></span></span></div>'
         + button("s08-btn", "Login", 60, 580, 740, 80, 36) + tap("s08-t", 430, 620))
scene("login", enter="push",
      html=rail("s08-r", 140, 8, 6) +
      words("s08-a", "Login guna *No. IC*", 220, 92) +
      card("s08-card", 110, 400, 860, 700, login),
      js="""
H.rail("#s08-r", 24.95);
H.words("#s08-a", 25.00);
H.card("#s08-card", 25.30);
H.cells("#s08-u", 25.80, 1.0);
H.cells("#s08-p", 26.80, 1.0);
H.rise("#s08-n", 27.40, 0.5);
tl.fromTo("#s08-x", { scaleX: 0 }, { scaleX: 1, duration: 0.3, ease: "power4.out" }, at(27.70));
H.tap("#s08-t", 28.05);
""", sfx=[("whoosh-short", 25.00, 0.20), ("whoosh-short", 25.30, 0.14)] + [("type12", 25.82, 0.16)] + [("type12", 26.82, 0.16)] + [("pop", 27.72, 0.22),
          ("pop", 28.07, 0.36)])

# ---------------------------------------------------------------- S09 L7: buy gold GAP from RM100 (odometer + ingots)
scene("beli", enter="iris",
      html=rail("s09-r", 140, 8, 7) +
      words("s09-a", "Beli *GAP emas*", 220, 110) +
      line("s09-k", "Gold GAP · Au 999.9", 370, 44, GREY, font="s", cls="sm") +
      odometer("s09-o", "RM100", 440, size=240) +
      f'<div id="s09-g" style="position:absolute;left:410px;top:740px">{ic(ICON["goldstack"], 260)}</div>' +
      words("s09-b", "≈ 0.17 g *emas*", 1020, 64) +
      line("s09-n", "*Ikut harga semasa", 1110, 30, GREY, font="s", cls="sm"),
      js="""
H.rail("#s09-r", 28.55);
H.words("#s09-a", 28.60);
H.line("#s09-k", 28.75);
H.line("#s09-o", 28.90); H.roll("#s09-o", 28.90, 1.3);
tl.fromTo("#s09-g", { opacity: 0, y: -260 }, { opacity: 1, y: 0, duration: 0.7, ease: "bounce.out" }, at(29.90));
H.words("#s09-b", 30.25);
H.line("#s09-n", 30.45);
""", sfx=[("whoosh-short", 28.60, 0.20)] + ROLL_TICKS(28.90, 1.3, 3, 0.3) + [("pop", 30.22, 0.38)])

# ---------------------------------------------------------------- S10 L8: confirm & pay FPX (checklist + coin burst)
CHECKS = ["Isi pengakuan bayaran", "Pilih bank (FPX)", "Tekan bayar"]
rows = ""
for k, t in enumerate(CHECKS):
    rows += (f'<div id="s10-r{k}" style="position:absolute;left:50px;top:{50 + k * 130}px;display:flex;align-items:center;gap:26px">'
             f'<span style="position:relative;width:76px;height:76px;border-radius:20px;background:{TRACK}">'
             f'<span id="s10-c{k}" style="position:absolute;inset:0;{CENTER}">{ic(ICON["check"], 76)}</span></span>'
             f'<span style="font-family:var(--fs);font-weight:800;font-size:38px;text-transform:uppercase;color:{INK}">{t}</span></div>')
scene("bayar", enter="rise",
      html=rail("s10-rl", 140, 8, 8) +
      words("s10-a", "Sahkan &amp; *bayar*", 220, 100) +
      burst("s10-b", 540, 1060, n=16, radius=340, shape="coin", size=60) +
      card("s10-card", 140, 400, 800, 450, rows) +
      line("s10-s", "Siap!", 950, 200, ACC),
      js="""
H.rail("#s10-rl", 32.15);
H.words("#s10-a", 32.20);
H.card("#s10-card", 32.50);
H.slide("#s10-r0", 32.80); H.slide("#s10-r1", 33.20); H.slide("#s10-r2", 33.60);
H.pop("#s10-c0", 33.00, 0.4); H.pop("#s10-c1", 33.40, 0.4); H.pop("#s10-c2", 33.80, 0.4);
H.burst("#s10-b", 34.40); H.stamp("#s10-s", 34.40);
""", sfx=[("whoosh-short", 32.20, 0.20), ("whoosh-short", 32.50, 0.14), ("pop", 33.02, 0.24), ("pop", 33.42, 0.24), ("pop", 33.82, 0.24), RISER(34.40, 0.18), ("pop", 34.42, 0.42)])

# ---------------------------------------------------------------- S11 "Macam mana? Senang kan?" (recap orbit)
hub = '<span style="font-family:var(--fd);font-weight:700;font-size:56px;line-height:1;text-transform:uppercase;text-align:center">GAP<br>emas</span>'
scene("senang", enter="blur",
      html=words("s11-a", "Macam mana?", 200, 96) +
      orbit("s11-o", 540, 680, ["Daftar", "Download", "Login", "Beli GAP", "Bayar"], rx=340, ry=230, hub=hub, hub_size=230) +
      line("s11-b", "Senang kan?", 975, 150, ACC) +
      pill("s11-p", "Akaun emas GAP Public Gold", 1150, dark=True, size=34),
      js="""
H.words("#s11-a", 35.80);
H.orbit("#s11-o", 35.90, 0.12);
H.punch("#s11-b", 36.42);
H.pop("#s11-p", 37.40, 0.45);
""", sfx=[("pop", 36.44, 0.35)])

# ---------------------------------------------------------------- S12 CTA: "Apa tunggu lagi? Jom daftar sekarang. Bye!"
cta = (f'<div style="display:flex">{ic(ICON["goldstack"], 150)}</div>'
       f'<div style="font-family:var(--fd);font-weight:700;font-size:58px;line-height:1.1;color:{INK}">{LINK}</div>'
       f'<div style="font-family:var(--fs);font-weight:800;font-size:32px;letter-spacing:0.03em;text-transform:uppercase;color:{ACC};margin-top:6px">Link di bio</div>')
scene("cta", enter="iris",
      html=words("s12-a", "Apa tunggu lagi?", 220, 96) +
      line("s12-b", "Jom daftar", 350, 170, ACC) +
      line("s12-c", "sekarang!", 530, 120) +
      card("s12-card", 170, 720, 740, 340, cta, extra=CENTER) +
      line("s12-d", "Bye!", 1110, 80, GREY),
      js="""
H.words("#s12-a", 39.32);
H.punch("#s12-b", 40.56);
H.line("#s12-c", 40.88);
H.card("#s12-card", 41.00);
H.pop("#s12-d", 41.56, 0.45);
H.floaty("#s12-card", 41.8, 44.4, 8, 2.2);
""", sfx=[("pop", 40.58, 0.38), ("whoosh-short", 41.00, 0.10), ("pop", 41.58, 0.18)])

n_scenes, n_sfx = film.write(sys.argv[1])
print("scenes", n_scenes, "sfx", n_sfx)
