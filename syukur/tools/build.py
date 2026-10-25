"""Generate the SYUKUR HyperFrames project: one sub-composition per scene + root index.html.
Times in scene scripts are FILM times (seconds in the edited voice track); each scene's
helpers subtract its host start (T0)."""
import sys, os, re, json
sys.path.insert(0, os.path.dirname(__file__))
from art import *  # noqa

P = sys.argv[1]
OVER = 0.0
END = 135.6
W, H = 1080, 1920

STARTS = [0, 9.6, 20.75, 32.45, 39.5, 48.5, 58.0, 66.85, 74.0, 80.0, 88.05, 96.4, 104.55, 112.45, 118.05, 122.85]
ENTER = ["none", "whip", "iris", "wipeup", "whip", "blur", "iris", "wipeup", "iris", "whip", "blur", "wipeup", "iris", "whip", "blur", "iris"]


def headline(hid, text, size=100, top=230, color=None, cls="hd"):
    out = []
    for tok in re.findall(r"\*[^*]+\*\S*|\S+", text):
        if tok.startswith("*"):
            core = tok.replace("*", "")
            out.append(f'<span class="w hi"><i class="mk"></i><b>{core}</b></span>')
        else:
            out.append(f'<span class="w">{tok}</span>')
    st = f"font-size:{size}px;top:{top}px;" + (f"color:{color};" if color else "")
    return f'<div id="{hid}" class="{cls}" style="{st}">{" ".join(out)}</div>'


def chip(cid, text, x, y, bg=C["teal"], fg=C["cream"], size=44):
    return (f'<div id="{cid}" class="chip" style="left:{x}px;top:{y}px;background:{bg};color:{fg};font-size:{size}px">{text}</div>')


def badge(bid, svgbody, label, x, y, bg=C["white"]):
    return (f'<div id="{bid}" class="badge" style="left:{x-110}px;top:{y-110}px;background:{bg}">'
            f'<svg viewBox="-120 -190 240 220" width="170" height="156">{svgbody}</svg><span>{label}</span></div>')


BASE_CSS = """
#root{position:absolute;inset:0;overflow:hidden;font-family:'Nunito',sans-serif}
.wrap{position:absolute;inset:0;overflow:hidden}
.bgfill{position:absolute;inset:0}
.art{position:absolute;left:0;top:0;width:1080px;height:1920px}
.layer{position:absolute;left:0;top:0;width:1080px;height:1920px}
.hd{position:absolute;left:90px;width:900px;text-align:center;font-weight:900;line-height:1.04;letter-spacing:-0.01em;color:#1D2B36;text-shadow:0 3px 14px rgba(255,255,255,0.35)}
.hd .w{display:inline-block;position:relative}
.hd .hi b{position:relative;z-index:1;font-weight:900}
.hd .mk{position:absolute;left:-10px;right:-10px;bottom:6%;height:42%;background:var(--mk,#F2B33D);border-radius:10px;z-index:0;transform-origin:0 50%}
.sub{position:absolute;left:110px;width:860px;text-align:center;font-weight:800;line-height:1.15}
.chip{position:absolute;padding:12px 30px;border-radius:999px;font-weight:900;white-space:nowrap;letter-spacing:0.02em}
.badge{position:absolute;width:220px;height:230px;border-radius:36px;display:flex;flex-direction:column;align-items:center;justify-content:center;box-shadow:0 10px 0 rgba(29,43,54,0.12)}
.badge span{font-weight:900;font-size:36px;color:#1D2B36;margin-top:2px}
.card{position:absolute;background:#FFFFFF;border-radius:36px;box-shadow:0 14px 0 rgba(0,0,0,0.15)}
"""

JS_HELPERS = """
const tl = gsap.timeline({ paused: true });
const at = (t) => Math.max(0, t - T0);
const H = {
  words(sel, t, mode, markT) {
    const w = sel + " .w";
    if (mode === "pop") tl.fromTo(w, { opacity: 0, scale: 0.55, y: 30 }, { opacity: 1, scale: 1, y: 0, duration: 0.45, ease: "back.out(1.5)", stagger: 0.08 }, at(t));
    else if (mode === "ink") tl.fromTo(w, { opacity: 0.12 }, { opacity: 1, duration: 0.18, ease: "none", stagger: 0.09 }, at(t));
    else if (mode === "line") tl.fromTo(sel, { opacity: 0, filter: "blur(10px)" }, { opacity: 1, filter: "blur(0px)", duration: 0.2, ease: "power2.out" }, at(t));
    else tl.fromTo(w, { opacity: 0, filter: "blur(6px)" }, { opacity: 1, filter: "blur(0px)", duration: 0.14, ease: "power1.out", stagger: 0.07 }, at(t));
    if (markT !== undefined) tl.fromTo(sel + " .mk", { scaleX: 0 }, { scaleX: 1, duration: 0.32, ease: "expo.out" }, at(markT));
  },
  out(sel, t) { tl.to(sel, { opacity: 0, filter: "blur(8px)", duration: 0.18, ease: "power2.in" }, at(t)); },
  pop(sel, t, d = 0.5) { tl.fromTo(sel, { opacity: 0, scale: 0.2 }, { opacity: 1, scale: 1, duration: d, ease: "back.out(1.7)" }, at(t)); },
  popB(sel, t, d = 0.5) { tl.fromTo(sel, { opacity: 0, scale: 0.2 }, { opacity: 1, scale: 1, duration: d, ease: "back.out(1.7)" }, at(t)); },
  drop(sel, t) { tl.fromTo(sel, { opacity: 0, y: -320 }, { opacity: 1, y: 0, duration: 0.75, ease: "bounce.out" }, at(t)); },
  rise(sel, t, d = 0.7) { tl.fromTo(sel, { opacity: 0, y: 90 }, { opacity: 1, y: 0, duration: d, ease: "expo.out" }, at(t)); },
  slide(sel, t, dx = -600) { tl.fromTo(sel, { opacity: 0, x: dx }, { opacity: 1, x: 0, duration: 0.6, ease: "power4.out" }, at(t)); },
  fade(sel, t, d = 0.4, to = 1) { tl.fromTo(sel, { opacity: 0 }, { opacity: to, duration: d, ease: "power1.out" }, at(t)); },
  grow(sel, t, d = 0.5) { tl.fromTo(sel, { scaleY: 0 }, { scaleY: 1, duration: d, ease: "power3.out" }, at(t)); },
  growX(sel, t, d = 0.5) { tl.fromTo(sel, { scaleX: 0 }, { scaleX: 1, duration: d, ease: "power3.out" }, at(t)); },
  stamp(sel, t) { tl.fromTo(sel, { opacity: 0, scale: 2.4, rotation: -18 }, { opacity: 1, scale: 1, rotation: -8, duration: 0.32, ease: "power4.out" }, at(t)); },
  dim(sel, t, to = 0.3) { tl.to(sel, { opacity: to, duration: 0.3, ease: "power1.out" }, at(t)); },
  bob(sel, t0, t1, amp = 10, per = 1.6) { const n = Math.max(1, Math.floor((t1 - t0) / per)); tl.to(sel, { y: -amp, duration: per / 2, ease: "sine.inOut", yoyo: true, repeat: n * 2 - 1 }, at(t0)); },
  sway(sel, t0, t1, deg = 4, per = 2.4) { const n = Math.max(1, Math.floor((t1 - t0) / per)); tl.fromTo(sel, { rotation: -deg }, { rotation: deg, duration: per / 2, ease: "sine.inOut", yoyo: true, repeat: n * 2 - 1 }, at(t0)); },
  drift(sel, t0, t1, dx = 120) { tl.fromTo(sel, { x: 0 }, { x: dx, duration: t1 - t0, ease: "none" }, at(t0)); },
  spin(sel, t0, t1, deg = 40) { tl.fromTo(sel, { rotation: 0 }, { rotation: deg, duration: t1 - t0, ease: "none" }, at(t0)); },
  twinkle(sel, t0, t1) { const n = Math.max(1, Math.floor((t1 - t0) / 1.2)); tl.fromTo(sel, { opacity: 0.35 }, { opacity: 1, duration: 0.6, ease: "sine.inOut", yoyo: true, repeat: n * 2 - 1, stagger: { each: 0.23 } }, at(t0)); },
  shake(sel, t) { tl.fromTo(sel, { x: -14 }, { x: 0, duration: 0.5, ease: "elastic.out(1, 0.3)" }, at(t)); },
};
"""

SCENES = []


def scene(name, bg, svg, html, js, sfx, css=""):
    SCENES.append(dict(name=name, bg=bg, svg=svg, html=html, js=js, sfx=sfx, css=css))


# ---------------------------------------------------------------- S01 hook
scene("hook", C["cream"],
      svg=hills(C["sage"], C["sage2"]) +
      place("s01-cloud", 220, 640, cloud(C["white"], 0.9)) +
      place("s01-bighouse", 790, 1330, house(C["white"], C["teal2"], big=True, door=C["coral"]), s=0.95) +
      place("s01-car", 780, 1350, car(C["red"]), s=0.8) +
      place("s01-fence", 0, 0, fence(560, 1080, 1350, "#F7E3C2")) +
      place("s01-house", 300, 1325, house(C["white"], C["coral"]), s=0.75) +
      place("s01-me", 440, 1400, person(shirt=C["teal2"], pose="look"), s=1.1) +
      place("s01-think", 640, 760, thought(f'<g transform="translate(-50,30) scale(0.8)">{coins(4)}</g><g transform="translate(60,40) scale(0.55)">{car(C["gold"])}</g>'), s=0.85),
      html=headline("s01-h1", "Kenapa tak pernah rasa *CUKUP?*", size=104, top=230) +
      f'<div id="s01-sub" class="sub" style="top:590px;font-size:54px;color:#B83E22">Asyik pandang rezeki orang…</div>',
      js="""
tl.fromTo("#s01-h1", { scale: 0.94 }, { scale: 1, duration: 0.6, ease: "expo.out" }, 0);
H.words("#s01-h1", 0, "none", 4.35);
H.bob("#s01-me .bob", 0.3, 9.6, 6, 1.8);
H.rise("#s01-sub", 5.7);
H.popB("#s01-bighouse", 6.4, 0.55); H.slide("#s01-car", 7.0, 500);
H.pop("#s01-think", 8.3, 0.5);
H.drift("#s01-cloud", 0, 9.9, 90);
""", sfx=[("pop", 6.42), ("whoosh-short", 7.0, 0.25), ("pop", 8.32)])
# frame 0: headline words fully visible (words "none" mode -> set visible)

# ---------------------------------------------------------------- S02 nampak
B2 = [("s02-b1", "", "Rumah", 220, 990, 12.1),
      ("s02-b2", "", "Keluarga", 840, 1030, 12.9),
      ("s02-b3", "", "Kesihatan", 220, 1215, 14.1),
      ("s02-b4", "", "Rezeki", 840, 1255, 15.0)]
scene("nampak", "#EAF4E4",
      svg=hills(C["sage"], C["sage2"]) +
      place("s02-me", 540, 1390, person(shirt=C["teal2"], pose="look"), s=0.95) +
      place("s02-view", 540, 680, f'<circle cx="-95" cy="0" r="125" fill="{C["white"]}" stroke="{C["ink"]}" stroke-width="14"/><circle cx="95" cy="0" r="125" fill="{C["white"]}" stroke="{C["ink"]}" stroke-width="14"/>'
            f'<g transform="translate(-95,50) scale(0.55)">{car(C["red"])}</g><g transform="translate(95,40) scale(0.85)">{coins(3)}</g>', s=0.85),
      html=headline("s02-h1", "Kita tak nampak apa yang *KITA ADA*", size=96, top=230) +
      headline("s02-h2", "Tapi asyik tengok milik *ORANG*", size=96, top=230) +
      "".join(f'<div id="{b}" class="chip" style="left:{x-110}px;top:{y}px;width:220px;text-align:center;background:#FFFFFF;color:#1D2B36;font-size:36px">{lab}</div>' for b, body, lab, x, y, _ in B2),
      js="""
H.enter("whip");
H.words("#s02-h1", 9.85, "blur", 11.15);
H.popB("#s02-me", 9.9, 0.5); H.bob("#s02-me .bob", 10.4, 20.9, 5, 1.8);
H.pop("#s02-b1", 12.25); H.pop("#s02-b2", 13.05); H.pop("#s02-b3", 14.25); H.pop("#s02-b4", 15.15);
H.out("#s02-h1", 17.45);
H.words("#s02-h2", 17.6, "pop", 20.28);
H.dim("#s02-b1", 17.7); H.dim("#s02-b2", 17.7); H.dim("#s02-b3", 17.7); H.dim("#s02-b4", 17.7);
H.pop("#s02-view", 18.3, 0.55);
""", sfx=[("pop", 12.12), ("pop", 12.92, 0.4), ("pop", 14.12), ("pop", 15.02, 0.4), ("whoosh-short", 18.2, 0.22)])

# ---------------------------------------------------------------- S03 jangan bandingkan
S3 = scale_beam(f'<g transform="scale(0.5)">{house(C["white"], C["coral"])}</g>', f'<g transform="scale(0.42)">{house(C["white"], C["teal2"], big=True)}</g>')
scene("bandingkan", "#FFE9D2",
      svg=hills("#F4C9A0", "#E9A979") +
      place("s03-scale", 540, 1330, S3[0]) + place("s03-beam", 540, 910, S3[1]) +
      place("s03-no", 540, 1010, f'<circle r="300" fill="none" stroke="{C["red"]}" stroke-width="44"/><line x1="-212" y1="-212" x2="212" y2="212" stroke="{C["red"]}" stroke-width="44" stroke-linecap="round"/>'),
      html=chip("s03-chip", "NASIHAT &amp; PESANAN", 270, 230, C["teal"], C["cream"]) +
      headline("s03-h1", "Jangan *BANDINGKAN*", size=104, top=340) +
      f'<div id="s03-sub" class="sub" style="top:600px;font-size:52px;color:{C["ink"]}">dengan rezeki &amp; hidup orang lain</div>' +
      f'<div id="s03-l1" class="chip" style="left:120px;top:690px;background:{C["white"]};color:{C["ink"]};font-size:38px">Hidup kita</div>'
      f'<div id="s03-l2" class="chip" style="left:640px;top:690px;background:{C["white"]};color:{C["ink"]};font-size:38px">Hidup orang</div>',
      js="""
H.enter("iris");
H.pop("#s03-chip", 22.1, 0.45);
H.popB("#s03-scale", 23.3, 0.6); H.pop("#s03-beam", 23.45, 0.6);
H.rise("#s03-l1", 24.3, 0.5); H.rise("#s03-l2", 24.9, 0.5);
tl.to("#s03-beam", { rotation: 9, duration: 0.9, ease: "power2.inOut" }, at(25.0));
H.words("#s03-h1", 26.2, "pop", 26.6);
H.out("#s03-l1", 26.5); H.out("#s03-l2", 26.5);
H.stamp("#s03-no", 26.65);
H.rise("#s03-sub", 29.9);
tl.to("#s03-beam", { rotation: -9, duration: 1.2, ease: "power2.inOut" }, at(28.2));
tl.to("#s03-beam", { rotation: 6, duration: 1.2, ease: "power2.inOut" }, at(30.2));
""", sfx=[("click-soft", 22.05, 0.5), ("pop", 26.25, 0.4), ("pop", 26.68, 0.55)])

# ---------------------------------------------------------------- S04 bahagia bukan tunggu
ROWS = [("Rumah besar", 36.4, True), ("Kereta mewah", 36.95, True), ("Gaji tinggi", 37.5, True), ("Segalanya…", 38.2, False)]
rows_html = ""
for i, (lab, t, ok) in enumerate(ROWS):
    mark = ('<svg viewBox="0 0 40 40" width="40" height="40"><path d="M8,21 L17,30 L33,10" fill="none" stroke="#1E7A70" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></svg>' if ok else "?")
    col = C["teal2"] if ok else C["coral"]
    rows_html += (f'<div id="s04-r{i}" style="position:absolute;left:50px;top:{50+i*100}px;display:flex;align-items:center;gap:26px;font-size:46px;font-weight:800;color:{C["ink"]}">'
                  f'<span style="width:66px;height:66px;border-radius:16px;border:6px solid {col};display:flex;align-items:center;justify-content:center;color:{col};font-weight:900">{mark}</span>{lab}</div>')
scene("tunggu", C["teal"],
      svg=hills(C["teal2"], "#0C3B38") + place("s04-sun", 900, 1300, f'<circle r="120" fill="{C["gold"]}" opacity="0.9"/>'),
      html=headline("s04-h1", "Bahagia *BUKAN* tunggu segalanya ada", size=100, top=220, color=C["cream"]) +
      f'<div id="s04-card" class="card" style="left:190px;top:640px;width:700px;height:560px">{rows_html}'
      f'<div style="position:absolute;left:50px;top:460px;width:600px;height:40px;border-radius:20px;background:#E7E2D6"><div id="s04-bar" style="width:100%;height:100%;border-radius:20px;background:{C["gold"]}"></div></div>'
      f'<div id="s04-pct" style="position:absolute;right:40px;top:398px;font-size:40px;font-weight:900;color:{C["coral"]}">Bahagia? 99%</div></div>' +
      f'<svg id="s04-x" viewBox="-100 -100 200 200" style="position:absolute;left:290px;top:670px;width:500px;height:500px"><path d="M-70,-70 L70,70 M70,-70 L-70,70" stroke="{C["red"]}" stroke-width="30" stroke-linecap="round"/></svg>',
      css=".card{overflow:hidden}",
      js="""
H.enter("wipeup");
H.words("#s04-h1", 32.7, "ink", 34.85);
H.rise("#s04-card", 35.4);
H.slide("#s04-r0", 36.4, -300); H.slide("#s04-r1", 36.95, -300); H.slide("#s04-r2", 37.5, -300); H.slide("#s04-r3", 38.2, -300);
tl.fromTo("#s04-bar", { scaleX: 0 }, { scaleX: 0.99, duration: 2.2, ease: "power2.out", transformOrigin: "0% 50%" }, at(36.4));
H.fade("#s04-pct", 38.5, 0.3); H.shake("#s04-r3", 38.75);
H.stamp("#s04-x", 38.95);
H.bob("#s04-sun", 32.5, 39.9, 8, 2.4);
""", sfx=[("click-soft", 36.42, 0.5), ("click-soft", 36.97, 0.5), ("click-soft", 37.52, 0.5), ("pop", 38.98, 0.5)])

# ---------------------------------------------------------------- S05 amanah
scene("amanah", C["cream"],
      svg=hills(C["sage"], C["sage2"]) +
      place("s05-glow", 380, 900, f'<circle r="120" fill="{C["gold2"]}" opacity="0.6"/><circle r="64" fill="{C["gold"]}"/>' + star4(C["white"], 30)) +
      place("s05-mat", 380, 1345, sajadah(), s=0.95) +
      place("s05-me", 380, 1350, person(shirt=C["teal2"], pose="fold"), s=0.9) +
      place("s05-friend", 800, 1360, person(shirt=C["coral"], head="tudung", hijab=C["gold"], pose="stand"), s=0.78) +
      place("s05-box", 660, 1155, gift(C["gold"], C["coral"], 110)),
      html=headline("s05-h1", "Jangan tunggu, jalankan *AMANAH*", size=106, top=220) +
      chip("s05-c1", "sebagai Muslim", 110, 600, C["teal"], C["cream"]) +
      chip("s05-c2", "sebagai manusia", 545, 600, C["coral"], C["white"]),
      js="""
H.enter("whip");
H.words("#s05-h1", 39.75, "blur", 43.7);
H.popB("#s05-me", 40.2, 0.55); H.bob("#s05-me .bob", 40.8, 48.9, 4, 2.0);
H.pop("#s05-glow", 43.65, 0.6); H.spin("#s05-glow", 43.7, 48.9, 60);
H.growX("#s05-mat", 46.0, 0.5);
H.pop("#s05-c1", 46.25, 0.45);
H.popB("#s05-friend", 47.1, 0.5);
H.slide("#s05-box", 47.4, -250);
H.pop("#s05-c2", 47.55, 0.45);
""", sfx=[("sparkle", 43.66, 0.35), ("pop", 46.28, 0.5), ("pop", 47.58, 0.5)])

# ---------------------------------------------------------------- S06 firman
STARS = [(120, 300), (260, 210), (980, 520), (90, 760), (1000, 860), (180, 1060), (930, 1180), (430, 190), (720, 260)]
AYAH1 = "لَئِن شَكَرْتُمْ لَأَزِيدَنَّكُمْ"
AYAH2 = "وَلَئِن كَفَرْتُمْ إِنَّ عَذَابِي لَشَدِيدٌ"
scene("firman", C["night"],
      svg=f'<defs><radialGradient id="s06-g" cx="50%" cy="45%" r="60%"><stop offset="0" stop-color="{C["night2"]}"/><stop offset="1" stop-color="{C["night"]}"/></radialGradient></defs>'
      f'<rect width="1080" height="1920" fill="url(#s06-g)"/>' +
      "".join(f'<g transform="translate({x},{y})"><g class="s06-st">{star4(C["gold2"], 14 + (i % 3) * 6)}</g></g>' for i, (x, y) in enumerate(STARS)) +
      place("s06-moon", 860, 330, crescent(C["gold2"], 70)) +
      place("s06-lamp", 150, 420, lantern(), s=0.9, oy=-234) +
      hills("#0B1A30", "#08142A", 1380) +
      place("s06-rehal", 540, 1360, rehal(), s=1.0),
      html=f'<div id="s06-k" class="chip" style="left:290px;top:230px;background:{C["gold"]};color:{C["night"]};font-size:46px">Firman Allah SWT</div>' +
      f'<div id="s06-t" class="sub" style="top:340px;font-size:70px;font-weight:900;color:{C["cream"]}">Surah Ibrahim · Ayat 7</div>' +
      f'<div id="s06-card" style="position:absolute;left:90px;top:500px;width:900px;height:560px;border-radius:40px;background:rgba(255,244,224,0.07);border:4px solid rgba(242,179,61,0.55)"></div>' +
      f'<div id="s06-a1" class="ar" style="top:560px">{AYAH1}</div>' +
      f'<div id="s06-a2" class="ar" style="top:780px">{AYAH2}</div>',
      css="@font-face{font-family:'Amiri';src:url('assets/fonts/amiri-arabic-700.woff2') format('woff2');font-weight:700}"
          ".ar{position:absolute;left:110px;width:860px;text-align:center;direction:rtl;font-family:'Amiri',serif;font-weight:700;font-size:84px;line-height:1.9;color:#FFD27A}",
      js="""
H.enter("blur");
H.pop("#s06-k", 48.7, 0.45);
H.words("#s06-t", 50.9, "line");
H.fade("#s06-card", 51.6, 0.5);
tl.fromTo("#s06-a1", { opacity: 0, clipPath: "inset(0% 0% 0% 100%)" }, { opacity: 1, clipPath: "inset(0% 0% 0% 0%)", duration: 2.2, ease: "power1.inOut" }, at(52.4));
tl.fromTo("#s06-a2", { opacity: 0, clipPath: "inset(0% 0% 0% 100%)" }, { opacity: 1, clipPath: "inset(0% 0% 0% 0%)", duration: 1.6, ease: "power1.inOut" }, at(55.0));
H.twinkle(".s06-st", 48.2, 58.3);
H.sway("#s06-lamp", 48.2, 58.3, 3, 3.0);
H.rise("#s06-rehal", 48.6, 0.8);
H.pop("#s06-moon", 48.9, 0.7);
""", sfx=[("whoosh-cinematic", 46.0, 0.22), ("sparkle", 52.42, 0.3)])

# ---------------------------------------------------------------- S07 maksud
scene("maksud", C["cream"],
      svg=layer_html(f'<div id="s07-dark" style="position:absolute;left:0;top:800px;width:1080px;height:1120px;background:{C["plum"]};transform-origin:50% 100%"></div>') +
      place("s07-g1", 290, 700, gift(C["coral"], C["gold"], 120)) +
      place("s07-g2", 540, 700, gift(C["teal2"], C["gold"], 140)) +
      place("s07-g3", 790, 700, gift(C["gold"], C["coral"], 120)) +
      place("s07-storm", 540, 1190, storm("s07-bolt"), s=0.8),
      html=headline("s07-h1", "Jika *BERSYUKUR*", size=96, top=200, cls="hd") +
      f'<div id="s07-s1" class="sub" style="top:310px;font-size:54px;color:{C["teal"]}">Allah tambah nikmat</div>' +
      headline("s07-h2", "Jika *KUFUR*", size=96, top=850, color=C["cream"]) +
      f'<div id="s07-s2" class="sub" style="top:960px;font-size:54px;color:#F6B7A9">azab-Nya amat pedih</div>',
      css="#s07-h2 .mk{background:#D94A3D}",
      js="""
H.enter("iris");
H.words("#s07-h1", 58.1, "blur", 59.1);
H.rise("#s07-s1", 60.4, 0.6);
H.popB("#s07-g2", 60.45); H.popB("#s07-g1", 60.75); H.popB("#s07-g3", 61.0);
tl.fromTo("#s07-dark", { scaleY: 0 }, { scaleY: 1, duration: 0.5, ease: "power3.inOut" }, at(61.4));
H.words("#s07-h2", 61.8, "pop", 62.6);
H.rise("#s07-s2", 64.2, 0.6);
H.rise("#s07-storm", 63.0, 0.7);
tl.fromTo("#s07-bolt", { opacity: 0 }, { opacity: 1, duration: 0.06, yoyo: true, repeat: 3 }, at(65.2));
""", sfx=[("pop", 60.47, 0.45), ("pop", 60.77, 0.35), ("pop", 61.02, 0.35), ("whoosh-short", 61.4, 0.25)])

# ---------------------------------------------------------------- S08 umat
FIG = [(-300, 230, C["coral"], "kopiah"), (-180, 330, C["gold"], "tudung"), (0, 370, C["teal2"], "kopiah"),
       (180, 330, C["sage2"], "tudung"), (300, 230, C["red"], "hair")]
figs = "".join(place(f"s08-f{k}", 540 + x, 1000 + y, person(shirt=c, head=h, hijab=C["teal"]), s=0.42, cls="s08-f") for k, (x, y, c, h) in enumerate(FIG))
scene("umat", C["sky"],
      svg=place("s08-cl1", 160, 760, cloud(C["white"], 0.8)) + place("s08-cl2", 900, 640, cloud(C["white"], 0.7)) +
      place("s08-globe", 540, 1000, globe()) + figs,
      html=headline("s08-h1", "Allah dah beritahu kita *SEMUA*", size=104, top=220) +
      chip("s08-c1", "Umat manusia", 130, 560, C["teal"], C["cream"]) +
      chip("s08-c2", "Umat Islam", 600, 560, C["gold"], C["ink"]),
      js="""
H.enter("wipeup");
H.words("#s08-h1", 67.0, "blur", 71.5);
H.pop("#s08-globe", 67.6, 0.7);
tl.fromTo(".s08-f", { opacity: 0, scale: 0 }, { opacity: 1, scale: 1, duration: 0.4, ease: "back.out(2)", stagger: 0.12 }, at(71.3));
H.pop("#s08-c1", 72.4, 0.45); H.pop("#s08-c2", 72.85, 0.45);
H.drift("#s08-cl1", 66.5, 74.1, 70); H.drift("#s08-cl2", 66.5, 74.1, -60);
""", sfx=[("pop", 71.32, 0.35), ("pop", 72.42, 0.5), ("pop", 72.87, 0.5)])

# ---------------------------------------------------------------- S09 syukur saja
scene("syukursaja", C["teal"],
      svg=place("s09-rays", 540, 1050, rays(C["gold2"], 18, 900, 0.18)) +
      hills(C["teal2"], "#0C3B38") +
      place("s09-me", 540, 1380, person(shirt=C["coral"], pose="doa"), s=1.05),
      html=f'<div id="s09-k" class="sub" style="top:230px;font-size:62px;color:{C["cream"]}">Apa yang Allah bagi…</div>' +
      f'<div id="s09-big" class="sub" style="top:330px;font-size:170px;font-weight:900;letter-spacing:-0.02em;color:{C["gold"]};line-height:1">SYUKUR</div>' +
      f'<div id="s09-saja" class="sub" style="top:510px;font-size:96px;font-weight:900;color:{C["cream"]}">SAJA.</div>' +
      f'<div id="s09-s" class="sub" style="top:650px;font-size:52px;font-weight:900;color:{C["cream"]}">Kita kena syukur.</div>',
      js="""
H.enter("iris");
H.words("#s09-k", 74.0, "line");
H.popB("#s09-me", 74.2, 0.6); H.bob("#s09-me .bob", 74.8, 80.3, 6, 2.0);
H.spin("#s09-rays", 73.4, 80.3, 25);
tl.fromTo("#s09-big", { opacity: 0, scale: 1.6, filter: "blur(10px)" }, { opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.5, ease: "expo.out" }, at(76.75));
H.pop("#s09-saja", 77.55, 0.4);
H.rise("#s09-s", 78.35, 0.5);
""", sfx=[("sparkle", 76.77, 0.4), ("pop", 77.57, 0.4)])

# ---------------------------------------------------------------- S10 tambah
scene("tambah", C["cream"],
      svg=hills("#F4C9A0", "#E9A979") +
      place("s10-g1", 330, 1330, gift(C["coral"], C["gold"], 220)) +
      place("s10-g2", 330, 1124, gift(C["teal2"], C["gold"], 170)) +
      place("s10-g3", 330, 960, gift(C["gold"], C["coral"], 130)) +
      place("s10-g4", 760, 1330, f'<ellipse cx="0" cy="-90" rx="120" ry="90" fill="{C["sage2"]}"/><path d="M-20,-180 Q0,-230 20,-180" stroke="{C["gold"]}" stroke-width="16" fill="none"/>'
            f'<rect x="-120" y="-100" width="240" height="22" fill="{C["gold"]}"/>') +
      place("s10-p1", 560, 1000, f'<text font-family="Nunito" font-weight="900" font-size="110" fill="{C["teal2"]}" text-anchor="middle">+1</text>') +
      place("s10-p2", 600, 820, f'<text font-family="Nunito" font-weight="900" font-size="130" fill="{C["coral"]}" text-anchor="middle">+2</text>'),
      html=f'<div id="s10-k" class="sub" style="top:230px;font-size:62px;color:{C["ink"]}">Bila kita syukur…</div>' +
      headline("s10-h1", "Allah *BAGI LAGI*", size=92, top=320) +
      f'<div id="s10-h2" class="sub" style="top:450px;font-size:76px;font-weight:900;color:{C["coral"]}">&amp; tambah nikmat</div>' +
      f'<div id="s10-s" class="sub" style="top:560px;font-size:46px;color:{C["teal"]}">walaupun bukan apa yang kita nak</div>',
      js="""
H.enter("whip");
H.words("#s10-k", 80.15, "line");
H.drop("#s10-g1", 81.4);
H.words("#s10-h1", 82.2, "pop", 83.1);
H.drop("#s10-g2", 82.6); H.pop("#s10-p1", 82.9, 0.45);
H.drop("#s10-g3", 83.45);
H.rise("#s10-h2", 84.6, 0.5); H.pop("#s10-p2", 84.65, 0.45);
H.rise("#s10-s", 85.8, 0.6);
H.popB("#s10-g4", 86.4, 0.55); H.sway("#s10-g4", 87.0, 88.4, 5, 0.7);
""", sfx=[("pop", 81.72, 0.4), ("pop", 82.92, 0.4), ("pop", 83.77, 0.4), ("sparkle", 84.62, 0.35), ("pop", 86.42, 0.35)])

# ---------------------------------------------------------------- S11 kufur
scene("kufur", "#241A2B",
      svg=f'<rect id="s11-flash" width="1080" height="1920" fill="#FFFFFF" opacity="0"/>' +
      hills("#3A2C45", "#2A1F33") +
      place("s11-storm", 540, 830, storm("s11-bolt"), s=1.05) +
      place("s11-me", 760, 1380, person(shirt=C["grey"], pose="stand"), s=0.85),
      html=headline("s11-h1", "Kalau *KUFUR*…", size=100, top=230, color=C["cream"]) +
      f'<div id="s11-k" class="sub" style="top:390px;font-size:60px;color:{C["cream"]}">ketahuilah, azab Allah</div>' +
      f'<div id="s11-big" class="sub" style="top:470px;font-size:104px;font-weight:900;color:#FF7A66">SANGAT PEDIH</div>' +
      f'<div id="s11-s" class="sub" style="top:600px;font-size:46px;color:#C9BBD6">Kita kena tahu.</div>',
      css="#s11-h1 .mk{background:#D94A3D}",
      js="""
H.enter("blur");
H.words("#s11-h1", 88.75, "pop", 88.95);
H.rise("#s11-storm", 88.4, 0.8);
H.popB("#s11-me", 88.6, 0.5);
tl.to("#s11-me", { scale: 0.92, duration: 0.6, ease: "power2.out" }, at(91.7));
H.words("#s11-k", 90.9, "line");
tl.fromTo("#s11-big", { opacity: 0, scale: 1.4 }, { opacity: 1, scale: 1, duration: 0.3, ease: "power4.out" }, at(92.45));
tl.fromTo("#s11-bolt", { opacity: 0 }, { opacity: 1, duration: 0.05, yoyo: true, repeat: 5 }, at(92.45));
tl.fromTo("#s11-flash", { opacity: 0 }, { opacity: 0.35, duration: 0.05, yoyo: true, repeat: 1 }, at(92.45));
H.shake("#s11-big", 92.75);
H.rise("#s11-s", 93.6, 0.5);
H.drift("#s11-storm .bob", 88.4, 96.8, -40);
""", sfx=[("impact-bass-2", 86.8, 0.3), ("whoosh", 92.3, 0.3)])

# ---------------------------------------------------------------- S12 balasan
S12 = scale_beam(f'<g transform="scale(0.8)">{heart(C["sage2"], 0.8)}</g>', f'<g transform="translate(0,-10) scale(0.5)">{boulder()}</g>')
scene("balasan", C["plum"],
      svg=hills("#3A2C45", "#2A1F33") +
      place("s12-scale", 540, 1330, S12[0], s=0.95) + place("s12-beam", 540, 931, S12[1], s=0.95) +
      place("s12-me", 560, 1380, person(shirt=C["grey"], pose="carry"), s=0.85) +
      place("s12-rock", 560, 1040, boulder(), s=0.85),
      html=headline("s12-h1", "Balasan dosa di *AKHIRAT*", size=110, top=230, color=C["cream"]) +
      headline("s12-h2", "atau *DIUJI* di dunia", size=110, top=230, color=C["cream"]),
      css="#s12-h1 .mk,#s12-h2 .mk{background:#D94A3D}",
      js="""
H.enter("wipeup");
H.words("#s12-h1", 96.55, "blur", 98.65);
H.popB("#s12-scale", 96.9, 0.6); H.pop("#s12-beam", 97.0, 0.5);
tl.to("#s12-beam", { rotation: 12, duration: 1.2, ease: "bounce.out" }, at(97.6));
H.out("#s12-h1", 99.15); tl.to("#s12-scale", { opacity: 0, duration: 0.25 }, at(99.15)); tl.to("#s12-beam", { opacity: 0, duration: 0.25 }, at(99.15));
H.words("#s12-h2", 99.3, "pop", 101.8);
H.popB("#s12-me", 99.6, 0.5);
H.drop("#s12-rock", 101.75);
tl.to("#s12-me", { scaleY: 0.9, duration: 0.25, ease: "power2.out" }, at(102.25));
tl.to("#s12-me", { scaleY: 1, duration: 0.6, ease: "power2.out" }, at(102.5));
""", sfx=[("whoosh-short", 97.55, 0.25), ("pop", 99.32, 0.35), ("impact-bass-2", 100.1, 0.18)])

# ---------------------------------------------------------------- S13 syukurlah
ORB = [(-280, -40, house(C["white"], C["coral"]), 0.55), (280, -40, family(), 0.9), (-250, 260, heart(), 1.1), (250, 260, bowl(), 0.9)]
orb = "".join(place(f"s13-o{k}", 540 + x, 1000 + y, b, s=s, cls="s13-o") for k, (x, y, b, s) in enumerate(ORB))
scene("syukurlah", C["cream"],
      svg=hills(C["sage"], C["sage2"]) +
      orb +
      place("s13-me", 540, 1390, person(shirt=C["teal2"], pose="hug"), s=0.95) +
      place("s13-hg", 830, 1330, hourglass(), s=0.9, oy=-112) +
      place("s13-gift", 280, 1330, gift(C["coral"], C["gold"], 180)),
      html=headline("s13-h1", "*SYUKURLAH* apa yang kita ada", size=104, top=220) +
      f'<div id="s13-k" class="sub" style="top:230px;font-size:62px;color:{C["ink"]}">Apa yang kita nak…</div>' +
      headline("s13-h2", "tak semestinya dapat *TERUS*", size=100, top=330),
      js="""
H.enter("iris");
H.words("#s13-h1", 104.75, "pop", 105.1);
H.popB("#s13-me", 105.0, 0.5);
tl.fromTo(".s13-o", { opacity: 0, scale: 0 }, { opacity: 1, scale: 1, duration: 0.45, ease: "back.out(1.8)", stagger: 0.2 }, at(106.1));
H.out("#s13-h1", 107.75); tl.to(".s13-o", { opacity: 0, duration: 0.25 }, at(107.75));
tl.to("#s13-me", { opacity: 0, duration: 0.25 }, at(107.75));
H.words("#s13-k", 107.95, "line");
H.popB("#s13-gift", 108.5, 0.5);
H.words("#s13-h2", 110.3, "blur", 111.95);
H.popB("#s13-hg", 110.9, 0.5);
tl.to("#s13-hg", { rotation: 180, duration: 0.6, ease: "power2.inOut" }, at(111.5));
""", sfx=[("pop", 104.82, 0.35), ("pop", 106.12, 0.3), ("pop", 106.52, 0.3), ("pop", 108.52, 0.4), ("pop", 110.92, 0.4)])

# ---------------------------------------------------------------- S14 masa
NODES = [("s14-n1", 240, 1230, hourglass(), 0.55, "Masa hadapan", 114.4),
         ("s14-n2", 560, 1010, f'<g transform="translate(0,-90)"><rect x="-80" y="-70" width="160" height="150" rx="16" fill="{C["white"]}"/><rect x="-80" y="-70" width="160" height="40" rx="12" fill="{C["coral"]}"/>'
          f'<text y="50" font-family="Nunito" font-weight="900" font-size="80" fill="{C["ink"]}" text-anchor="middle">7</text></g>', 0.9, "Akan datang", 115.6),
         ("s14-n3", 810, 900, gate(), 0.58, "Syurga", 116.8)]
path_d = "M110,1300 C300,1290 300,1120 540,1080 C760,1040 740,920 960,900"
scene("masa", "#FDE7C8",
      svg=f'<defs><radialGradient id="s14-g" cx="80%" cy="40%" r="70%"><stop offset="0" stop-color="#FFF4E0"/><stop offset="1" stop-color="#F7CFA0"/></radialGradient></defs>'
      f'<rect width="1080" height="1920" fill="url(#s14-g)"/>' + hills("#F4C9A0", "#E9A979", 1420) +
      f'<path id="s14-path" d="{path_d}" fill="none" stroke="{C["teal2"]}" stroke-width="14" stroke-linecap="round" stroke-dasharray="2 34"/>' +
      "".join(place(i, x, y, b, s=s) for i, x, y, b, s, _, _ in NODES),
      html=f'<div id="s14-k" class="sub" style="top:230px;font-size:62px;color:{C["ink"]}">Mungkin Allah beri…</div>' +
      headline("s14-h1", "di masa hadapan, atau dalam *SYURGA*", size=86, top=320) +
      "".join(f'<div id="{i}-l" class="chip" style="left:{x-150}px;top:{ly}px;width:300px;text-align:center;background:{C["white"]};color:{C["ink"]};font-size:38px">{lab}</div>'
              for (i, x, y, b, s, lab, _), ly in zip(NODES, (1075, 965, 1100))),
      css="#s14-n3-l{background:#F2B33D!important}",
      js="""
H.enter("whip");
H.words("#s14-k", 112.7, "line");
tl.fromTo("#s14-path", { clipPath: "inset(0% 100% 0% 0%)" }, { clipPath: "inset(0% 0% 0% 0%)", duration: 2.8, ease: "power1.inOut" }, at(113.8));
H.popB("#s14-n1", 114.4); H.rise("#s14-n1-l", 114.5, 0.5);
H.popB("#s14-n2", 115.6); H.rise("#s14-n2-l", 115.7, 0.5);
H.popB("#s14-n3", 116.75); H.rise("#s14-n3-l", 116.85, 0.5);
H.words("#s14-h1", 114.3, "blur", 117.0);
""", sfx=[("pop", 114.42, 0.4), ("pop", 115.62, 0.4), ("sparkle", 116.78, 0.35)])

# ---------------------------------------------------------------- S15 hanya Allah tahu
STARS2 = [(100, 260), (330, 200), (620, 300), (960, 420), (180, 560), (880, 700), (520, 620), (90, 900), (990, 980)]
scene("tahu", C["night"],
      svg=f'<defs><radialGradient id="s15-g" cx="70%" cy="30%" r="80%"><stop offset="0" stop-color="{C["night2"]}"/><stop offset="1" stop-color="{C["night"]}"/></radialGradient></defs>'
      f'<rect width="1080" height="1920" fill="url(#s15-g)"/>' +
      "".join(f'<g transform="translate({x},{y})"><g class="s15-st">{star4(C["gold2"], 12 + (i % 3) * 6)}</g></g>' for i, (x, y) in enumerate(STARS2)) +
      place("s15-moon", 800, 860, crescent(C["gold2"], 110)) +
      hills("#0B1A30", "#08142A", 1340) +
      place("s15-me", 330, 1360, person(shirt=C["teal2"], pose="doa"), s=0.85),
      html=headline("s15-h1", "Hanya *ALLAH* yang tahu", size=112, top=230, color=C["cream"]) +
      f'<div id="s15-s" class="sub" style="top:500px;font-size:66px;font-weight:900;color:{C["gold2"]}">apa yang kita perlukan</div>',
      css="#s15-h1 .mk{background:#1E7A70}",
      js="""
H.enter("blur");
H.words("#s15-h1", 118.25, "ink", 118.8);
H.rise("#s15-s", 120.4, 0.6);
H.pop("#s15-moon", 118.6, 0.8);
H.popB("#s15-me", 118.9, 0.5); H.bob("#s15-me .bob", 119.4, 123.2, 4, 2.0);
H.twinkle(".s15-st", 117.8, 123.2);
""", sfx=[])

# ---------------------------------------------------------------- S16 penutup
scene("penutup", C["teal"],
      svg=place("s16-rays", 540, 820, rays(C["gold2"], 20, 1000, 0.16)) +
      hills(C["teal2"], "#0C3B38") +
      place("s16-l1", 160, 330, lantern(), s=0.8, oy=-208) + place("s16-l2", 920, 340, lantern(), s=0.7, oy=-182) +
      place("s16-me", 540, 1390, person(shirt=C["coral"], pose="doa"), s=0.9) +
      "".join(place(f"s16-sp{k}", x, y, star4(C["gold2"], 22), cls="s16-sp") for k, (x, y) in enumerate(((250, 860), (830, 900), (180, 700), (900, 680)))),
      html=f'<div id="s16-k" class="sub" style="top:230px;font-size:58px;color:{C["cream"]}">Semoga perkongsian ini</div>' +
      headline("s16-h1", "memberi *MANFAAT*", size=92, top=320, color=C["cream"]) +
      f'<div id="s16-k2" class="sub" style="top:470px;font-size:58px;color:{C["cream"]}">&amp; menambah rasa</div>' +
      f'<div id="s16-big" class="sub" style="top:560px;font-size:190px;font-weight:900;letter-spacing:-0.02em;color:{C["gold"]};line-height:1">SYUKUR</div>' +
      f'<div id="s16-ins" class="sub" style="top:790px;font-size:56px;font-weight:900;color:{C["cream"]}">InsyaAllah.</div>',
      css="#s16-h1 .mk{background:#E8664A} #s16-wrap .sub,#s16-wrap .hd{text-shadow:0 3px 16px rgba(8,40,36,0.75)}",
      js="""
H.enter("iris");
H.words("#s16-k", 124.2, "line");
H.words("#s16-h1", 127.3, "pop", 127.9);
H.words("#s16-k2", 129.7, "line");
tl.fromTo("#s16-big", { opacity: 0, scale: 1.7, filter: "blur(12px)" }, { opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.6, ease: "expo.out" }, at(131.05));
H.pop(".s16-sp", 131.2, 0.5);
H.rise("#s16-ins", 133.4, 0.6);
H.popB("#s16-me", 123.3, 0.6); H.bob("#s16-me .bob", 123.9, 135.0, 5, 2.2);
H.spin("#s16-rays", 122.6, 135.0, 30);
H.sway("#s16-l1", 122.6, 135.0, 3, 3.0); H.sway("#s16-l2", 122.6, 135.0, 3, 3.4);
""", sfx=[("pop", 127.32, 0.35), ("sparkle", 131.07, 0.45)])


def art_layers(s):
    out = []
    for k, part in enumerate(s.split(LM)):
        if not part.strip():
            continue
        if part.startswith("<div"):
            out.append(part)
        else:
            out.append(f'<svg class="art" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">{part}</svg>')
    return "\n      ".join(out)


# ---------------------------------------------------------------- write files
os.makedirs(f"{P}/compositions", exist_ok=True)
hosts, audio = [], []
for i, sc in enumerate(SCENES):
    sid = f"s{i+1:02d}"
    real = STARTS[i]
    hstart = 0 if i == 0 else round(real - OVER, 3)
    nxt = STARTS[i + 1] if i + 1 < len(SCENES) else END
    hdur = round(nxt - hstart, 3)
    sc["sid"], sc["hstart"], sc["hdur"] = sid, hstart, hdur
    js = sc["js"]
    ENTER_JS = {
        "iris": 'tl.fromTo("#{w}", {{ clipPath: "circle(0% at 50% 48%)" }}, {{ clipPath: "circle(120% at 50% 48%)", duration: 0.55, ease: "power2.inOut" }}, 0);',
        "whip": 'tl.fromTo("#{w}", {{ x: 1080, filter: "blur(16px)" }}, {{ x: 0, filter: "blur(0px)", duration: 0.42, ease: "power3.out" }}, 0);',
        "wipeup": 'tl.fromTo("#{w}", {{ clipPath: "inset(100% 0% 0% 0%)" }}, {{ clipPath: "inset(0% 0% 0% 0%)", duration: 0.5, ease: "power3.inOut" }}, 0);',
        "blur": 'tl.fromTo("#{w}", {{ opacity: 0, filter: "blur(14px)" }}, {{ opacity: 1, filter: "blur(0px)", duration: 0.4, ease: "power2.out" }}, 0);',
    }
    js = re.sub(r'H\.enter\("(\w+)"\);\n', "", js)
    # the 2D art now lives in the 3D stage: drop tweens whose targets are not in this overlay
    def keep_stmt(st):
        m = re.search(r'\(\s*"([#.])([\w-]+)', st)
        if not m:
            return True
        name = m.group(2)
        return (f'id="{name}"' in sc["html"]) if m.group(1) == "#" else (name in sc["html"])
    js = "\n".join(" ".join(s.strip() + ";" for s in re.split(r";\s*", line) if s.strip() and keep_stmt(s)) for line in js.split("\n"))
    if i + 1 < len(SCENES):
        js += f'// leave with the camera whip\ntl.to("#{sid}-wrap", {{ opacity: 0, filter: "blur(8px)", duration: 0.18, ease: "power2.in" }}, {round(hdur - 0.18, 3)});\n'
    if i == 0:
        js = js.replace('H.words("#s01-h1", 0, "none", 4.35);', 'tl.fromTo("#s01-h1 .mk", { scaleX: 0 }, { scaleX: 1, duration: 0.32, ease: "expo.out" }, at(4.35));')
    fname = f"{sid}-{sc['name']}.html"
    html = f"""<template>
  <style>
{BASE_CSS}
{sc['css']}
  </style>
  <div id="root" data-composition-id="{sid}" data-width="{W}" data-height="{H}">
    <div id="{sid}-wrap" class="wrap">
      {sc['html']}
    </div>
  </div>
  <script>
const SID = "{sid}";
const T0 = {hstart};
{JS_HELPERS}
{js}
window.__timelines["{sid}"] = tl;
  </script>
</template>
"""
    open(f"{P}/compositions/{fname}", "w").write(html)
    hosts.append(f'      <div id="{sid}" class="clip" data-composition-id="{sid}" data-composition-src="compositions/{fname}" '
                 f'data-start="{hstart}" data-duration="{hdur}" data-track-index="{1}" data-track-kind="graphics" '
                 f'data-width="{W}" data-height="{H}" style="z-index:{i+2}"></div>')
    for k, s in enumerate(sc["sfx"]):
        name, t = s[0], s[1]
        vol = s[2] if len(s) > 2 else 0.4
        audio.append((name, t, vol))

for i, sc in enumerate(SCENES):
    if i == 0 or sc["sid"] == "s06":
        continue
    audio.append(("whoosh" if i % 2 else "whoosh-short", round(sc["hstart"] - 0.15, 2), 0.28 if i % 2 else 0.22))
DUR = {"whoosh": 0.575, "whoosh-short": 0.575, "whoosh-cinematic": 5.544, "pop": 0.72, "sparkle": 1.802,
       "impact-bass-2": 2.592, "click-soft": 0.366, "riser": 10.032}
sfx_html = []
lanes = []  # end time per lane
for k, (name, t, vol) in enumerate(sorted(audio, key=lambda a: a[1])):
    d = DUR[name]
    lane = next((j for j, e in enumerate(lanes) if e <= t), None)
    if lane is None:
        lanes.append(0); lane = len(lanes) - 1
    lanes[lane] = t + d + 0.01
    sfx_html.append(f'      <audio id="sfx{k+1:02d}" class="clip" src="assets/sfx/{name}.mp3" data-start="{t:.2f}" data-duration="{d}" data-track-index="{4 + lane}" data-volume="{vol}"></audio>')

index = f"""<!doctype html>
<html lang="ms" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <title>SYUKUR</title>
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: 1080px; height: 1920px; overflow: hidden; background: #FFF4E0; }}
      #root {{ position: relative; width: 100%; height: 100%; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{END}" data-width="{W}" data-height="{H}">
      <div id="s00" class="clip" data-composition-id="s00" data-composition-src="compositions/s00-stage.html" data-start="0" data-duration="{END}" data-track-index="0" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index:1"></div>
{chr(10).join(hosts)}
      <audio id="voice" class="clip" src="assets/audio/voice.mp3" data-start="0" data-duration="134.46" data-track-index="2" data-volume="1"></audio>
      <audio id="bgm" class="clip" src="assets/audio/bgm.mp3" data-start="0" data-duration="135.6" data-track-index="3" data-volume="0.16" data-fade-out="3"></audio>
{chr(10).join(sfx_html)}
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
"""
open(f"{P}/index.html", "w").write(index)
stage_js = open(os.path.join(os.path.dirname(__file__), "stage.js")).read()
cuts = STARTS[1:]
blur = "".join(f'tl.to("#stage-canvas", {{ filter: "blur(10px)", duration: 0.18, ease: "power2.in" }}, {c - 0.18:.2f});\n'
               f'tl.to("#stage-canvas", {{ filter: "blur(0px)", duration: 0.32, ease: "power2.out" }}, {c:.2f});\n' for c in cuts)
stage = f"""<template>
  <style>
#root{{position:absolute;inset:0;overflow:hidden;background:#FFF4E0}}
#stage-canvas{{position:absolute;left:0;top:0;width:{W}px;height:{H}px}}
  </style>
  <div id="root" data-composition-id="s00" data-width="{W}" data-height="{H}">
    <canvas id="stage-canvas" width="{W}" height="{H}"></canvas>
  </div>
  <script src="https://cdn.jsdelivr.net/npm/three@0.149.0/build/three.min.js"></script>
  <script>
{stage_js}
// GSAP drives the 3D world: the proxy's value is film time, so any seek redraws that exact frame.
const tl = gsap.timeline({{ paused: true }});
const clock = {{ t: 0 }};
tl.set("#stage-canvas", {{ filter: "blur(0px)" }}, 0);
tl.fromTo(clock, {{ t: 0 }}, {{ t: {END}, duration: {END}, ease: "none", onUpdate: () => window.__stageRender(clock.t) }}, 0);
{blur}window.__timelines["s00"] = tl;
  </script>
</template>
"""
open(f"{P}/compositions/s00-stage.html", "w").write(stage)
print("scenes", len(SCENES), "sfx", len(audio))
