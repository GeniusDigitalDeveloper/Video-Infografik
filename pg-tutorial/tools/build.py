"""PG TUTORIAL: "Macam mana nak mula simpan emas" — voice intro on the speaker's own footage, the real screen-recorded tutorial
(cropped to the phone screen, assets/video/tutorial.mp4, 8 steps slowed to ~75 % speed) in a phone frame on the left
with a step-by-step text explanation on the right, voice outro. minimal-kinetic kit, "gold-light" theme.

Times are FILM times in assets/audio/voice.mp3 (67.46 s): voice 0–6.6 s, tutorial (no voice, footage slowed to
~75 % so every action is easy to follow) 6.8–59.6 s, voice 59.8–66.1 s. The music bed has its own envelope baked in (louder, brighter track in the tutorial).
Usage: python3 tools/build.py <project_dir>"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "templates", "minimal-kinetic"))
from kit import *  # noqa: E402,F401,F403

STARTS = [0, 4.40, 6.80, 10.80, 14.40, 18.20, 25.80, 28.80, 34.00, 46.00, 59.60, 63.20]
# topic = gold savings, user asked for a bright look -> "gold-light"; bgm volume 1.0 because bgm.mp3 is pre-mixed
film = Film("PG TUTORIAL", STARTS, end=68.5, voice_dur=67.464, bgm_volume=1.0, theme="gold-light")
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


# ---------------------------------------------------------------- voiced parts: the speaker's own footage behind the infographic
# (user request, v7): in the voiced intro/outro the original recording of the speaker plays full-frame under the
# scenes (index overlays at z-index 0); those scenes drop their stage fill for a dark top/bottom scrim, use the dark
# "gold" theme (ivory + bright gold reads on the footage) and keep text in the sky (top) and on the body (bottom),
# never over the face. Intro clip: src 0–4.46 + 5.16–7.70 (same "Ok" cut as the voice, burned-in title blurred);
# outro clip: src 49.74–56.9 then the last frame held.
film.overlay('      <video id="spk1" class="clip" src="assets/video/spk_intro.mp4" data-start="0" data-duration="7.0" data-track-index="18" '
             'muted playsinline style="position:absolute;left:0;top:0;width:1080px;height:1920px;object-fit:cover;z-index:0"></video>\n')
film.overlay('      <video id="spk2" class="clip" src="assets/video/spk_outro.mp4" data-start="59.2" data-duration="9.3" data-track-index="19" '
             'muted playsinline style="position:absolute;left:0;top:0;width:1080px;height:1920px;object-fit:cover;z-index:0"></video>\n')
# ONE fixed scrim for both footage parts, in the index between the footage and the scenes, so it never moves,
# doubles or flashes during scene entrances (v8 fix); the scenes themselves are transparent over the footage
film.overlay('      <div id="scrim" style="position:absolute;left:0;top:0;width:1080px;height:1920px;z-index:0;pointer-events:none;'
             'background:linear-gradient(180deg,rgba(0,0,0,0.48) 0%,rgba(0,0,0,0.22) 24%,rgba(0,0,0,0) 38%,rgba(0,0,0,0) 50%,'
             'rgba(0,0,0,0.30) 60%,rgba(0,0,0,0.52) 100%)"></div>\n',
             'M.set("#scrim", { opacity: 0 }, 7.0);\nM.set("#scrim", { opacity: 1 }, 59.2);')
ON_FOOTAGE = (".bgfill{background:transparent!important}"
              ".row{filter:drop-shadow(0 3px 12px rgba(0,0,0,0.6))}"
              ".glass{background:rgba(22,17,10,0.58);padding:8px 30px 10px;border-radius:26px}")

# ---------------------------------------------------------------- S01 hook: many people ask (frame 0 = question)
scene("hook", theme="gold", css=ON_FOOTAGE,
      html=line("s01-k", "Ramai yang tanya saya…", 150, 48, INK, font="s", cls="sm glass") +
      chatstack("s01-c", 60, 230, [("A", "Macam mana nak mula simpan emas?"), ("S", "Nak start simpan emas, macam mana ya?"),
                                   ("N", "Cara nak mula simpan emas?")], w=960, size=34) +
      words("s01-a", "Macam mana nak mula", 1010, 56) +
      line("s01-b", "Simpan emas?", 1080, 140, ACC),
      js="""
tl.fromTo("#s01-k", { scale: 0.94 }, { scale: 1, duration: 0.7, ease: "expo.out" }, 0);
tl.fromTo("#s01-c .cb:first-child", { scale: 0.94 }, { scale: 1, duration: 0.7, ease: "expo.out" }, 0);
tl.fromTo("#s01-c .cb:nth-child(n+2)", { opacity: 0, scale: 0.5, y: 40 }, { opacity: 1, scale: 1, y: 0, duration: 0.45, ease: "back.out(1.7)", stagger: 0.7 }, at(0.9));
H.words("#s01-a", 1.52);
H.punch("#s01-b", 3.38);
""", sfx=[("pop", 0.92, 0.14), ("pop", 1.62, 0.14), ("pop", 3.40, 0.35)])

# ---------------------------------------------------------------- S02 one simple way
scene("caranya", enter="zoom", theme="gold", css=ON_FOOTAGE,
      html=line("s02-k", "Saya tunjuk", 150, 50, INK, font="s", cls="sm glass") +
      words("s02-a", "*1* cara *simple*", 235, 140),
      js="""
H.line("#s02-k", 4.50);
H.words("#s02-a", 4.98, "rise");
H.bump("#s02-a", 5.40);
""", sfx=[("pop", 5.00, 0.35), RISER(6.80, 0.12)])

# ---------------------------------------------------------------- tutorial (no voice): real recording + explanation
# The recording plays small in ONE fixed, centred phone frame across scenes s03–s10 (index overlay); those
# scenes draw the same frame at the same place and only cross-fade ("blur" entrance). Around it: step number
# + icon on the left, the key data on the right, and an animated sentence under the phone saying what happens.
VW, VH = 364, 790                             # video box (504x1094 recording scaled), stage coordinates
VX, VY = 540 - VW // 2, 262                   # index adds the 100 px stage shift
FRAME = (f'<div style="position:absolute;left:{VX - 18}px;top:{VY - 18}px;width:{VW + 36}px;height:{VH + 36}px;border-radius:58px;'
         f'background:{CARD};box-shadow:var(--shadow)"><div style="position:absolute;left:18px;top:18px;width:{VW}px;height:{VH}px;'
         f'border-radius:40px;background:{INK}"></div></div>')
film.overlay(f'      <video id="tut" class="clip" src="assets/video/tutorial.mp4" data-start="6.8" data-duration="52.8" data-track-index="20" '
             f'muted playsinline style="position:absolute;left:{VX}px;top:{VY + 100}px;width:{VW}px;height:{VH}px;object-fit:cover;'
             f'border-radius:40px;z-index:40"></video>\n',
             'M.fromTo("#tut", { opacity: 0 }, { opacity: 1, duration: 0.35, ease: "power2.out" }, 6.8);\n'
             'M.to("#tut", { opacity: 0, duration: 0.3, ease: "power2.in" }, 59.3);')
LX, RX, COLW = 90, 750, 240                   # side columns (left of / right of the phone)
RC = RX + COLW // 2                            # right column centre


def tstep(sid, k, title, icon, caption, t_cap, t0, extra="", extra_js="", sfx=(), css="", caption2=None, enter="blur"):
    num = (f'<div id="{sid}-n" class="acc" style="position:absolute;left:{LX}px;top:380px;width:{COLW}px;text-align:center;font-family:var(--fd);'
           f'font-weight:700;font-size:130px;line-height:1;color:{ACC}">{k:02d}</div>')
    ico = icard(f"{sid}-i", icon, LX + COLW // 2, 640, 170, None, 0.6)
    cap = words(f"{sid}-c", caption, 1088, 50, INK, font="s", cls="sm").replace('white-space:nowrap', '')
    cap = cap.replace(f'<span id="{sid}-c" class="ln sm"', f'<span id="{sid}-c" class="ln sm" style="white-space:normal;max-width:900px;line-height:1.25"', 1) \
        if False else cap
    cap2, cap2_js, cap2_sfx = "", "", []
    if caption2:
        text2, t2 = caption2
        cap2 = words(f"{sid}-c2", text2, 1088, 50, INK, font="s", cls="sm")
        cap2_js = f'H.out("#{sid}-c", {round(t2 - 0.25, 2)});\nH.words("#{sid}-c2", {t2});\n'
        cap2_sfx = [("whoosh-short", round(t2, 2), 0.12)]
    wrap = "white-space:normal!important;max-width:930px;line-height:1.18!important"
    scene(f"langkah{k}", enter=enter, css=css + f"#{sid}-c,#{sid}-c2{{{wrap}}}",
          html=rail(f"{sid}-r", 100, 8, k) + words(f"{sid}-a", title, 168, 68) + FRAME + num + ico + cap + cap2 + extra,
          js=(f'H.rail("#{sid}-r", {t0 + 0.15});\nH.words("#{sid}-a", {t0 + 0.2});\nH.rise("#{sid}-n", {t0 + 0.3}, 0.5);\n'
              f'H.pop("#{sid}-i", {t0 + 0.45}, 0.45);\nH.words("#{sid}-c", {t_cap});\n' + cap2_js + extra_js),
          sfx=[("whoosh-short", round(t0 + 0.2, 2), 0.2), ("pop", round(t0 + 0.47, 2), 0.16)]
          + ([("whoosh-short", round(t_cap, 2), 0.12)] if abs(t_cap - (t0 + 0.2)) > 0.15 else []) + cap2_sfx + list(sfx))


def rtxt(rid, text, y, size=28, color=INK, font="s"):
    fam = "var(--fd)" if font == "d" else "var(--fs)"
    cls = ' class="acc"' if color == ACC else ""
    return (f'<div id="{rid}"{cls} style="position:absolute;left:{RX}px;top:{y}px;width:{COLW}px;text-align:center;font-family:{fam};'
            f'font-weight:{700 if font == "d" else 800};font-size:{size}px;line-height:1.1;text-transform:uppercase;letter-spacing:0.02em;color:{color}">{text}</div>')


def rcard(rid, inner, y, h):
    return card(rid, RX, y, COLW, h, inner, extra=CENTER)


# L1 link in bio (src 7.6–10.6 → 6.8–10.8)
tstep("s03", 1, "Tekan *link* di bio", "link", "Buka profil TikTok → tekan *link di bio* → Open", 7.4, 6.8, enter="iris",
      extra=rcard("s03-x", f'<span style="font-family:var(--fs);font-weight:800;font-size:32px;color:{GREY}">pg2u.my/</span>'
                  f'<span class="acc" style="font-family:var(--fd);font-weight:700;font-size:40px;line-height:1.1;color:{ACC}">PG02634238</span>', 560, 150),
      extra_js='H.card("#s03-x", 8.6, 0.6); H.bump("#s03-x", 9.9);\n', sfx=[("pop", 8.62, 0.28)])

# L2 website + 4 easy steps (src 12.8–15.0 → 10.8–14.4)
rows4 = "".join(f'<div id="s04-p{k}" style="position:absolute;left:{RX}px;top:{470 + k * 92}px;display:flex;align-items:center;gap:14px">'
                f'<span style="flex:none;width:52px;height:52px;border-radius:50%;background:{ACC if k == 0 else CARD2};color:{ON2 if k else "#FFFFFF"};'
                f'{CENTER};font-family:var(--fd);font-weight:700;font-size:32px">{k + 1}</span>'
                f'<span style="font-family:var(--fs);font-weight:800;font-size:29px;line-height:1.05;text-transform:uppercase;color:{INK};width:172px">{t}</span></div>'
                for k, t in enumerate(["Daftar akaun", "Download app", "Penge&shy;sahan", "Penga&shy;ktifan"]))
tstep("s04", 2, "Buka *website*", "globe", "Laman dealer dibuka: ikut *4 langkah mudah*", 11.4, 10.8,
      extra=rows4, extra_js="".join(f'H.slide("#s04-p{k}", {round(12.7 + k * 0.3, 2)}, 80);\n' for k in range(4)),
      sfx=[("pop", round(12.72 + k * 0.3, 2), 0.16) for k in range(4)])

# L3 adult account (src 15.0–17.8 → 14.4–18.2)
tstep("s05", 3, "Pilih akaun *dewasa*", "idcard", "Pilih *Akaun Dewasa* (bawah 18: Akaun Junior)", 14.9, 14.4,
      extra=rtxt("s05-x", "18+", 470, 130, ACC, "d") + rtxt("s05-y", "Dewasa", 610, 44) + rtxt("s05-z", "Nama ikut IC", 672, 32, GREY),
      extra_js='H.punch("#s05-x", 15.8); H.rise("#s05-y", 16.1, 0.5); H.rise("#s05-z", 16.5, 0.5);\n', sfx=[("pop", 15.82, 0.3)])

# L4 registration form (src 17.8–23.6 → 18.2–25.8)
tstep("s06", 4, "Isi *borang*", "plan", "Isi nama ikut IC, tarikh lahir, e-mel &amp; telefon", 18.7, 18.2, caption2=("Masukkan *kod dealer* PG02634238 → Proceed", 22.4),
      sfx=[("type6", 21.2, 0.14), ("type6", 22.2, 0.14), RISER(22.4, 0.16), ("pop", 22.42, 0.45), ("whoosh-short", 24.1, 0.16)])

# dealer-code ALERT: a red pop-up over the phone (index overlay, above the video) that bounces in with a pulsing
# glow when the code is typed, then flies to the right column and stays there until the step ends
TK = theme_tokens(film.theme)
film.overlay(
    f'      <div id="kod-pop" style="position:absolute;left:230px;top:600px;width:620px;height:330px;z-index:50;opacity:0;transform-origin:50% 50%">'
    f'<div class="kp-glow" style="position:absolute;inset:-14px;border-radius:50px;background:{TK["hot"]};opacity:0"></div>'
    f'<div style="position:absolute;inset:0;border-radius:40px;background:#FFFFFF;box-shadow:0 0 0 7px {TK["hot"]},0 30px 70px rgba(150,20,10,0.35);'
    f'display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px">'
    f'<div style="display:flex;align-items:center;gap:14px"><span style="width:64px;height:64px;border-radius:50%;background:{TK["hot"]};color:#FFFFFF;'
    f'display:flex;align-items:center;justify-content:center;font-family:Oswald,sans-serif;font-weight:700;font-size:48px">!</span>'
    f'<span class="kp-small" style="font-family:Montserrat,sans-serif;font-weight:800;font-size:34px;letter-spacing:0.04em;color:{TK["hot"]}">PENTING · KOD DEALER</span></div>'
    f'<div style="font-family:Oswald,sans-serif;font-weight:700;font-size:96px;line-height:1.05;letter-spacing:0.01em;color:{TK["hot"]}">PG02634238</div>'
    f'<div class="kp-small" style="font-family:Montserrat,sans-serif;font-weight:800;font-size:30px;color:{TK["ink"]}">Isi di ruang Introducer</div></div></div>\n',
    'M.fromTo("#kod-pop", { opacity: 0, scale: 0.2, rotation: -6 }, { opacity: 1, scale: 1, rotation: 0, duration: 0.55, ease: "back.out(2.2)" }, 22.4);\n'
    'M.fromTo("#kod-pop .kp-glow", { opacity: 0.55, scale: 0.96 }, { opacity: 0, scale: 1.12, duration: 0.6, ease: "power2.out", repeat: 2 }, 22.6);\n'
    'M.fromTo("#kod-pop", { x: -12 }, { x: 0, duration: 0.5, ease: "elastic.out(1, 0.3)", immediateRender: false }, 23.0);\n'
    'M.to("#kod-pop .kp-small", { opacity: 0, duration: 0.2 }, 24.0);\n'
    'M.to("#kod-pop", { x: 330, y: 70, scale: 0.38, duration: 0.55, ease: "power3.inOut" }, 24.1);\n'
    'M.to("#kod-pop", { opacity: 0, duration: 0.3 }, 25.55);')

# L5 download the app (src 23.6–24.9 → 25.8–28.8)
tstep("s07", 5, "Download *app*", "download", "Cari app *Public Gold* di App / Play Store", 26.3, 25.8,
      extra=ring("s07-g", RC, 640, r=96, width=24, num_size=54),
      extra_js='H.pop("#s07-g", 26.4, 0.45); H.ring("#s07-g", 26.7, 100, 1.6);\n',
      sfx=TICKS(26.7, 1.6, 100, 20, 0.22) + [("pop", 28.32, 0.32)])

# L6 log in with the IC number (src 24.9–28.8 → 28.8–34.0)
dash = (f'<div id="s08-d" style="position:absolute;left:{RC - 40}px;top:700px;width:80px;height:70px;border-radius:16px;background:{CARD};'
        f'box-shadow:var(--shadow);{CENTER};font-family:var(--fd);font-weight:700;font-size:56px;color:{INK}">-'
        f'<span id="s08-dx" style="position:absolute;left:6px;right:6px;top:31px;height:8px;border-radius:4px;background:{HOT};transform:rotate(-30deg)"></span></div>')
tstep("s08", 6, "*Login* guna No. IC", "lock", "Username &amp; password: *No. IC* tanpa dash (-)", 29.0, 28.8, caption2=("Masuk ke *dashboard* akaun anda", 31.7),
      extra=rtxt("s08-a1", "No. IC", 450, 38) + rtxt("s08-x", "12", 500, 130, ACC, "d") + rtxt("s08-y", "digit", 640, 38) + dash,
      extra_js='H.rise("#s08-a1", 29.4, 0.5); H.punch("#s08-x", 29.6); H.rise("#s08-y", 29.8, 0.5); H.pop("#s08-d", 30.1, 0.4);\n'
               'tl.fromTo("#s08-dx", { scaleX: 0 }, { scaleX: 1, duration: 0.3, ease: "power4.out" }, at(30.4));\n',
      sfx=[("type12", 29.65, 0.16), ("pop", 29.62, 0.3)])

# L7 buy GAP gold RM100 (src 28.8–37.8 → 34.0–46.0)
odo = (f'<div class="c7" style="position:absolute;left:{RX}px;top:470px;width:{COLW}px;height:300px">' + odometer("s09-o", "RM100", 0, size=92)
       + f'<div id="s09-g" style="position:absolute;left:0;top:112px;width:{COLW}px;text-align:center;font-family:var(--fd);font-weight:700;font-size:44px;color:{INK}">≈ 0.17 g*</div>'
       + f'<div id="s09-h" style="position:absolute;left:0;top:172px;width:{COLW}px;text-align:center;font-family:var(--fs);font-weight:800;font-size:31px;line-height:1.15;text-transform:uppercase;color:{GREY}">*Ikut harga semasa</div></div>')
tstep("s09", 7, "Beli *GAP emas*", "goldbar", "Pilih *Gold GAP* (Au 999.9), bayar guna FPX", 34.5, 34.0, caption2=("Masukkan *RM100* → Place Order → Okay", 39.0),
      extra=odo, css=f".c7 .row{{width:{COLW}px}}",
      extra_js='H.line("#s09-o", 37.0); H.roll("#s09-o", 37.0, 2.4);\nH.rise("#s09-g", 39.6, 0.5); H.rise("#s09-h", 39.9, 0.5);\n',
      sfx=ROLL_TICKS(37.0, 2.4, 3, 0.3) + [("pop", 39.62, 0.3)])

# L8 confirm & pay (src 37.8–48.9 minus a blank loading frame → 46.0–59.6)
tstep("s10", 8, "Sahkan &amp; *bayar*", "bank", "Tanda *bayar sendiri*, setuju → Submit", 46.5, 46.0, caption2=("*Pilih bank* (FPX) &amp; buat bayaran", 53.9),
      extra=burst("s10-x", RC, 600, n=12, radius=200, shape="coin", size=46) + rtxt("s10-s", "SIAP!", 540, 100, ACC, "d"),
      extra_js='H.burst("#s10-x", 58.2); H.stamp("#s10-s", 58.2);\n', sfx=[RISER(58.2, 0.18), ("pop", 58.22, 0.42)])

# ---------------------------------------------------------------- S11 "Macam mana? Senang kan?" (on the speaker footage)
STEPS5 = ["Daftar", "Download", "Login", "Beli GAP", "Bayar"]
def recap_pill(k, t):
    cls = "pill dark" if k == 4 else "pill"
    return f'<span id="s11-p{k}" class="{cls}" style="font-size:36px"><i class="num">{k + 1}</i>{t}</span>'


recap = "".join(f'<div class="row" style="top:{y}px;display:flex;justify-content:center;gap:22px">'
                + "".join(recap_pill(k, STEPS5[k]) for k in ks) + "</div>" for y, ks in ((270, (0, 1, 2)), (372, (3, 4))))
scene("senang", enter="iris", theme="gold", css=ON_FOOTAGE,
      html=words("s11-a", "Macam mana?", 140, 96, cls="glass") + recap +
      line("s11-b", "Senang kan?", 1000, 140, ACC) +
      pill("s11-g", "Akaun emas GAP Public Gold", 1158, dark=True, size=32),
      js="""
H.line("#s11-a", 59.80);
""" + "".join(f'H.pop("#s11-p{k}", {round(59.95 + k * 0.12, 2)}, 0.4);\n' for k in range(5)) + """H.punch("#s11-b", 60.42);
H.pop("#s11-g", 61.00, 0.45);
""", sfx=[("pop", 60.44, 0.35), ("whoosh-short", 59.95, 0.12)])

# ---------------------------------------------------------------- S12 CTA: "Apa tunggu lagi? Jom daftar sekarang. Bye!"
cta = (f'<div style="display:flex;align-items:center;gap:26px">{ic(ICON["goldstack"], 120)}'
       f'<div><div style="font-family:var(--fd);font-weight:700;font-size:54px;line-height:1.1;color:{INK}">{LINK}</div>'
       f'<div style="font-family:var(--fs);font-weight:800;font-size:32px;letter-spacing:0.03em;text-transform:uppercase;color:{ACC};margin-top:6px">Link di bio</div></div></div>')
scene("cta", enter="blur", theme="gold", css=ON_FOOTAGE,
      html=words("s12-a", "Apa tunggu lagi?", 130, 90, cls="glass") +
      line("s12-b", "Jom daftar", 240, 150, ACC) +
      line("s12-c", "sekarang!", 395, 100) +
      card("s12-card", 150, 960, 780, 200, cta, extra=CENTER) +
      line("s12-d", "Bye!", 520, 70),
      js="""
H.line("#s12-a", 63.32);
H.punch("#s12-b", 64.56);
H.line("#s12-c", 64.88);
H.card("#s12-card", 65.00);
H.pop("#s12-d", 65.56, 0.45);
H.floaty("#s12-card", 65.80, 68.40, 8, 2.2);
""", sfx=[("pop", 64.58, 0.38), ("whoosh-short", 65.00, 0.10), ("pop", 65.58, 0.18)])

n_scenes, n_sfx = film.write(sys.argv[1])
print("scenes", n_scenes, "sfx", n_sfx)
