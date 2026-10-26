"""PG TUTORIAL: "Macam mana nak mula simpan emas" — voice intro, the real screen-recorded tutorial
(cropped to the phone screen, assets/video/tutorial.mp4, 8 time-fitted steps) in a phone frame on the left
with a step-by-step text explanation on the right, voice outro. minimal-kinetic kit, "gold-light" theme.

Times are FILM times in assets/audio/voice.mp3 (47.47 s): voice 0–6.6 s, tutorial (no voice) 6.8–39.6 s,
voice 39.8–46.1 s. The music bed has its own envelope baked in (louder, brighter track in the tutorial).
Usage: python3 tools/build.py <project_dir>"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "templates", "minimal-kinetic"))
from kit import *  # noqa: E402,F401,F403

STARTS = [0, 4.40, 6.80, 10.00, 13.20, 16.20, 20.80, 23.40, 27.00, 33.00, 39.60, 43.20]
# topic = gold savings, user asked for a bright look -> "gold-light"; bgm volume 1.0 because bgm.mp3 is pre-mixed
film = Film("PG TUTORIAL", STARTS, end=48.5, voice_dur=47.472, bgm_volume=1.0, theme="gold-light")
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

# ---------------------------------------------------------------- tutorial (no voice): real recording + explanation
# The recording plays in ONE fixed frame across scenes s03–s10 (index overlay), so those scenes draw the
# same phone frame at the same place and only cross-fade ("blur" entrance).
VX, VY, VW, VH = 118, 348, 390, 846          # video box in stage coordinates (index adds the 100 px stage shift)
FRAME = (f'<div style="position:absolute;left:{VX - 18}px;top:{VY - 18}px;width:{VW + 36}px;height:{VH + 36}px;border-radius:62px;'
         f'background:{CARD};box-shadow:var(--shadow)"><div style="position:absolute;left:18px;top:18px;width:{VW}px;height:{VH}px;'
         f'border-radius:44px;background:{INK}"></div></div>')
film.overlay(f'      <video id="tut" class="clip" src="assets/video/tutorial.mp4" data-start="6.8" data-duration="32.8" data-track-index="20" '
             f'muted playsinline style="position:absolute;left:{VX}px;top:{VY + 100}px;width:{VW}px;height:{VH}px;object-fit:cover;'
             f'border-radius:44px;z-index:40"></video>\n',
             'M.fromTo("#tut", { opacity: 0 }, { opacity: 1, duration: 0.35, ease: "power2.out" }, 6.8);\n'
             'M.to("#tut", { opacity: 0, duration: 0.3, ease: "power2.in" }, 39.3);')
CX = 560  # right column x


def bullets(sid, items, y0=520, w=430, size=32):
    """Right-column explanation lines with an accent dot; returns html, js, the y below the list."""
    html, js, y = "", "", y0
    for k, (text, t) in enumerate(items):
        html += (f'<div id="{sid}-b{k}" style="position:absolute;left:{CX}px;top:{y}px;width:{w}px;display:flex;gap:16px;align-items:flex-start">'
                 f'<span style="flex:none;width:18px;height:18px;border-radius:50%;background:{ACC};margin-top:13px"></span>'
                 f'<span style="font-family:var(--fs);font-weight:800;font-size:{size}px;line-height:1.3;color:{INK}">{text}</span></div>')
        js += f'H.slide("#{sid}-b{k}", {t}, 80);\n'
        lines = max(1, -(-len(text.replace("&amp;", "&")) // 18))
        y += lines * int(size * 1.3) + 26
    return html, js, y


def tstep(sid, k, title, items, t0, extra="", extra_js="", sfx=(), css=""):
    bl, bjs, y_end = bullets(sid, items)
    num = (f'<div id="{sid}-n" class="acc" style="position:absolute;left:{CX}px;top:330px;font-family:var(--fd);font-weight:700;'
           f'font-size:150px;line-height:1;color:{ACC}">{k:02d}</div>')
    scene(f"langkah{k}", enter="blur", css=css,
          html=rail(f"{sid}-r", 140, 8, k) + words(f"{sid}-a", title, 205, 80) + FRAME + num + bl + extra.replace("__Y__", str(y_end + 10)),
          js=f'H.rail("#{sid}-r", {t0 + 0.15});\nH.words("#{sid}-a", {t0 + 0.2});\nH.rise("#{sid}-n", {t0 + 0.3}, 0.5);\n' + bjs + extra_js,
          sfx=[("whoosh-short", round(t0 + 0.2, 2), 0.2)] + [("pop", round(t + 0.02, 2), 0.15) for _, t in items] + list(sfx))
    return y_end


def chip(cid, html, y, h=72):
    return (f'<div id="{cid}" style="position:absolute;left:{CX}px;top:{y}px;width:430px;height:{h}px;border-radius:{h // 2}px;background:{CARD};'
            f'box-shadow:inset 0 0 0 3px {ACC},0 10px 26px rgba(0,0,0,0.08);display:flex;align-items:center;justify-content:center;gap:10px;'
            f'font-family:var(--fs);font-weight:800;font-size:28px;color:{ACC}">{html}</div>')


# L1 link in bio (src 7.6–10.6)
tstep("s03", 1, "Tekan *link* di bio",
      [("Buka profil TikTok @aliaidrisss", 7.1), ("Tekan link di bio", 7.9), ("Pilih “Open” untuk buka website", 8.6)], 6.8,
      extra=chip("s03-c", f'{ic(ICON["link"], 34)}{LINK}', "__Y__"),
      extra_js='H.pop("#s03-c", 8.0, 0.45); H.bump("#s03-c", 9.2);\n', sfx=[("pop", 8.02, 0.3)])

# L2 website + 4 easy steps (src 12.8–15.0)
steps4 = "".join(pill(f"s04-p{k}", t, 0, dark=(k == 0), num=str(k + 1), x=CX, size=36).replace("top:0px", f"top:{820 + k * 82}px")
                 for k, t in enumerate(["Daftar akaun", "Download app", "Pengesahan", "Pengaktifan"]))
tstep("s04", 2, "Buka *website*", [("Laman dealer Public Gold dibuka", 10.5), ("Ikut 4 langkah mudah:", 11.7)], 10.0,
      extra=steps4, extra_js="".join(f'H.pop("#s04-p{k}", {round(12.0 + k * 0.25, 2)}, 0.4);\n' for k in range(4)),
      sfx=[("pop", round(12.02 + k * 0.25, 2), 0.16) for k in range(4)])

# L3 adult account (src 15.0–17.8)
tstep("s05", 3, "Pilih akaun *dewasa*",
      [("Langkah 1: daftar akaun", 13.4), ("Pilih Akaun Dewasa (18 tahun ke atas)", 14.1), ("Bawah 18 tahun: Akaun Junior", 14.8)], 13.2,
      extra=chip("s05-c", f'{ic(ICON["check"], 36)}Akaun Dewasa', "__Y__"), extra_js='H.pop("#s05-c", 14.3, 0.45);\n', sfx=[("pop", 14.32, 0.3)])

# L4 registration form (src 17.8–23.6)
kod = (f'<div id="s06-k" style="position:absolute;left:{CX}px;top:__Y__px;width:430px;height:150px;border-radius:30px;background:{CARD};'
       f'box-shadow:var(--shadow);{CENTER}"><span style="font-family:var(--fs);font-weight:800;font-size:28px;text-transform:uppercase;'
       f'letter-spacing:0.03em;color:{GREY}">Kod pengenalan</span><span class="acc" style="font-family:var(--fd);font-weight:700;'
       f'font-size:64px;line-height:1.1;color:{ACC}">PG02634238</span></div>')
tstep("s06", 4, "Isi *borang*",
      [("Nama penuh ikut IC", 16.6), ("Tarikh lahir, e-mel, telefon", 17.9), ("Kod pengenalan dealer", 18.7), ("Tekan Proceed", 19.7)], 16.2,
      extra=kod, extra_js='H.card("#s06-k", 18.8, 0.6); H.bump("#s06-k", 19.5);\n',
      sfx=[("type6", 17.95, 0.14), ("type6", 18.75, 0.14), ("pop", 18.82, 0.3)])

# L5 download the app (src 23.6–24.9, slowed)
tstep("s07", 5, "Download *app*",
      [("Cari “Public Gold” di App Store / Play Store", 21.0), ("Muat turun &amp; buka app", 21.9)], 20.8,
      extra=ring("s07-g", 775, 1010, r=110, width=26, num_size=60),
      extra_js='H.pop("#s07-g", 21.1, 0.45); H.ring("#s07-g", 21.3, 100, 1.5);\n',
      sfx=TICKS(21.3, 1.5, 100, 20, 0.22) + [("pop", 22.82, 0.32)])

# L6 log in with the IC number (src 24.9–28.8)
tstep("s08", 6, "*Login* guna No. IC",
      [("Username: No. IC", 23.7), ("Password: No. IC", 24.3), ("12 digit, tanpa dash (-)", 24.9), ("Masuk ke dashboard", 25.6)], 23.4,
      extra=cells("s08-c", 775, "__Y__", 12, 28, 6),
      extra_js='H.cells("#s08-c", 25.0, 1.0);\n', sfx=[("type12", 25.02, 0.16)])

# L7 buy GAP gold RM100 (src 28.8–37.8)
odo = (f'<div class="c7" style="position:absolute;left:{CX}px;top:__Y__px;width:430px;height:260px">'
       + odometer("s09-o", "RM100", 0, size=120)
       + f'<div id="s09-g" style="position:absolute;left:0;top:132px;font-family:var(--fd);font-weight:700;font-size:48px;color:{INK}">≈ 0.17 g emas*</div>'
       + f'<div id="s09-h" style="position:absolute;left:0;top:196px;font-family:var(--fs);font-weight:800;font-size:28px;text-transform:uppercase;color:{GREY}">*Ikut harga semasa</div></div>')
tstep("s09", 7, "Beli *GAP emas*",
      [("Pilih Gold GAP (Au 999.9)", 27.4), ("Bayar guna FPX", 28.0), ("Masukkan jumlah", 28.6), ("Setuju T&amp;C → Place Order", 31.2)], 27.0,
      extra=odo, css=".c7 .row{width:430px;text-align:left}",
      extra_js='H.line("#s09-o", 28.7); H.roll("#s09-o", 28.7, 1.3);\nH.rise("#s09-g", 29.9, 0.5); H.rise("#s09-h", 30.1, 0.5);\n',
      sfx=ROLL_TICKS(28.7, 1.3, 3, 0.3) + [("pop", 29.92, 0.3)])

# L8 confirm & pay (src 37.8–48.9)
tstep("s10", 8, "Sahkan &amp; *bayar*",
      [("Tanda: bayar untuk diri sendiri", 33.3), ("Setuju pengakuan → Submit", 35.0), ("Pilih bank (FPX) &amp; bayar", 37.3)], 33.0,
      extra=burst("s10-x", 775, 1060, n=14, radius=240, shape="coin", size=50)
      + f'<div id="s10-s" class="acc" style="position:absolute;left:{CX}px;top:__Y__px;font-family:var(--fd);font-weight:700;font-size:150px;line-height:1;color:{ACC}">SIAP!</div>',
      extra_js='H.burst("#s10-x", 38.5); H.stamp("#s10-s", 38.5);\n', sfx=[RISER(38.5, 0.18), ("pop", 38.52, 0.42)])

# ---------------------------------------------------------------- S11 "Macam mana? Senang kan?" (recap orbit)
hub = '<span style="font-family:var(--fd);font-weight:700;font-size:56px;line-height:1;text-transform:uppercase;text-align:center">GAP<br>emas</span>'
scene("senang", enter="blur",
      html=words("s11-a", "Macam mana?", 200, 96) +
      orbit("s11-o", 540, 680, ["Daftar", "Download", "Login", "Beli GAP", "Bayar"], rx=340, ry=230, hub=hub, hub_size=230) +
      line("s11-b", "Senang kan?", 975, 150, ACC) +
      pill("s11-p", "Akaun emas GAP Public Gold", 1150, dark=True, size=34),
      js="""
H.words("#s11-a", 39.80);
H.orbit("#s11-o", 39.90, 0.12);
H.punch("#s11-b", 40.42);
H.pop("#s11-p", 41.40, 0.45);
""", sfx=[("pop", 40.44, 0.35)])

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
H.words("#s12-a", 43.32);
H.punch("#s12-b", 44.56);
H.line("#s12-c", 44.88);
H.card("#s12-card", 45.00);
H.pop("#s12-d", 45.56, 0.45);
H.floaty("#s12-card", 45.8, 48.4, 8, 2.2);
""", sfx=[("pop", 44.58, 0.38), ("whoosh-short", 45.00, 0.10), ("pop", 45.58, 0.18)])

n_scenes, n_sfx = film.write(sys.argv[1])
print("scenes", n_scenes, "sfx", n_sfx)
