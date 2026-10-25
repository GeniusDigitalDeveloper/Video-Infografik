"""Generate the SYUKUR HyperFrames project (minimal kinetic-infographic style).

Light grey stage, heavy condensed black type with one red accent, white cards with soft
shadows, numbered pills and simple solid icons. No people. One sub-composition per scene;
times in the scene scripts are FILM times (seconds in the edited voice track) and each
scene's helpers subtract its host start (T0)."""
import os
import re
import sys

P = sys.argv[1]
OVER = 0.35
END = 135.6
W, H = 1080, 1920

INK, RED, GREY, CARD = "#141414", "#E5402A", "#8C8A86", "#FFFFFF"
STARTS = [0, 9.6, 20.75, 32.45, 39.5, 48.5, 58.0, 66.85, 74.0, 80.0, 88.05, 96.4, 104.55, 112.45, 118.05, 122.85]


# ---------------------------------------------------------------- icons (viewBox 0 0 100 100, solid)
def ic(body, size=120, col=INK):
    return f'<svg viewBox="0 0 100 100" width="{size}" height="{size}" fill="{col}">{body}</svg>'


ICON = {
    "house": '<path d="M50 12 L90 46 L80 46 L80 88 L58 88 L58 64 L42 64 L42 88 L20 88 L20 46 L10 46 Z"/>',
    "hearts": '<path d="M38 82 C10 62 8 40 22 32 C30 28 36 32 38 38 C40 32 46 28 54 32 C68 40 66 62 38 82Z"/>'
              f'<path fill="{RED}" d="M66 70 C46 56 44 40 54 34 C60 31 64 34 66 38 C68 34 72 31 78 34 C88 40 86 56 66 70Z"/>',
    "health": '<path d="M50 88 C14 64 8 40 22 26 C34 16 46 22 50 32 C54 22 66 16 78 26 C92 40 86 64 50 88Z"/>'
              '<path d="M18 50 L36 50 L42 38 L52 64 L58 50 L82 50" fill="none" stroke="#fff" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"/>',
    "bowl": '<path d="M10 50 L90 50 C88 72 72 86 50 86 C28 86 12 72 10 50Z"/><path d="M18 46 C22 30 78 30 82 46Z" fill="#9A9894"/>'
            '<path d="M38 26 C34 20 42 16 38 8 M52 26 C48 20 56 16 52 8 M66 26 C62 20 70 16 66 8" stroke="#9A9894" stroke-width="5" fill="none" stroke-linecap="round"/>',
    "eye": '<path d="M6 50 C26 20 74 20 94 50 C74 80 26 80 6 50Z"/><circle cx="50" cy="50" r="18" fill="#fff"/><circle cx="50" cy="50" r="10"/>',
    "mosque": '<path d="M26 54 C26 34 50 26 50 26 C50 26 74 34 74 54Z"/><rect x="20" y="54" width="60" height="36" rx="3"/>'
              '<rect x="82" y="34" width="9" height="56"/><path d="M80 34 L86.5 22 L93 34Z"/><rect x="48.5" y="14" width="3" height="12"/>'
              '<path d="M43 90 L43 74 C43 66 57 66 57 74 L57 90Z" fill="#fff"/>',
    "gift": '<rect x="14" y="40" width="72" height="18" rx="3"/><rect x="20" y="58" width="60" height="32" rx="3"/>'
            f'<rect x="45" y="40" width="10" height="50" fill="{RED}"/><path d="M50 40 C34 20 22 32 34 40Z M50 40 C66 20 78 32 66 40Z" fill="{RED}"/>',
    "globe": '<circle cx="50" cy="50" r="40"/><g fill="none" stroke="#fff" stroke-width="4"><ellipse cx="50" cy="50" rx="17" ry="40"/>'
             '<path d="M10 50 L90 50 M16 30 L84 30 M16 70 L84 70"/></g>',
    "scale": '<rect x="47" y="18" width="6" height="64"/><rect x="30" y="82" width="40" height="8" rx="3"/><rect x="12" y="24" width="76" height="6" rx="3"/>'
             '<path d="M8 56 L20 30 L32 56Z M68 56 L80 30 L92 56Z" fill="none" stroke="#141414" stroke-width="3"/>'
             f'<path d="M6 56 C10 68 30 68 34 56Z"/><path d="M66 56 C70 68 90 68 94 56Z" fill="{RED}"/>',
    "weight": '<path d="M34 34 C34 16 66 16 66 34" fill="none" stroke="#141414" stroke-width="9"/><path d="M22 40 L78 40 L88 88 L12 88Z"/>'
              '<text x="50" y="76" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="24" fill="#fff">UJIAN</text>',
    "hourglass": '<rect x="20" y="8" width="60" height="8" rx="3"/><rect x="20" y="84" width="60" height="8" rx="3"/>'
                 '<path d="M26 16 L74 16 C74 36 56 44 56 50 C56 56 74 64 74 84 L26 84 C26 64 44 56 44 50 C44 44 26 36 26 16Z" fill="none" stroke="#141414" stroke-width="5"/>'
                 f'<path d="M34 24 L66 24 C64 34 54 40 50 44 C46 40 36 34 34 24Z M34 80 C38 70 46 66 50 64 C54 66 62 70 66 80Z" fill="{RED}"/>',
    "check": f'<circle cx="50" cy="50" r="42" fill="{RED}"/><path d="M30 52 L44 66 L72 36" fill="none" stroke="#fff" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>',
    "warn": f'<path d="M50 8 L94 88 L6 88Z" fill="{RED}"/><rect x="45" y="36" width="10" height="30" rx="4" fill="#fff"/><circle cx="50" cy="76" r="6" fill="#fff"/>',
    "moon": '<path d="M62 12 C36 14 20 34 20 54 C20 76 38 92 60 92 C72 92 82 86 88 78 C80 82 72 84 64 82 C46 78 36 62 38 44 C40 28 50 16 62 12Z"/>'
            f'<path fill="{RED}" d="M74 26 L77 35 L86 35 L79 40 L82 49 L74 44 L66 49 L69 40 L62 35 L71 35Z"/>',
    "up": f'<circle cx="50" cy="50" r="44" fill="{RED}"/><path d="M50 24 L74 50 L58 50 L58 76 L42 76 L42 50 L26 50Z" fill="#fff"/>',
    "down": '<circle cx="50" cy="50" r="44"/><path d="M50 76 L74 50 L58 50 L58 24 L42 24 L42 50 L26 50Z" fill="#E5402A"/>',
    "calendar": '<rect x="12" y="18" width="76" height="70" rx="8"/><rect x="12" y="18" width="76" height="20" rx="8" fill="#E5402A"/>'
                '<rect x="26" y="8" width="8" height="18" rx="3"/><rect x="66" y="8" width="8" height="18" rx="3"/>'
                '<g fill="#fff"><rect x="22" y="46" width="12" height="10"/><rect x="44" y="46" width="12" height="10"/><rect x="66" y="46" width="12" height="10"/><rect x="22" y="64" width="12" height="10"/><rect x="44" y="64" width="12" height="10"/></g>',
    "door": f'<path d="M18 92 L18 44 C18 20 82 20 82 44 L82 92Z" fill="{RED}"/><path d="M28 92 L28 46 C28 30 72 30 72 46 L72 92Z" fill="#FFE2B8"/>'
            '<path d="M50 30 L50 92" stroke="#E5402A" stroke-width="3"/>',
    "car": '<path d="M8 66 L8 52 L22 48 L32 32 L66 32 L78 48 L92 52 L92 66Z"/><path d="M36 38 L48 38 L48 48 L28 48Z M54 38 L64 38 L72 48 L54 48Z" fill="#fff"/>'
           '<circle cx="28" cy="68" r="10" fill="#fff"/><circle cx="28" cy="68" r="6"/><circle cx="72" cy="68" r="10" fill="#fff"/><circle cx="72" cy="68" r="6"/>',
    "coins": f'<ellipse cx="50" cy="78" rx="34" ry="10"/><rect x="16" y="56" width="68" height="22"/><ellipse cx="50" cy="56" rx="34" ry="10" fill="{RED}"/>'
             '<rect x="16" y="34" width="68" height="22"/><ellipse cx="50" cy="34" rx="34" ry="10" fill="#9A9894"/>',
    "book": '<path d="M50 24 C40 16 22 14 8 18 L8 82 C22 78 40 80 50 88Z"/><path d="M50 24 C60 16 78 14 92 18 L92 82 C78 78 60 80 50 88Z"/>'
            '<path d="M50 24 L50 88" stroke="#fff" stroke-width="3"/><path d="M16 30 C26 28 36 30 42 34 M16 42 C26 40 36 42 42 46 M58 34 C64 30 74 28 84 30 M58 46 C64 42 74 40 84 42" stroke="#fff" stroke-width="3" fill="none"/>',
}


# ---------------------------------------------------------------- html blocks
def line(lid, text, y, size=120, color=INK, font="d", cls=""):
    fam = "var(--fd)" if font == "d" else "var(--fs)"
    return (f'<div class="row" style="top:{y}px"><span id="{lid}" class="ln {cls}" '
            f'style="font-family:{fam};font-size:{size}px;color:{color}">{text}</span></div>')


def words(lid, text, y, size=120, color=INK, font="d", cls=""):
    """A line split into words for per-word entrances; *word* takes the red accent."""
    fam = "var(--fd)" if font == "d" else "var(--fs)"
    out = []
    for tok in re.findall(r"\*[^*]+\*|\S+", text):
        if tok.startswith("*"):
            out.append(f'<span class="w" style="color:{RED}">{tok.strip("*")}</span>')
        else:
            out.append(f'<span class="w">{tok}</span>')
    return (f'<div class="row" style="top:{y}px"><span id="{lid}" class="ln {cls}" '
            f'style="font-family:{fam};font-size:{size}px;color:{color}">{" ".join(out)}</span></div>')


def pill(pid, text, y, dark=True, num=None, x=None, size=40):
    n = f'<i class="num">{num}</i>' if num else ""
    cls = "pill dark" if dark else "pill"
    if x is None:
        return f'<div class="row" style="top:{y}px"><span id="{pid}" class="{cls}" style="font-size:{size}px">{n}{text}</span></div>'
    return f'<span id="{pid}" class="{cls}" style="position:absolute;left:{x}px;top:{y}px;font-size:{size}px">{n}{text}</span>'


def card(cid, x, y, w, h, inner="", dark=False, extra=""):
    bg = INK if dark else CARD
    return f'<div id="{cid}" class="card" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:{bg};{extra}">{inner}</div>'


def icard(cid, name, cx, cy, size=260, label=None, icon_scale=0.55, dark=False):
    lab = f'<span class="lab">{label}</span>' if label else ""
    col = "#FFFFFF" if dark else INK
    return card(cid, cx - size // 2, cy - size // 2, size, size + (50 if label else 0),
                f'<div class="ic">{ic(ICON[name], int(size * icon_scale), col)}</div>{lab}', dark=dark,
                extra="display:flex;flex-direction:column;align-items:center;justify-content:center")


BASE_CSS = """
#root{position:absolute;inset:0;overflow:hidden;--fd:'Oswald',sans-serif;--fs:'Montserrat',sans-serif}
.wrap{position:absolute;inset:0;overflow:hidden}
.stage{position:absolute;inset:0;transform:translateY(100px)}
.bgfill{position:absolute;inset:0;background:radial-gradient(ellipse 85% 60% at 50% 42%,#FAF9F7 0%,#EFEEEB 55%,#E2E0DC 100%)}
.row{position:absolute;left:0;width:1080px;text-align:center}
.ln{display:inline-block;font-weight:700;text-transform:uppercase;line-height:1.0;letter-spacing:0.005em;white-space:nowrap}
.ln .w{display:inline-block}
.sm{font-weight:800!important;letter-spacing:0.02em}
.pill{display:inline-flex;align-items:center;gap:14px;padding:14px 30px;border-radius:999px;background:#FFFFFF;color:#141414;font-family:var(--fs);font-weight:800;text-transform:uppercase;letter-spacing:0.03em;white-space:nowrap;box-shadow:0 10px 26px rgba(0,0,0,0.10)}
.pill.dark{background:#141414;color:#FFFFFF}
.pill .num{display:inline-flex;align-items:center;justify-content:center;width:1.25em;height:1.25em;border-radius:50%;background:#E5402A;color:#fff;font-style:normal;font-size:0.8em}
.card{position:absolute;border-radius:40px;box-shadow:0 26px 60px rgba(0,0,0,0.10),0 4px 12px rgba(0,0,0,0.05)}
.card .lab{font-family:var(--fs);font-weight:800;font-size:34px;text-transform:uppercase;letter-spacing:0.03em;color:#141414;margin-top:8px}
.card .ic{display:flex}
.bar{position:absolute;height:34px;border-radius:17px;transform-origin:0 50%}
.cap{position:absolute;font-family:var(--fs);font-weight:800;text-transform:uppercase;letter-spacing:0.03em;color:#141414}
"""

JS_HELPERS = """
const tl = gsap.timeline({ paused: true });
const at = (t) => Math.max(0, t - T0);
const H = {
  // headline entrances: per-word blur-in, per-word rise, whole-line blur, punch-in
  words(sel, t, mode = "blur") {
    const w = sel + " .w";
    if (mode === "rise") tl.fromTo(w, { opacity: 0, y: 60 }, { opacity: 1, y: 0, duration: 0.5, ease: "expo.out", stagger: 0.08 }, at(t));
    else tl.fromTo(w, { opacity: 0, filter: "blur(10px)" }, { opacity: 1, filter: "blur(0px)", duration: 0.16, ease: "power1.out", stagger: 0.07 }, at(t));
  },
  line(sel, t) { tl.fromTo(sel, { opacity: 0, filter: "blur(12px)", scale: 1.06 }, { opacity: 1, filter: "blur(0px)", scale: 1, duration: 0.24, ease: "power2.out" }, at(t)); },
  punch(sel, t) { tl.fromTo(sel, { opacity: 0, scale: 1.8, filter: "blur(14px)" }, { opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.42, ease: "expo.out" }, at(t)); },
  card(sel, t, d = 0.75) { tl.fromTo(sel, { opacity: 0, y: 140, rotationX: 38, transformPerspective: 1400, filter: "blur(8px)" }, { opacity: 1, y: 0, rotationX: 0, filter: "blur(0px)", duration: d, ease: "expo.out" }, at(t)); },
  rise(sel, t, d = 0.6) { tl.fromTo(sel, { opacity: 0, y: 80 }, { opacity: 1, y: 0, duration: d, ease: "expo.out" }, at(t)); },
  pop(sel, t, d = 0.5) { tl.fromTo(sel, { opacity: 0, scale: 0.4 }, { opacity: 1, scale: 1, duration: d, ease: "back.out(1.6)" }, at(t)); },
  slide(sel, t, dx = -120) { tl.fromTo(sel, { opacity: 0, x: dx }, { opacity: 1, x: 0, duration: 0.5, ease: "expo.out" }, at(t)); },
  out(sel, t) { tl.to(sel, { opacity: 0, filter: "blur(10px)", duration: 0.2, ease: "power2.in" }, at(t)); },
  dim(sel, t, to = 0.22) { tl.to(sel, { opacity: to, filter: "blur(5px)", duration: 0.35, ease: "power2.out" }, at(t)); },
  growX(sel, t, to = 1, d = 0.7) { tl.fromTo(sel, { scaleX: 0 }, { scaleX: to, duration: d, ease: "expo.out" }, at(t)); },
  growY(sel, t, d = 0.6) { tl.fromTo(sel, { scaleY: 0 }, { scaleY: 1, duration: d, ease: "expo.out" }, at(t)); },
  bump(sel, t) { tl.fromTo(sel, { scale: 1.18 }, { scale: 1, duration: 0.5, ease: "elastic.out(1, 0.45)", immediateRender: false }, at(t)); },
  shake(sel, t) { tl.fromTo(sel, { x: -16 }, { x: 0, duration: 0.55, ease: "elastic.out(1, 0.3)", immediateRender: false }, at(t)); },
  stamp(sel, t) { tl.fromTo(sel, { opacity: 0, scale: 2.2, rotation: -14 }, { opacity: 1, scale: 1, rotation: -6, duration: 0.3, ease: "power4.out" }, at(t)); },
  count(sel, t, from, to, d, fmt) { const o = { v: from }; const el = document.querySelector(sel); tl.fromTo(o, { v: from }, { v: to, duration: d, ease: "power2.out", onUpdate: () => { el.textContent = fmt(Math.round(o.v)); } }, at(t)); },
  spin(sel, t0, t1, deg) { tl.fromTo(sel, { rotation: 0 }, { rotation: deg, duration: t1 - t0, ease: "none" }, at(t0)); },
  floaty(sel, t0, t1, amp = 10, per = 2.4) { const n = Math.max(1, Math.floor((t1 - t0) / per)); tl.to(sel, { y: -amp, duration: per / 2, ease: "sine.inOut", yoyo: true, repeat: n * 2 - 1 }, at(t0)); },
};
"""

SCENES = []


def scene(name, html, js, sfx, enter="blur", css=""):
    SCENES.append(dict(name=name, html=html, js=js, sfx=sfx, enter=enter, css=css))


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
""", sfx=[("click-soft", 0.22, 0.45), ("pop", 4.42, 0.4), ("whoosh-short", 5.95, 0.2), ("click-soft", 6.42, 0.5), ("pop", 7.02, 0.4)])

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
""", sfx=[("pop", 12.12, 0.4), ("pop", 12.92, 0.35), ("pop", 14.12, 0.4), ("pop", 15.02, 0.35), ("whoosh-short", 18.2, 0.22), ("pop", 20.27, 0.4)])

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
""", sfx=[("click-soft", 22.12, 0.5), ("whoosh-short", 24.3, 0.18), ("pop", 25.32, 0.35), ("pop", 26.47, 0.45), ("whoosh", 26.62, 0.25)])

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
""", sfx=[("click-soft", 36.42, 0.5), ("click-soft", 36.97, 0.5), ("click-soft", 37.52, 0.5), ("click-soft", 38.22, 0.5), ("pop", 38.87, 0.45)])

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
""", sfx=[("pop", 43.62, 0.4), ("pop", 45.92, 0.35), ("click-soft", 46.22, 0.5), ("pop", 47.12, 0.35), ("click-soft", 47.47, 0.5)])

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
""", sfx=[("whoosh-cinematic", 46.0, 0.2), ("click-soft", 48.72, 0.45), ("sparkle", 52.42, 0.3)])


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
""", sfx=[("click-soft", 58.07, 0.45), ("pop", 60.42, 0.4), ("pop", 64.22, 0.35)])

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
""", sfx=[("pop", 67.62, 0.35), ("pop", 71.02, 0.4), ("click-soft", 72.42, 0.5), ("click-soft", 72.87, 0.5)])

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
           extra=CENTER) +
      pill("s09-p", "Kita kena syukur", 1060, dark=True, size=42),
      enter="blur",
      css=".grid{display:grid;grid-template-columns:repeat(5,200px);gap:44px;padding:40px}"
          ".tile{width:200px;height:200px;border-radius:36px;background:#fff;display:flex;align-items:center;justify-content:center;box-shadow:0 18px 40px rgba(0,0,0,0.10)}",
      js="""
tl.fromTo("#s09-grid .tile", { opacity: 0, scale: 0.6 }, { opacity: 1, scale: 1, duration: 0.4, ease: "back.out(1.6)", stagger: 0.05 }, at(74.1));
tl.fromTo("#s09-grid", { y: 0 }, { y: -260, duration: 6.6, ease: "none" }, at(74.0));
H.line("#s09-k", 74.0);
H.card("#s09-card", 76.5); H.punch("#s09-big", 76.75); H.pop("#s09-saja", 77.55, 0.4);
H.pop("#s09-p", 78.35, 0.45);
""", sfx=[("sparkle", 76.77, 0.4), ("pop", 77.57, 0.4), ("click-soft", 78.37, 0.5)])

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
H.count("#s10-n", 81.4, 0, 3, 3.3, (v) => "+" + v);
H.bump("#s10-n", 84.75);
H.words("#s10-sub", 85.8);
""", sfx=[("pop", 81.42, 0.35), ("pop", 82.62, 0.35), ("pop", 83.47, 0.35), ("sparkle", 84.62, 0.35)])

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
""", sfx=[("impact-bass-2", 86.8, 0.28), ("pop", 88.42, 0.35), ("whoosh", 92.3, 0.3), ("click-soft", 93.62, 0.5)])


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
""", sfx=[("pop", 98.62, 0.35), ("impact-bass-2", 100.1, 0.16)])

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
""", sfx=[("pop", 104.82, 0.4), ("sparkle", 105.07, 0.3), ("pop", 108.52, 0.35), ("whoosh-short", 111.4, 0.18), ("pop", 111.97, 0.4)])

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
""", sfx=[("click-soft", 114.42, 0.5), ("click-soft", 115.62, 0.5), ("sparkle", 116.78, 0.35)])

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
""", sfx=[("pop", 118.32, 0.35), ("pop", 118.82, 0.4)])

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
""", sfx=[("pop", 123.32, 0.35), ("pop", 127.32, 0.3), ("sparkle", 131.07, 0.45), ("click-soft", 133.42, 0.5)])


# ---------------------------------------------------------------- write files
ENTER_JS = {
    "blur": 'tl.fromTo("#{w}", {{ opacity: 0, filter: "blur(16px)" }}, {{ opacity: 1, filter: "blur(0px)", duration: 0.38, ease: "power2.out" }}, 0);',
    "zoom": 'tl.fromTo("#{w}", {{ opacity: 0, scale: 1.12, filter: "blur(14px)" }}, {{ opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.42, ease: "expo.out" }}, 0);',
    "rise": 'tl.fromTo("#{w}", {{ opacity: 0, y: 160, filter: "blur(12px)" }}, {{ opacity: 1, y: 0, filter: "blur(0px)", duration: 0.45, ease: "expo.out" }}, 0);',
}
os.makedirs(f"{P}/compositions", exist_ok=True)
for f in os.listdir(f"{P}/compositions"):
    if re.match(r"s\d\d-.*\.html$", f):
        os.remove(f"{P}/compositions/{f}")
hosts, audio = [], []
for i, sc in enumerate(SCENES):
    sid = f"s{i+1:02d}"
    hstart = 0 if i == 0 else round(STARTS[i] - OVER, 3)
    nxt = STARTS[i + 1] + 0.2 if i + 1 < len(SCENES) else END
    hdur = round(nxt - hstart, 3)
    sc["sid"], sc["hstart"] = sid, hstart
    enter = "" if i == 0 else "// scene entrance\n" + ENTER_JS[sc["enter"]].format(w=sid + "-wrap") + "\n"
    fname = f"{sid}-{sc['name']}.html"
    html = f"""<template>
  <style>
{BASE_CSS}
{sc['css']}
  </style>
  <div id="root" data-composition-id="{sid}" data-width="{W}" data-height="{H}">
    <div id="{sid}-wrap" class="wrap">
      <div class="bgfill"></div>
      <div class="stage">{sc['html']}</div>
    </div>
  </div>
  <script>
const T0 = {hstart};
{JS_HELPERS}
{enter}{sc['js'].strip()}
window.__timelines["{sid}"] = tl;
  </script>
</template>
"""
    open(f"{P}/compositions/{fname}", "w").write(html)
    hosts.append(f'      <div id="{sid}" class="clip" data-composition-id="{sid}" data-composition-src="compositions/{fname}" '
                 f'data-start="{hstart}" data-duration="{hdur}" data-track-index="1" data-track-kind="graphics" '
                 f'data-width="{W}" data-height="{H}" style="z-index:{i+1}"></div>')
    for s in sc["sfx"]:
        audio.append((s[0], s[1], s[2] if len(s) > 2 else 0.4))

for i, sc in enumerate(SCENES):
    if i == 0 or sc["sid"] == "s06":
        continue
    audio.append(("whoosh" if i % 2 else "whoosh-short", round(sc["hstart"] + 0.02, 2), 0.26 if i % 2 else 0.2))

DUR = {"whoosh": 0.575, "whoosh-short": 0.575, "whoosh-cinematic": 5.544, "pop": 0.72, "sparkle": 1.802,
       "impact-bass-2": 2.592, "click-soft": 0.366, "riser": 10.032}
sfx_html, lanes = [], []
for k, (name, t, vol) in enumerate(sorted(audio, key=lambda a: a[1])):
    d = DUR[name]
    lane = next((j for j, e in enumerate(lanes) if e <= t), None)
    if lane is None:
        lanes.append(0)
        lane = len(lanes) - 1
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
      html, body {{ margin: 0; width: 1080px; height: 1920px; overflow: hidden; background: #EFEEEB; }}
      #root {{ position: relative; width: 100%; height: 100%; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{END}" data-width="{W}" data-height="{H}">
{chr(10).join(hosts)}
      <audio id="voice" class="clip" src="assets/audio/voice.mp3" data-start="0" data-duration="134.46" data-track-index="2" data-volume="1"></audio>
      <audio id="bgm" class="clip" src="assets/audio/bgm.mp3" data-start="0" data-duration="{END}" data-track-index="3" data-volume="0.16" data-fade-out="3"></audio>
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
print("scenes", len(SCENES), "sfx", len(audio))
