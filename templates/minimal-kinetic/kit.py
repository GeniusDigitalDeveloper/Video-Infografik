"""HyperFrames kit for the "minimal-kinetic" infographic style (see STYLE.md).

Light grey stage, heavy condensed black type with one red accent, white cards with soft
shadows, numbered pills and simple solid icons. No people.

A film script imports this module, declares its scenes with Film.scene(...) using FILM
times (seconds in the voice track as written), then calls Film.write(project_dir). If parts
of the voice are cut after the scenes were timed (fillers, repeats), pass those cuts and
every time is remapped onto the edited voice, in Python (hosts, SFX) and in the scene JS."""
import os
import re

W, H = 1080, 1920
OVER = 0.35  # scenes overlap so each entrance plays over the previous frame
INK, RED, GREY, CARD = "#141414", "#E5402A", "#8C8A86", "#FFFFFF"
CENTER = "display:flex;flex-direction:column;align-items:center;justify-content:center"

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
    # finance (first used in public-gold/)
    "goldbar": '<path d="M8 82 L22 50 L56 50 L70 82Z"/><path d="M30 50 L44 18 L78 18 L92 50Z" fill="#E5402A"/>'
               '<path d="M27 56 L50 56 M35 26 L72 26" stroke="#fff" stroke-width="4" stroke-linecap="round" opacity=".55"/>',
    "wallet": '<rect x="8" y="24" width="84" height="64" rx="10"/><path d="M16 24 L66 8 L72 24Z" fill="#9A9894"/>'
              '<rect x="60" y="44" width="34" height="24" rx="6" fill="#E5402A"/><circle cx="72" cy="56" r="5" fill="#fff"/>',
    "piggy": '<ellipse cx="48" cy="56" rx="36" ry="28"/><circle cx="84" cy="54" r="10"/><rect x="24" y="74" width="12" height="16" rx="3"/>'
             '<rect x="58" y="74" width="12" height="16" rx="3"/><path d="M30 32 L36 16 L46 30Z"/><circle cx="62" cy="46" r="4" fill="#fff"/>'
             '<rect x="38" y="22" width="22" height="7" rx="3" fill="#E5402A"/><circle cx="49" cy="10" r="8" fill="#E5402A"/>',
    "repeat": '<path d="M22 46 C22 28 36 18 52 18 L66 18 L66 6 L88 26 L66 46 L66 34 L52 34 C44 34 38 40 38 46Z"/>'
              '<path d="M78 54 C78 72 64 82 48 82 L34 82 L34 94 L12 74 L34 54 L34 66 L48 66 C56 66 62 60 62 54Z" fill="#E5402A"/>',
    "chat": '<path d="M12 16 L88 16 C92 16 94 18 94 22 L94 64 C94 68 92 70 88 70 L40 70 L20 88 L22 70 L12 70 C8 70 6 68 6 64 L6 22 C6 18 8 16 12 16Z"/>'
            '<circle cx="30" cy="43" r="6" fill="#fff"/><circle cx="50" cy="43" r="6" fill="#fff"/><circle cx="70" cy="43" r="6" fill="#E5402A"/>',
    "target": '<circle cx="50" cy="50" r="42"/><circle cx="50" cy="50" r="30" fill="#fff"/><circle cx="50" cy="50" r="19"/>'
              '<circle cx="50" cy="50" r="8" fill="#E5402A"/>',
    "plan": '<rect x="16" y="12" width="68" height="82" rx="8"/><rect x="34" y="6" width="32" height="14" rx="5" fill="#E5402A"/>'
            '<g stroke="#fff" stroke-width="6" stroke-linecap="round"><path d="M30 40 L38 48 L52 32"/><path d="M58 42 L72 42"/>'
            '<path d="M30 66 L38 74 L52 58"/><path d="M58 68 L72 68"/></g>',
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
const CUTS = __CUTS__;
const rm = (t) => CUTS.reduce((o, [a, b]) => (t >= b ? o - (b - a) : t > a ? o - (t - a) : o), t);
const at = (t) => Math.max(0, rm(t) - T0);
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
  count(sel, t, from, to, d, fmt) { const o = { v: from }; const el = document.querySelector(sel); tl.fromTo(o, { v: from }, { v: to, duration: d, ease: "power2.out", immediateRender: false, onUpdate: () => { el.textContent = fmt(Math.round(o.v)); } }, at(t)); },
  spin(sel, t0, t1, deg) { tl.fromTo(sel, { rotation: 0 }, { rotation: deg, duration: t1 - t0, ease: "none" }, at(t0)); },
  floaty(sel, t0, t1, amp = 10, per = 2.4) { const n = Math.max(1, Math.floor((t1 - t0) / per)); tl.to(sel, { y: -amp, duration: per / 2, ease: "sine.inOut", yoyo: true, repeat: n * 2 - 1 }, at(t0)); },
};
"""


ENTER_JS = {
    "blur": 'tl.fromTo("#{w}", {{ opacity: 0, filter: "blur(16px)" }}, {{ opacity: 1, filter: "blur(0px)", duration: 0.38, ease: "power2.out" }}, 0);',
    "zoom": 'tl.fromTo("#{w}", {{ opacity: 0, scale: 1.12, filter: "blur(14px)" }}, {{ opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.42, ease: "expo.out" }}, 0);',
    "rise": 'tl.fromTo("#{w}", {{ opacity: 0, y: 160, filter: "blur(12px)" }}, {{ opacity: 1, y: 0, filter: "blur(0px)", duration: 0.45, ease: "expo.out" }}, 0);',
}

# SFX library (files copied from the hyperframes media-use bundle into assets/sfx/).
# Grammar: whoosh = text/card enters, pop = main point lands, click-soft = tick while a number
# counts up, riser = build into one big reveal (start it RISER_LEAD s before the reveal).
SFX_DUR = {"whoosh": 0.575, "whoosh-short": 0.575, "pop": 0.72, "click-soft": 0.366, "riser": 3.4}
RISER_LEAD = 3.2


def TICKS(t0, d, top, step, vol=0.3):
    """One soft tick each time a power2.out counter from 0 to `top` over `d` s passes a multiple of `step`."""
    out = []
    for v in range(step, top + 1, step):
        x = 1 - (1 - (v - 0.5) / top) ** 0.5
        out.append(("click-soft", round(t0 + d * x, 2), vol))
    return out


def RISER(reveal_t, vol=0.16):
    return ("riser", round(reveal_t - RISER_LEAD, 2), vol)


class Film:
    def __init__(self, title, starts, end, voice_dur, cuts=(), bgm_volume=0.14, no_cut_whoosh=()):
        """starts: scene start times (film time, as written); end: film end (as written);
        voice_dur: length of assets/audio/voice.mp3; cuts: [(a, b)] removed from the voice
        after timing, in the as-written timeline; no_cut_whoosh: scene ids without a cut whoosh."""
        self.title, self.cuts = title, [tuple(c) for c in cuts]
        self.starts_written = list(starts)
        self.starts = [self.rm(t) for t in starts]
        self.end, self.voice_dur, self.bgm_volume = self.rm(end), voice_dur, bgm_volume
        self.no_cut_whoosh = set(no_cut_whoosh)
        self.scenes = []

    def rm(self, t):
        out = t
        for a, b in self.cuts:
            if t >= b:
                out -= b - a
            elif t > a:
                out -= t - a
        return round(out, 3)

    def scene(self, name, html, js, sfx, enter="blur", css=""):
        self.scenes.append(dict(name=name, html=html, js=js, sfx=sfx, enter=enter, css=css))

    def write(self, P):
        os.makedirs(f"{P}/compositions", exist_ok=True)
        for f in os.listdir(f"{P}/compositions"):
            if re.match(r"s\d\d-.*\.html$", f):
                os.remove(f"{P}/compositions/{f}")
        hosts, audio = [], []
        for i, sc in enumerate(self.scenes):
            sid = f"s{i+1:02d}"
            hstart = 0 if i == 0 else round(self.starts[i] - OVER, 3)
            nxt = self.starts[i + 1] + 0.2 if i + 1 < len(self.scenes) else self.end
            hdur = round(nxt - hstart, 3)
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
{JS_HELPERS.replace("__CUTS__", str([list(c) for c in self.cuts]))}
{enter}{sc['js'].strip()}
window.__timelines["{sid}"] = tl;
  </script>
</template>
"""
            open(f"{P}/compositions/{fname}", "w").write(html)
            hosts.append(f'      <div id="{sid}" class="clip" data-composition-id="{sid}" data-composition-src="compositions/{fname}" '
                         f'data-start="{hstart}" data-duration="{hdur}" data-track-index="1" data-track-kind="graphics" '
                         f'data-width="{W}" data-height="{H}" style="z-index:{i+1}"></div>')
            audio += [(s[0], s[1], s[2] if len(s) > 2 else 0.4) for s in sc["sfx"]]
            if i and sid not in self.no_cut_whoosh:
                audio.append(("whoosh" if i % 2 else "whoosh-short", round(self.starts_written[i] - 0.33, 2), 0.18 if i % 2 else 0.14))

        sfx_html, lanes = [], []
        for k, (name, t, vol) in enumerate(sorted(((n, self.rm(t), v) for n, t, v in audio), key=lambda a: a[1])):
            d = SFX_DUR[name]
            lane = next((j for j, e in enumerate(lanes) if e <= t), None)
            if lane is None:
                lanes.append(0)
                lane = len(lanes) - 1
            lanes[lane] = t + d + 0.01
            fade = ' data-fade-out="0.2"' if name == "riser" else ""
            sfx_html.append(f'      <audio id="sfx{k+1:02d}" class="clip" src="assets/sfx/{name}.mp3" data-start="{t:.2f}" data-duration="{d}" data-track-index="{4 + lane}" data-volume="{vol}"{fade}></audio>')

        index = f"""<!doctype html>
<html lang="ms" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <title>{self.title}</title>
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: 1080px; height: 1920px; overflow: hidden; background: #EFEEEB; }}
      #root {{ position: relative; width: 100%; height: 100%; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{self.end}" data-width="{W}" data-height="{H}">
{chr(10).join(hosts)}
      <audio id="voice" class="clip" src="assets/audio/voice.mp3" data-start="0" data-duration="{self.voice_dur}" data-track-index="2" data-volume="1"></audio>
      <audio id="bgm" class="clip" src="assets/audio/bgm.mp3" data-start="0" data-duration="{self.end}" data-track-index="3" data-volume="{self.bgm_volume}" data-fade-out="3"></audio>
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
        return len(self.scenes), len(audio)
