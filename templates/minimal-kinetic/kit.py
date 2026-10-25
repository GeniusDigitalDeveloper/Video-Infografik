"""HyperFrames kit for the "minimal-kinetic" infographic style (see STYLE.md).

Heavy condensed uppercase type with one accent colour, rounded cards with soft shadows,
numbered pills and simple solid icons. No people.

COLOUR IS NOT FIXED. Every colour goes through a theme (CSS variables), and the film picks
the theme that fits its topic: Film(..., theme="gold") for gold/savings/finance, "emerald" for
calm religious talks, "ember" for warnings/punishment/hell, "ocean" for tech/health/knowledge,
"classic" (light grey + red) for general talks; a dict of tokens makes a custom palette. A scene
can override the film theme: scene(..., theme="ember"). Gold objects (ingots, coins) are always
drawn in real gold tones whatever the theme.

A film script imports this module, declares its scenes with Film.scene(...) using FILM
times (seconds in the voice track as written), then calls Film.write(project_dir). If parts
of the voice are cut after the scenes were timed (fillers, repeats), pass those cuts and
every time is remapped onto the edited voice, in Python (hosts, SFX) and in the scene JS."""
import os
import re

W, H = 1080, 1920
OVER = 0.35  # scenes overlap so each entrance plays over the previous frame
CENTER = "display:flex;flex-direction:column;align-items:center;justify-content:center"

# ---------------------------------------------------------------- colour themes
# Tokens: stage1-3 radial stage, ink main text/icons, acc the one accent (hero words, numbers),
# acc2 second accent, hot alert red (wrong, cross-outs, danger), mut kicker/sub lines, card / card2
# (emphasis card) and on2 (text on card2), cut icon cut-outs (= card), track bar track, soft cell
# fill, line chart base, tone2 icon second tone, pill/pills (+num) pill colours, shadow card
# shadow, grad optional gradient fill for accent text ("none" = flat accent).
_LIGHT_SHADOW = "0 26px 60px rgba(0,0,0,0.10),0 4px 12px rgba(0,0,0,0.05)"
THEMES = {
    # general talks: light grey stage, black type, red accent (first used: syukur/)
    "classic": dict(stage1="#FAF9F7", stage2="#EFEEEB", stage3="#E2E0DC", ink="#141414", acc="#E5402A", acc2="#141414",
                    hot="#E5402A", mut="#8C8A86", card="#FFFFFF", cut="#FFFFFF", card2="#141414", on2="#FFFFFF",
                    track="#ECEBE8", soft="#F3F2EF", line="#E2E0DC", tone2="#9A9894",
                    pill_bg="#FFFFFF", pill_fg="#141414", pills_bg="#141414", pills_fg="#FFFFFF",
                    num_bg="#E5402A", num_fg="#FFFFFF", nums_bg="#E5402A", nums_fg="#FFFFFF",
                    shadow=_LIGHT_SHADOW, grad="none"),
    # gold, savings, investment, luxury: warm black stage, ivory type, gold accent (first used: public-gold/)
    "gold": dict(stage1="#2E261A", stage2="#17130D", stage3="#0B0907", ink="#FFF6E0", acc="#F2C14E", acc2="#C99A3A",
                 hot="#E8503A", mut="#A8987A", card="#211B13", cut="#211B13", card2="#F2C14E", on2="#17130D",
                 track="#3A3122", soft="#2C251A", line="#3A3122", tone2="#7A6A4E",
                 pill_bg="#2C251A", pill_fg="#FFF6E0", pills_bg="#F2C14E", pills_fg="#17130D",
                 num_bg="#F2C14E", num_fg="#17130D", nums_bg="#17130D", nums_fg="#F2C14E",
                 shadow="0 30px 70px rgba(0,0,0,0.55),0 4px 14px rgba(0,0,0,0.35),inset 0 0 0 2px rgba(242,193,78,0.20)",
                 grad="linear-gradient(180deg,#FFEBB0 0%,#F6CB55 46%,#C98F26 100%)"),
    # calm religious / spiritual: ivory stage, deep green type, emerald accent, soft gold second accent
    "emerald": dict(stage1="#FBF8F0", stage2="#F2EDE0", stage3="#E3DBC8", ink="#0F3B2E", acc="#0E7A55", acc2="#B8862B",
                    hot="#C2412D", mut="#7E8A80", card="#FFFFFF", cut="#FFFFFF", card2="#0F3B2E", on2="#FFF8E6",
                    track="#E8E2D2", soft="#F1ECDF", line="#E3DBC8", tone2="#A9B3A8",
                    pill_bg="#FFFFFF", pill_fg="#0F3B2E", pills_bg="#0F3B2E", pills_fg="#FFF8E6",
                    num_bg="#B8862B", num_fg="#FFFFFF", nums_bg="#B8862B", nums_fg="#FFFFFF",
                    shadow=_LIGHT_SHADOW, grad="none"),
    # warning, punishment, hell, danger: charcoal-red stage, fiery red/orange accent
    "ember": dict(stage1="#2B1512", stage2="#160B09", stage3="#0A0505", ink="#FFF1EA", acc="#FF4A2E", acc2="#FF9A3C",
                  hot="#FF4A2E", mut="#B08A80", card="#24130F", cut="#24130F", card2="#FF4A2E", on2="#1A0A07",
                  track="#3D201A", soft="#2E1813", line="#3D201A", tone2="#7A4A40",
                  pill_bg="#2E1813", pill_fg="#FFF1EA", pills_bg="#FF4A2E", pills_fg="#1A0A07",
                  num_bg="#FF4A2E", num_fg="#1A0A07", nums_bg="#1A0A07", nums_fg="#FF4A2E",
                  shadow="0 30px 70px rgba(0,0,0,0.55),0 4px 14px rgba(0,0,0,0.35),inset 0 0 0 2px rgba(255,74,46,0.22)",
                  grad="linear-gradient(180deg,#FFC27A 0%,#FF6A3D 50%,#D12A1A 100%)"),
    # tech, health, knowledge, trust: cool light stage, navy type, blue accent, teal second accent
    "ocean": dict(stage1="#F7FAFD", stage2="#EAF1F8", stage3="#D9E4EF", ink="#0F1E33", acc="#1E6BFF", acc2="#14B8A6",
                  hot="#E5402A", mut="#7C8BA0", card="#FFFFFF", cut="#FFFFFF", card2="#0F1E33", on2="#FFFFFF",
                  track="#E3EAF3", soft="#EEF3F9", line="#D9E4EF", tone2="#9AA8BA",
                  pill_bg="#FFFFFF", pill_fg="#0F1E33", pills_bg="#0F1E33", pills_fg="#FFFFFF",
                  num_bg="#1E6BFF", num_fg="#FFFFFF", nums_bg="#1E6BFF", nums_fg="#FFFFFF",
                  shadow=_LIGHT_SHADOW, grad="none"),
}


def theme_tokens(theme):
    t = dict(THEMES["classic"])
    t.update(THEMES[theme] if isinstance(theme, str) else theme)
    return t


def theme_vars(theme):
    return ";".join(f"--{k.replace('_', '-')}:{v}" for k, v in theme_tokens(theme).items())


# colour tokens for film scripts (resolved per scene by the theme)
INK, ACC, ACC2, HOT, GREY = "var(--ink)", "var(--acc)", "var(--acc2)", "var(--hot)", "var(--mut)"
CARD, CARD2, ON2, CUT = "var(--card)", "var(--card2)", "var(--on2)", "var(--cut)"
TRACK, SOFT, LINE, TONE2 = "var(--track)", "var(--soft)", "var(--line)", "var(--tone2)"
RED = ACC  # older film scripts call the accent RED
# real gold tones, fixed in every theme: highlight, light, mid, deep, shadow
G1, G2, G3, G4, G5 = "#FFF3C4", "#F9D86B", "#E9B43C", "#C08A25", "#8F6418"


# ---------------------------------------------------------------- icons (viewBox 0 0 100 100, solid)
def ic(body, size=120, col=INK):
    return f'<svg viewBox="0 0 100 100" width="{size}" height="{size}" fill="{col}">{body}</svg>'


def ingot(x=0, y=0, k=1.0):
    """One flat 2D gold ingot (100x100 box at scale k, offset x, y): light top face, mid front face,
    deep bevels, a stamped panel, a highlight line and a sparkle. Always gold."""
    return (f'<g transform="translate({x} {y}) scale({k})">'
            f'<path d="M28 28 L72 28 L82 46 L18 46Z" fill="{G2}"/>'
            f'<path d="M18 46 L82 46 L92 74 L8 74Z" fill="{G3}"/>'
            f'<path d="M82 46 L92 74 L86 74 L78 50Z" fill="{G4}"/><path d="M18 46 L8 74 L14 74 L22 50Z" fill="{G4}"/>'
            f'<path d="M8 74 L92 74 L89 80 L11 80Z" fill="{G5}"/>'
            f'<path d="M32 53 L68 53 L72 68 L28 68Z" fill="{G4}" opacity="0.55"/>'
            f'<path d="M34 34 L58 34" stroke="{G1}" stroke-width="3.5" stroke-linecap="round"/>'
            f'<path d="M76 18 L78 24 L84 26 L78 28 L76 34 L74 28 L68 26 L74 24Z" fill="{G1}"/></g>')


GOLD_ICON = {
    "goldbar": ingot(0, 4),
    "goldstack": ingot(-4, 34, 0.56) + ingot(46, 34, 0.56) + ingot(21, 6, 0.56),
    "goldcoin": (f'<circle cx="50" cy="52" r="42" fill="{G4}"/><circle cx="50" cy="48" r="42" fill="{G3}"/>'
                 f'<circle cx="50" cy="48" r="32" fill="{G2}"/><circle cx="50" cy="48" r="32" fill="none" stroke="{G4}" stroke-width="3"/>'
                 f'<path d="M50 30 L54.5 43 L68 43 L57 51 L61 64 L50 56 L39 64 L43 51 L32 43 L45.5 43Z" fill="{G4}"/>'
                 f'<path d="M24 34 C30 22 42 16 54 16" stroke="{G1}" stroke-width="4" fill="none" stroke-linecap="round"/>'),
}


ICON = {
    "house": '<path d="M50 12 L90 46 L80 46 L80 88 L58 88 L58 64 L42 64 L42 88 L20 88 L20 46 L10 46 Z"/>',
    "hearts": '<path d="M38 82 C10 62 8 40 22 32 C30 28 36 32 38 38 C40 32 46 28 54 32 C68 40 66 62 38 82Z"/>'
              f'<path fill="{RED}" d="M66 70 C46 56 44 40 54 34 C60 31 64 34 66 38 C68 34 72 31 78 34 C88 40 86 56 66 70Z"/>',
    "health": '<path d="M50 88 C14 64 8 40 22 26 C34 16 46 22 50 32 C54 22 66 16 78 26 C92 40 86 64 50 88Z"/>'
              f'<path d="M18 50 L36 50 L42 38 L52 64 L58 50 L82 50" fill="none" stroke="{CUT}" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"/>',
    "bowl": f'<path d="M10 50 L90 50 C88 72 72 86 50 86 C28 86 12 72 10 50Z"/><path d="M18 46 C22 30 78 30 82 46Z" fill="{TONE2}"/>'
            f'<path d="M38 26 C34 20 42 16 38 8 M52 26 C48 20 56 16 52 8 M66 26 C62 20 70 16 66 8" stroke="{TONE2}" stroke-width="5" fill="none" stroke-linecap="round"/>',
    "eye": f'<path d="M6 50 C26 20 74 20 94 50 C74 80 26 80 6 50Z"/><circle cx="50" cy="50" r="18" fill="{CUT}"/><circle cx="50" cy="50" r="10"/>',
    "mosque": '<path d="M26 54 C26 34 50 26 50 26 C50 26 74 34 74 54Z"/><rect x="20" y="54" width="60" height="36" rx="3"/>'
              '<rect x="82" y="34" width="9" height="56"/><path d="M80 34 L86.5 22 L93 34Z"/><rect x="48.5" y="14" width="3" height="12"/>'
              f'<path d="M43 90 L43 74 C43 66 57 66 57 74 L57 90Z" fill="{CUT}"/>',
    "gift": '<rect x="14" y="40" width="72" height="18" rx="3"/><rect x="20" y="58" width="60" height="32" rx="3"/>'
            f'<rect x="45" y="40" width="10" height="50" fill="{RED}"/><path d="M50 40 C34 20 22 32 34 40Z M50 40 C66 20 78 32 66 40Z" fill="{RED}"/>',
    "globe": f'<circle cx="50" cy="50" r="40"/><g fill="none" stroke="{CUT}" stroke-width="4"><ellipse cx="50" cy="50" rx="17" ry="40"/>'
             '<path d="M10 50 L90 50 M16 30 L84 30 M16 70 L84 70"/></g>',
    "scale": '<rect x="47" y="18" width="6" height="64"/><rect x="30" y="82" width="40" height="8" rx="3"/><rect x="12" y="24" width="76" height="6" rx="3"/>'
             f'<path d="M8 56 L20 30 L32 56Z M68 56 L80 30 L92 56Z" fill="none" stroke="{INK}" stroke-width="3"/>'
             f'<path d="M6 56 C10 68 30 68 34 56Z"/><path d="M66 56 C70 68 90 68 94 56Z" fill="{RED}"/>',
    "weight": f'<path d="M34 34 C34 16 66 16 66 34" fill="none" stroke="{INK}" stroke-width="9"/><path d="M22 40 L78 40 L88 88 L12 88Z"/>'
              f'<text x="50" y="76" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="24" fill="{CUT}">UJIAN</text>',
    "hourglass": '<rect x="20" y="8" width="60" height="8" rx="3"/><rect x="20" y="84" width="60" height="8" rx="3"/>'
                 f'<path d="M26 16 L74 16 C74 36 56 44 56 50 C56 56 74 64 74 84 L26 84 C26 64 44 56 44 50 C44 44 26 36 26 16Z" fill="none" stroke="{INK}" stroke-width="5"/>'
                 f'<path d="M34 24 L66 24 C64 34 54 40 50 44 C46 40 36 34 34 24Z M34 80 C38 70 46 66 50 64 C54 66 62 70 66 80Z" fill="{RED}"/>',
    "check": f'<circle cx="50" cy="50" r="42" fill="{RED}"/><path d="M30 52 L44 66 L72 36" fill="none" stroke="{CUT}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>',
    "warn": f'<path d="M50 8 L94 88 L6 88Z" fill="{RED}"/><rect x="45" y="36" width="10" height="30" rx="4" fill="{CUT}"/><circle cx="50" cy="76" r="6" fill="{CUT}"/>',
    "moon": '<path d="M62 12 C36 14 20 34 20 54 C20 76 38 92 60 92 C72 92 82 86 88 78 C80 82 72 84 64 82 C46 78 36 62 38 44 C40 28 50 16 62 12Z"/>'
            f'<path fill="{RED}" d="M74 26 L77 35 L86 35 L79 40 L82 49 L74 44 L66 49 L69 40 L62 35 L71 35Z"/>',
    "up": f'<circle cx="50" cy="50" r="44" fill="{RED}"/><path d="M50 24 L74 50 L58 50 L58 76 L42 76 L42 50 L26 50Z" fill="{CUT}"/>',
    "down": f'<circle cx="50" cy="50" r="44"/><path d="M50 76 L74 50 L58 50 L58 24 L42 24 L42 50 L26 50Z" fill="{ACC}"/>',
    "calendar": f'<rect x="12" y="18" width="76" height="70" rx="8"/><rect x="12" y="18" width="76" height="20" rx="8" fill="{ACC}"/>'
                '<rect x="26" y="8" width="8" height="18" rx="3"/><rect x="66" y="8" width="8" height="18" rx="3"/>'
                f'<g fill="{CUT}"><rect x="22" y="46" width="12" height="10"/><rect x="44" y="46" width="12" height="10"/><rect x="66" y="46" width="12" height="10"/><rect x="22" y="64" width="12" height="10"/><rect x="44" y="64" width="12" height="10"/></g>',
    "door": f'<path d="M18 92 L18 44 C18 20 82 20 82 44 L82 92Z" fill="{RED}"/><path d="M28 92 L28 46 C28 30 72 30 72 46 L72 92Z" fill="#FFE2B8"/>'
            f'<path d="M50 30 L50 92" stroke="{ACC}" stroke-width="3"/>',
    "car": f'<path d="M8 66 L8 52 L22 48 L32 32 L66 32 L78 48 L92 52 L92 66Z"/><path d="M36 38 L48 38 L48 48 L28 48Z M54 38 L64 38 L72 48 L54 48Z" fill="{CUT}"/>'
           f'<circle cx="28" cy="68" r="10" fill="{CUT}"/><circle cx="28" cy="68" r="6"/><circle cx="72" cy="68" r="10" fill="{CUT}"/><circle cx="72" cy="68" r="6"/>',
    "coins": f'<ellipse cx="50" cy="78" rx="34" ry="10"/><rect x="16" y="56" width="68" height="22"/><ellipse cx="50" cy="56" rx="34" ry="10" fill="{RED}"/>'
             f'<rect x="16" y="34" width="68" height="22"/><ellipse cx="50" cy="34" rx="34" ry="10" fill="{TONE2}"/>',
    "book": '<path d="M50 24 C40 16 22 14 8 18 L8 82 C22 78 40 80 50 88Z"/><path d="M50 24 C60 16 78 14 92 18 L92 82 C78 78 60 80 50 88Z"/>'
            f'<path d="M50 24 L50 88" stroke="{CUT}" stroke-width="3"/><path d="M16 30 C26 28 36 30 42 34 M16 42 C26 40 36 42 42 46 M58 34 C64 30 74 28 84 30 M58 46 C64 42 74 40 84 42" stroke="{CUT}" stroke-width="3" fill="none"/>',
    # finance (first used in public-gold/)
    "wallet": f'<rect x="8" y="24" width="84" height="64" rx="10"/><path d="M16 24 L66 8 L72 24Z" fill="{TONE2}"/>'
              f'<rect x="60" y="44" width="34" height="24" rx="6" fill="{ACC}"/><circle cx="72" cy="56" r="5" fill="{CUT}"/>',
    "piggy": '<ellipse cx="48" cy="56" rx="36" ry="28"/><circle cx="84" cy="54" r="10"/><rect x="24" y="74" width="12" height="16" rx="3"/>'
             f'<rect x="58" y="74" width="12" height="16" rx="3"/><path d="M30 32 L36 16 L46 30Z"/><circle cx="62" cy="46" r="4" fill="{CUT}"/>'
             f'<rect x="38" y="22" width="22" height="7" rx="3" fill="{ACC}"/><circle cx="49" cy="10" r="8" fill="{ACC}"/>',
    "repeat": '<path d="M22 46 C22 28 36 18 52 18 L66 18 L66 6 L88 26 L66 46 L66 34 L52 34 C44 34 38 40 38 46Z"/>'
              f'<path d="M78 54 C78 72 64 82 48 82 L34 82 L34 94 L12 74 L34 54 L34 66 L48 66 C56 66 62 60 62 54Z" fill="{ACC}"/>',
    "chat": '<path d="M12 16 L88 16 C92 16 94 18 94 22 L94 64 C94 68 92 70 88 70 L40 70 L20 88 L22 70 L12 70 C8 70 6 68 6 64 L6 22 C6 18 8 16 12 16Z"/>'
            f'<circle cx="30" cy="43" r="6" fill="{CUT}"/><circle cx="50" cy="43" r="6" fill="{CUT}"/><circle cx="70" cy="43" r="6" fill="{ACC}"/>',
    "target": f'<circle cx="50" cy="50" r="42"/><circle cx="50" cy="50" r="30" fill="{CUT}"/><circle cx="50" cy="50" r="19"/>'
              f'<circle cx="50" cy="50" r="8" fill="{ACC}"/>',
    "plan": f'<rect x="16" y="12" width="68" height="82" rx="8"/><rect x="34" y="6" width="32" height="14" rx="5" fill="{ACC}"/>'
            f'<g stroke="{CUT}" stroke-width="6" stroke-linecap="round"><path d="M30 40 L38 48 L52 32"/><path d="M58 42 L72 42"/>'
            '<path d="M30 66 L38 74 L52 58"/><path d="M58 68 L72 68"/></g>',
}
ICON.update(GOLD_ICON)


# ---------------------------------------------------------------- html blocks
def line(lid, text, y, size=120, color=INK, font="d", cls=""):
    fam = "var(--fd)" if font == "d" else "var(--fs)"
    if color == ACC:
        cls = (cls + " acc").strip()
    return (f'<div class="row" style="top:{y}px"><span id="{lid}" class="ln {cls}" '
            f'style="font-family:{fam};font-size:{size}px;color:{color}">{text}</span></div>')


def words(lid, text, y, size=120, color=INK, font="d", cls=""):
    """A line split into words for per-word entrances; *word* takes the accent colour."""
    fam = "var(--fd)" if font == "d" else "var(--fs)"
    out = []
    for tok in re.findall(r"\*[^*]+\*|\S+", text):
        if tok.startswith("*"):
            out.append(f'<span class="w acc" style="color:{ACC}">{tok.strip("*")}</span>')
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
    bg = CARD2 if dark else CARD
    return f'<div id="{cid}" class="card" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:{bg};{extra}">{inner}</div>'


def icard(cid, name, cx, cy, size=260, label=None, icon_scale=0.55, dark=False):
    lab = f'<span class="lab">{label}</span>' if label else ""
    col = ON2 if dark else INK
    return card(cid, cx - size // 2, cy - size // 2, size, size + (50 if label else 0),
                f'<div class="ic">{ic(ICON[name], int(size * icon_scale), col)}</div>{lab}', dark=dark,
                extra="display:flex;flex-direction:column;align-items:center;justify-content:center")


BASE_CSS = """
#root{position:absolute;inset:0;overflow:hidden;--fd:'Oswald',sans-serif;--fs:'Montserrat',sans-serif;__THEME__}
.wrap{position:absolute;inset:0;overflow:hidden}
.stage{position:absolute;inset:0;transform:translateY(100px)}
.bgfill{position:absolute;inset:0;background:radial-gradient(ellipse 85% 60% at 50% 42%,var(--stage1) 0%,var(--stage2) 55%,var(--stage3) 100%)}
.row{position:absolute;left:0;width:1080px;text-align:center}
.ln{display:inline-block;font-weight:700;text-transform:uppercase;line-height:1.0;letter-spacing:0.005em;white-space:nowrap}
.ln .w{display:inline-block}
.sm{font-weight:800!important;letter-spacing:0.02em}
.pill{display:inline-flex;align-items:center;gap:14px;padding:14px 30px;border-radius:999px;background:var(--pill-bg);color:var(--pill-fg);font-family:var(--fs);font-weight:800;text-transform:uppercase;letter-spacing:0.03em;white-space:nowrap;box-shadow:0 10px 26px rgba(0,0,0,0.10)}
.pill.dark{background:var(--pills-bg);color:var(--pills-fg)}
.pill .num{display:inline-flex;align-items:center;justify-content:center;width:1.25em;height:1.25em;border-radius:50%;background:var(--num-bg);color:var(--num-fg);font-style:normal;font-size:0.8em}
.pill.dark .num{background:var(--nums-bg);color:var(--nums-fg)}
.card{position:absolute;border-radius:40px;box-shadow:var(--shadow)}
.card .lab{font-family:var(--fs);font-weight:800;font-size:34px;text-transform:uppercase;letter-spacing:0.03em;color:var(--ink);margin-top:8px}
.card .ic{display:flex}
.bar{position:absolute;height:34px;border-radius:17px;transform-origin:0 50%}
.cap{position:absolute;font-family:var(--fs);font-weight:800;text-transform:uppercase;letter-spacing:0.03em;color:var(--ink)}
"""
# accent words take the theme's gradient when it has one (e.g. molten gold)
GRAD_CSS = ".acc{background:var(--grad);-webkit-background-clip:text;background-clip:text;color:transparent!important;-webkit-text-fill-color:transparent}"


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
    def __init__(self, title, starts, end, voice_dur, cuts=(), bgm_volume=0.14, no_cut_whoosh=(), theme="classic"):
        """starts: scene start times (film time, as written); end: film end (as written);
        voice_dur: length of assets/audio/voice.mp3; cuts: [(a, b)] removed from the voice
        after timing, in the as-written timeline; no_cut_whoosh: scene ids without a cut whoosh;
        theme: a THEMES name or a dict of tokens, chosen to fit the topic (see STYLE.md)."""
        self.title, self.cuts, self.theme = title, [tuple(c) for c in cuts], theme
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

    def scene(self, name, html, js, sfx, enter="blur", css="", theme=None):
        """theme overrides the film theme for this scene only (e.g. "ember" for a punishment beat)."""
        self.scenes.append(dict(name=name, html=html, js=js, sfx=sfx, enter=enter, css=css, theme=theme))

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
{BASE_CSS.replace("__THEME__", theme_vars(sc["theme"] or self.theme))}{GRAD_CSS if theme_tokens(sc["theme"] or self.theme)["grad"] != "none" else ""}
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
      html, body {{ margin: 0; width: 1080px; height: 1920px; overflow: hidden; background: {theme_tokens(self.theme)["stage2"]}; }}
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
