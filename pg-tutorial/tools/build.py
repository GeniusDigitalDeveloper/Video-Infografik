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
# The recording plays small in ONE fixed, centred phone frame across scenes s03–s10 (index overlay); those
# scenes draw the same frame at the same place and only cross-fade ("blur" entrance). Around it: step number
# + icon on the left, the key data on the right, and an animated sentence under the phone saying what happens.
VW, VH = 330, 716                             # video box (504x1094 recording scaled), stage coordinates
VX, VY = 540 - VW // 2, 338                   # index adds the 100 px stage shift
FRAME = (f'<div style="position:absolute;left:{VX - 18}px;top:{VY - 18}px;width:{VW + 36}px;height:{VH + 36}px;border-radius:58px;'
         f'background:{CARD};box-shadow:var(--shadow)"><div style="position:absolute;left:18px;top:18px;width:{VW}px;height:{VH}px;'
         f'border-radius:40px;background:{INK}"></div></div>')
film.overlay(f'      <video id="tut" class="clip" src="assets/video/tutorial.mp4" data-start="6.8" data-duration="32.8" data-track-index="20" '
             f'muted playsinline style="position:absolute;left:{VX}px;top:{VY + 100}px;width:{VW}px;height:{VH}px;object-fit:cover;'
             f'border-radius:40px;z-index:40"></video>\n',
             'M.fromTo("#tut", { opacity: 0 }, { opacity: 1, duration: 0.35, ease: "power2.out" }, 6.8);\n'
             'M.to("#tut", { opacity: 0, duration: 0.3, ease: "power2.in" }, 39.3);')
LX, RX, COLW = 90, 728, 262                   # side columns (left of / right of the phone)
RC = RX + COLW // 2                            # right column centre


def tstep(sid, k, title, icon, caption, t_cap, t0, extra="", extra_js="", sfx=(), css=""):
    num = (f'<div id="{sid}-n" class="acc" style="position:absolute;left:{LX}px;top:360px;width:{COLW}px;text-align:center;font-family:var(--fd);'
           f'font-weight:700;font-size:130px;line-height:1;color:{ACC}">{k:02d}</div>')
    ico = icard(f"{sid}-i", icon, LX + COLW // 2, 640, 170, None, 0.6)
    cap = words(f"{sid}-c", caption, 1092, 40, INK, font="s", cls="sm").replace('white-space:nowrap', '')
    cap = cap.replace(f'<span id="{sid}-c" class="ln sm"', f'<span id="{sid}-c" class="ln sm" style="white-space:normal;max-width:900px;line-height:1.25"', 1) \
        if False else cap
    scene(f"langkah{k}", enter="blur", css=css + f"#{sid}-c{{white-space:normal!important;max-width:920px;line-height:1.25!important}}",
          html=rail(f"{sid}-r", 140, 8, k) + words(f"{sid}-a", title, 205, 80) + FRAME + num + ico + cap + extra,
          js=(f'H.rail("#{sid}-r", {t0 + 0.15});\nH.words("#{sid}-a", {t0 + 0.2});\nH.rise("#{sid}-n", {t0 + 0.3}, 0.5);\n'
              f'H.pop("#{sid}-i", {t0 + 0.45}, 0.45);\nH.words("#{sid}-c", {t_cap});\n' + extra_js),
          sfx=[("whoosh-short", round(t0 + 0.2, 2), 0.2), ("pop", round(t0 + 0.47, 2), 0.16)]
          + ([("whoosh-short", round(t_cap, 2), 0.12)] if abs(t_cap - (t0 + 0.2)) > 0.15 else []) + list(sfx))


def rtxt(rid, text, y, size=28, color=INK, font="s"):
    fam = "var(--fd)" if font == "d" else "var(--fs)"
    cls = ' class="acc"' if color == ACC else ""
    return (f'<div id="{rid}"{cls} style="position:absolute;left:{RX}px;top:{y}px;width:{COLW}px;text-align:center;font-family:{fam};'
            f'font-weight:{700 if font == "d" else 800};font-size:{size}px;line-height:1.1;text-transform:uppercase;letter-spacing:0.02em;color:{color}">{text}</div>')


def rcard(rid, inner, y, h):
    return card(rid, RX, y, COLW, h, inner, extra=CENTER)


# L1 link in bio (src 7.6–10.6)
tstep("s03", 1, "Tekan *link* di bio", "link", "Buka profil TikTok → tekan *link di bio* → Open", 7.4, 6.8,
      extra=rcard("s03-x", f'<span style="font-family:var(--fs);font-weight:800;font-size:28px;color:{GREY}">pg2u.my/</span>'
                  f'<span class="acc" style="font-family:var(--fd);font-weight:700;font-size:46px;line-height:1.1;color:{ACC}">PG02634238</span>', 560, 150),
      extra_js='H.card("#s03-x", 7.9, 0.6); H.bump("#s03-x", 9.2);\n', sfx=[("pop", 7.92, 0.28)])

# L2 website + 4 easy steps (src 12.8–15.0)
rows4 = "".join(f'<div id="s04-p{k}" style="position:absolute;left:{RX}px;top:{470 + k * 92}px;display:flex;align-items:center;gap:14px">'
                f'<span style="flex:none;width:52px;height:52px;border-radius:50%;background:{ACC if k == 0 else CARD2};color:{ON2 if k else "#FFFFFF"};'
                f'{CENTER};font-family:var(--fd);font-weight:700;font-size:32px">{k + 1}</span>'
                f'<span style="font-family:var(--fs);font-weight:800;font-size:28px;line-height:1.05;text-transform:uppercase;color:{INK}">{t}</span></div>'
                for k, t in enumerate(["Daftar akaun", "Download app", "Penge&shy;sahan", "Penga&shy;ktifan"]))
tstep("s04", 2, "Buka *website*", "globe", "Laman dealer Public Gold dibuka: ikut *4 langkah mudah*", 10.6, 10.0,
      extra=rows4, extra_js="".join(f'H.slide("#s04-p{k}", {round(11.8 + k * 0.25, 2)}, 80);\n' for k in range(4)),
      sfx=[("pop", round(11.82 + k * 0.25, 2), 0.16) for k in range(4)])

# L3 adult account (src 15.0–17.8)
tstep("s05", 3, "Pilih akaun *dewasa*", "idcard", "Pilih *Akaun Dewasa* (bawah 18 tahun: Akaun Junior)", 13.6, 13.2,
      extra=rtxt("s05-x", "18+", 470, 130, ACC, "d") + rtxt("s05-y", "Dewasa", 610, 44) + rtxt("s05-z", "Nama ikut IC", 672, 28, GREY),
      extra_js='H.punch("#s05-x", 14.2); H.rise("#s05-y", 14.5, 0.5); H.rise("#s05-z", 14.8, 0.5);\n', sfx=[("pop", 14.22, 0.3)])

# L4 registration form (src 17.8–23.6)
tstep("s06", 4, "Isi *borang*", "plan", "Isi nama ikut IC, tarikh lahir, e-mel, telefon &amp; *kod dealer* → Proceed", 16.6, 16.2,
      extra=rcard("s06-k", f'<span style="font-family:var(--fs);font-weight:800;font-size:28px;text-transform:uppercase;color:{GREY}">Kod dealer</span>'
                  f'<span class="acc" style="font-family:var(--fd);font-weight:700;font-size:46px;line-height:1.1;color:{ACC}">PG02634238</span>', 560, 150),
      extra_js='H.card("#s06-k", 18.7, 0.6); H.bump("#s06-k", 19.6);\n',
      sfx=[("type6", 17.95, 0.14), ("type6", 18.75, 0.14), ("pop", 18.72, 0.3)])

# L5 download the app (src 23.6–24.9, slowed)
tstep("s07", 5, "Download *app*", "download", "Cari app *Public Gold* di App Store / Play Store", 20.9, 20.8,
      extra=ring("s07-g", RC, 640, r=96, width=24, num_size=54),
      extra_js='H.pop("#s07-g", 21.2, 0.45); H.ring("#s07-g", 21.4, 100, 1.4);\n',
      sfx=TICKS(21.4, 1.4, 100, 20, 0.22) + [("pop", 22.82, 0.32)])

# L6 log in with the IC number (src 24.9–28.8)
dash = (f'<div id="s08-d" style="position:absolute;left:{RC - 40}px;top:700px;width:80px;height:70px;border-radius:16px;background:{CARD};'
        f'box-shadow:var(--shadow);{CENTER};font-family:var(--fd);font-weight:700;font-size:56px;color:{INK}">-'
        f'<span id="s08-dx" style="position:absolute;left:6px;right:6px;top:31px;height:8px;border-radius:4px;background:{HOT};transform:rotate(-30deg)"></span></div>')
tstep("s08", 6, "*Login* guna No. IC", "lock", "Username &amp; password: *No. IC* 12 digit, tanpa dash (-)", 23.6, 23.4,
      extra=rtxt("s08-a1", "No. IC", 450, 34) + rtxt("s08-x", "12", 500, 130, ACC, "d") + rtxt("s08-y", "digit", 640, 34) + dash,
      extra_js='H.rise("#s08-a1", 24.6, 0.5); H.punch("#s08-x", 24.8); H.rise("#s08-y", 25.0, 0.5); H.pop("#s08-d", 25.3, 0.4);\n'
               'tl.fromTo("#s08-dx", { scaleX: 0 }, { scaleX: 1, duration: 0.3, ease: "power4.out" }, at(25.6));\n',
      sfx=[("type12", 24.85, 0.16), ("pop", 24.82, 0.3)])

# L7 buy GAP gold RM100 (src 28.8–37.8)
odo = (f'<div class="c7" style="position:absolute;left:{RX}px;top:470px;width:{COLW}px;height:300px">' + odometer("s09-o", "RM100", 0, size=92)
       + f'<div id="s09-g" style="position:absolute;left:0;top:112px;width:{COLW}px;text-align:center;font-family:var(--fd);font-weight:700;font-size:44px;color:{INK}">≈ 0.17 g*</div>'
       + f'<div id="s09-h" style="position:absolute;left:0;top:172px;width:{COLW}px;text-align:center;font-family:var(--fs);font-weight:800;font-size:28px;line-height:1.15;text-transform:uppercase;color:{GREY}">*Ikut harga semasa</div></div>')
tstep("s09", 7, "Beli *GAP emas*", "goldbar", "Pilih Gold GAP, bayar FPX, masukkan *RM100* → Place Order", 27.4, 27.0,
      extra=odo, css=f".c7 .row{{width:{COLW}px}}",
      extra_js='H.line("#s09-o", 28.6); H.roll("#s09-o", 28.6, 1.3);\nH.rise("#s09-g", 29.8, 0.5); H.rise("#s09-h", 30.0, 0.5);\n',
      sfx=ROLL_TICKS(28.6, 1.3, 3, 0.3) + [("pop", 29.82, 0.3)])

# L8 confirm & pay (src 37.8–48.9)
tstep("s10", 8, "Sahkan &amp; *bayar*", "bank", "Isi pengakuan → Submit → *pilih bank (FPX)* &amp; bayar", 33.4, 33.0,
      extra=burst("s10-x", RC, 600, n=12, radius=200, shape="coin", size=46) + rtxt("s10-s", "SIAP!", 540, 100, ACC, "d"),
      extra_js='H.burst("#s10-x", 38.4); H.stamp("#s10-s", 38.4);\n', sfx=[RISER(38.4, 0.18), ("pop", 38.42, 0.42)])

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
