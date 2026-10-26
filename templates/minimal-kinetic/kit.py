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
    # gold on a light stage: champagne/cream, dark-brown type, deep molten-gold accent (first used: pg-tutorial/)
    "gold-light": dict(stage1="#FFFDF7", stage2="#FAF3E3", stage3="#EEDFBE", ink="#2A2014", acc="#A87512", acc2="#7E5A12",
                       hot="#D2402A", mut="#8A7652", card="#FFFFFF", cut="#FFFFFF", card2="#2A2014", on2="#FBEFD0",
                       track="#EDE3CC", soft="#F6EEDC", line="#E6D8B8", tone2="#B9A57E",
                       pill_bg="#FFFFFF", pill_fg="#2A2014", pills_bg="#2A2014", pills_fg="#FBEFD0",
                       num_bg="#C9962B", num_fg="#FFFFFF", nums_bg="#C9962B", nums_fg="#2A2014",
                       shadow="0 26px 60px rgba(90,60,10,0.12),0 4px 12px rgba(90,60,10,0.06),inset 0 0 0 2px rgba(201,150,43,0.20)",
                       grad="linear-gradient(180deg,#D6A43C 0%,#A87512 55%,#7A5310 100%)"),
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
    # money habits, salary, budgeting, fintech: midnight-navy stage, mint "growth" accent, amber second accent
    # (gold objects stay gold); reads well over speaker footage (first used: simpan-gaji/)
    "midnight": dict(stage1="#17254F", stage2="#0B1430", stage3="#050A1C", ink="#F2F7FF", acc="#5EF2C0", acc2="#FFB547",
                     hot="#FF5A5F", mut="#93A2C8", card="#121D3D", cut="#121D3D", card2="#5EF2C0", on2="#06122B",
                     track="#26355F", soft="#18254A", line="#26355F", tone2="#4A5A8A",
                     pill_bg="#18254A", pill_fg="#F2F7FF", pills_bg="#5EF2C0", pills_fg="#06122B",
                     num_bg="#5EF2C0", num_fg="#06122B", nums_bg="#06122B", nums_fg="#5EF2C0",
                     shadow="0 30px 70px rgba(0,0,0,0.55),0 4px 14px rgba(0,0,0,0.35),inset 0 0 0 2px rgba(94,242,192,0.18)",
                     grad="linear-gradient(180deg,#DDFFF3 0%,#72F5CB 48%,#1FBF8F 100%)"),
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
    # app / tutorial (first used in pg-tutorial/)
    "phone": f'<rect x="26" y="4" width="48" height="92" rx="10"/><rect x="31" y="14" width="38" height="68" rx="3" fill="{CUT}"/>'
             f'<rect x="42" y="8" width="16" height="3" rx="1.5" fill="{CUT}"/><circle cx="50" cy="89" r="3" fill="{CUT}"/>',
    "idcard": f'<rect x="6" y="18" width="88" height="64" rx="9"/><circle cx="30" cy="44" r="10" fill="{CUT}"/>'
              f'<path d="M16 68 C16 56 44 56 44 68Z" fill="{CUT}"/><rect x="52" y="36" width="32" height="7" rx="3" fill="{ACC}"/>'
              f'<rect x="52" y="50" width="26" height="6" rx="3" fill="{CUT}"/><rect x="52" y="62" width="30" height="6" rx="3" fill="{CUT}"/>',
    "download": f'<path d="M40 8 L60 8 L60 44 L76 44 L50 72 L24 44 L40 44Z" fill="{ACC}"/><rect x="10" y="78" width="80" height="14" rx="5"/>',
    "key": f'<circle cx="32" cy="40" r="22"/><circle cx="32" cy="40" r="9" fill="{CUT}"/>'
           f'<path d="M50 50 L88 88 L78 96 L72 90 L66 96 L58 88 L64 82 L42 60Z" fill="{ACC}"/>',
    "lock": f'<path d="M30 44 L30 30 C30 8 70 8 70 30 L70 44" fill="none" stroke="{INK}" stroke-width="10"/>'
            f'<rect x="16" y="42" width="68" height="52" rx="10"/><circle cx="50" cy="64" r="8" fill="{ACC}"/><rect x="47" y="66" width="6" height="16" rx="3" fill="{ACC}"/>',
    "bank": f'<path d="M50 6 L94 30 L6 30Z"/><rect x="6" y="84" width="88" height="10" rx="3"/>'
            f'<g fill="{ACC}"><rect x="16" y="38" width="12" height="40" rx="3"/><rect x="44" y="38" width="12" height="40" rx="3"/><rect x="72" y="38" width="12" height="40" rx="3"/></g>',
    "link": f'<path d="M42 58 L58 42" stroke="{ACC}" stroke-width="10" stroke-linecap="round"/>'
            f'<path d="M36 50 L24 62 C16 70 16 82 24 88 C30 96 42 96 50 88 L62 76" fill="none" stroke="{INK}" stroke-width="10" stroke-linecap="round"/>'
            f'<path d="M64 50 L76 38 C84 30 84 18 76 12 C70 4 58 4 50 12 L38 24" fill="none" stroke="{INK}" stroke-width="10" stroke-linecap="round"/>',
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
    """A line split into words for per-word entrances; *word* takes the accent colour,
    _word_ gets a marker highlight that sweeps in with H.mark."""
    fam = "var(--fd)" if font == "d" else "var(--fs)"
    out = []
    for tok in re.findall(r"\*[^*]+\*|_[^_]+_|\S+", text):
        if tok.startswith("*"):
            out.append(f'<span class="w acc" style="color:{ACC}">{tok.strip("*")}</span>')
        elif tok.startswith("_") and tok.endswith("_") and len(tok) > 2:
            out.append(f'<span class="w mk">{tok.strip("_")}</span>')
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


# ---------------------------------------------------------------- advanced infographic devices
# See templates/PLAYBOOK.md for when to use which. Each returns absolutely positioned HTML for the
# stage; animate it with the matching H.* helper named in the docstring. Colours are theme tokens.
import math


def _f(v):
    return f"{v:.1f}"


def ring(rid, cx, cy, r=170, width=34, label="", color=ACC, num_size=None, start="0%"):
    """Donut / progress ring with a counting centre number. Animate: H.ring("#id", t, pct, d, fmt)."""
    size = 2 * r + width
    num_size = num_size or int(r * 0.62)
    lab = (f'<span style="font-family:var(--fs);font-weight:800;font-size:{max(28, int(r * 0.17))}px;letter-spacing:0.03em;'
           f'text-transform:uppercase;color:{INK};margin-top:6px">{label}</span>') if label else ""
    return (f'<div id="{rid}" style="position:absolute;left:{cx - size / 2:.0f}px;top:{cy - size / 2:.0f}px;width:{size}px;height:{size}px">'
            f'<svg viewBox="0 0 {size} {size}" width="{size}" height="{size}" style="position:absolute;inset:0;transform:rotate(-90deg)">'
            f'<circle cx="{size / 2}" cy="{size / 2}" r="{r}" fill="none" stroke="{TRACK}" stroke-width="{width}"/>'
            f'<circle class="rv" cx="{size / 2}" cy="{size / 2}" r="{r}" fill="none" stroke="{color}" stroke-width="{width}" '
            f'pathLength="100" stroke-dasharray="100 100" stroke-dashoffset="100"/></svg>'
            f'<div style="position:absolute;inset:0;{CENTER}"><span class="rnum" style="font-family:var(--fd);font-weight:700;'
            f'font-size:{num_size}px;line-height:1;color:{color}">{start}</span>{lab}</div></div>')


def gauge(gid, cx, cy, r=280, width=44, lo="", hi="", color=ACC):
    """Half-circle meter with ticks and a needle. Animate: H.gauge("#id", t, pct, d)."""
    w, h = 2 * r + width + 20, r + width + 40
    ox, oy = w / 2, r + width / 2 + 10
    arc = f"M {_f(ox - r)} {_f(oy)} A {r} {r} 0 0 1 {_f(ox + r)} {_f(oy)}"
    ticks = ""
    for k in range(11):
        a = math.pi * (1 - k / 10)
        r0, r1 = r - width / 2 - 14, r - width / 2 - (40 if k % 5 == 0 else 26)
        ticks += (f'<line x1="{_f(ox + r0 * math.cos(a))}" y1="{_f(oy - r0 * math.sin(a))}" x2="{_f(ox + r1 * math.cos(a))}" '
                  f'y2="{_f(oy - r1 * math.sin(a))}" stroke="{GREY}" stroke-width="{6 if k % 5 == 0 else 4}" stroke-linecap="round"/>')
    nl = r - width / 2 - 30
    labs = "".join(f'<span class="cap" style="{side}:0;top:{oy + 22:.0f}px;font-size:30px;color:{GREY}">{t}</span>'
                   for side, t in (("left", lo), ("right", hi)) if t)
    return (f'<div id="{gid}" style="position:absolute;left:{cx - w / 2:.0f}px;top:{cy - oy:.0f}px;width:{w:.0f}px;height:{h + 50:.0f}px">'
            f'<svg viewBox="0 0 {w:.0f} {h:.0f}" width="{w:.0f}" height="{h:.0f}" style="position:absolute;left:0;top:0;overflow:visible">'
            f'<path d="{arc}" fill="none" stroke="{TRACK}" stroke-width="{width}"/>'
            f'<path class="gv" d="{arc}" fill="none" stroke="{color}" stroke-width="{width}" pathLength="100" '
            f'stroke-dasharray="100 100" stroke-dashoffset="100"/>{ticks}</svg>'
            f'<div class="nd" style="position:absolute;left:{ox - 8:.0f}px;top:{oy - nl:.0f}px;width:16px;height:{nl:.0f}px;border-radius:8px;'
            f'background:{INK};transform-origin:50% 100%;transform:rotate(-90deg)"></div>'
            f'<div style="position:absolute;left:{ox - 30:.0f}px;top:{oy - 30:.0f}px;width:60px;height:60px;border-radius:50%;background:{color};'
            f'box-shadow:0 0 0 12px {CARD}"></div>{labs}</div>')


def _smooth(pts):
    d = f"M {_f(pts[0][0])} {_f(pts[0][1])}"
    for i in range(len(pts) - 1):
        p0, p1, p2 = pts[max(0, i - 1)], pts[i], pts[i + 1]
        p3 = pts[min(len(pts) - 1, i + 2)]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += f" C {_f(c1[0])} {_f(c1[1])} {_f(c2[0])} {_f(c2[1])} {_f(p2[0])} {_f(p2[1])}"
    return d


def linechart(lid, x, y, w, h, values, color=ACC, end_label="", xlabels=()):
    """Smooth line that draws on, area fade, a dot riding the draw front, end label.
    Animate: H.chart("#id", t, d)."""
    lo, hi = min(values), max(values)
    pad = 30
    pts = [(pad + (w - 2 * pad) * i / (len(values) - 1), pad + (h - 2 * pad) * (1 - (v - lo) / ((hi - lo) or 1)))
           for i, v in enumerate(values)]
    d = _smooth(pts)
    area = d + f" L {_f(pts[-1][0])} {h} L {_f(pts[0][0])} {h} Z"
    grid = "".join(f'<line x1="0" x2="{w}" y1="{_f(h * k / 4)}" y2="{_f(h * k / 4)}" stroke="{TRACK}" stroke-width="3"/>' for k in range(1, 4))
    xl = "".join(f'<span class="cap" style="left:{pad + (w - 2 * pad) * i / max(1, len(xlabels) - 1) - 60:.0f}px;width:120px;text-align:center;'
                 f'top:{h + 18}px;font-size:28px;color:{GREY}">{t}</span>' for i, t in enumerate(xlabels))
    lab = (f'<span class="lv cap" style="left:{pts[-1][0] - 160:.0f}px;width:180px;text-align:right;top:{pts[-1][1] - 96:.0f}px;'
           f'font-family:var(--fd);font-weight:700;font-size:64px;color:{color}">{end_label}</span>') if end_label else ""
    return (f'<div id="{lid}" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px">'
            f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" style="position:absolute;inset:0;overflow:visible">{grid}'
            f'<path class="la" d="{area}" fill="{color}" opacity="0.16"/>'
            f'<path class="ll" d="{d}" fill="none" stroke="{color}" stroke-width="12" stroke-linejoin="round" '
            f'pathLength="1" stroke-dasharray="1 1" stroke-dashoffset="1"/>'
            f'<circle class="ld" cx="{_f(pts[0][0])}" cy="{_f(pts[0][1])}" r="18" fill="{color}" stroke="{CARD}" stroke-width="8"/></svg>{xl}{lab}</div>')


def waffle(wid, x, y, cols=10, rows=10, filled=30, cell=60, gap=14, color=ACC, icon=None):
    """Pictogram / waffle grid: `filled` of cols*rows cells fill with the accent (or an icon).
    Animate: H.waffle("#id", t, d)."""
    cells = ""
    for k in range(cols * rows):
        cx, cy = (k % cols) * (cell + gap), (k // cols) * (cell + gap)
        inner = ""
        if k < filled:
            inner = (f'<div class="f" style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center">'
                     f'{ic(ICON[icon], cell, color)}</div>') if icon else \
                    f'<div class="f" style="position:absolute;inset:0;border-radius:{cell // 4}px;background:{color}"></div>'
        cells += (f'<div class="c" style="position:absolute;left:{cx}px;top:{cy}px;width:{cell}px;height:{cell}px;'
                  f'border-radius:{cell // 4}px;background:{TRACK if not icon else "transparent"}">'
                  + (ic(ICON[icon], cell, TRACK) if icon else "") + f'{inner}</div>')
    W_, H_ = cols * (cell + gap) - gap, rows * (cell + gap) - gap
    return f'<div id="{wid}" style="position:absolute;left:{x}px;top:{y}px;width:{W_}px;height:{H_}px">{cells}</div>'


def globe(gid, cx, cy, r=230, pins=(), orbit=True, color=ACC):
    """Wireframe globe that spins (meridians recomputed every frame), pins that ride the
    rotation, optional orbit ring with a satellite. Animate: H.globe("#id", t0, t1, deg_per_s)
    and H.pins("#id", t). pins: [(lat, lon)] in degrees."""
    s = 2 * r + 160
    o = s / 2
    lats = "".join(f'<line x1="{_f(o - r * math.cos(math.radians(a)))}" x2="{_f(o + r * math.cos(math.radians(a)))}" '
                   f'y1="{_f(o - r * math.sin(math.radians(a)))}" y2="{_f(o - r * math.sin(math.radians(a)))}" '
                   f'stroke="{INK}" stroke-width="3" opacity="0.35"/>' for a in (-60, -30, 0, 30, 60))
    mers = "".join(f'<ellipse class="mer" data-lon="{lon}" cx="{o}" cy="{o}" rx="{r}" ry="{r}" fill="none" stroke="{INK}" '
                   f'stroke-width="3" opacity="0.35"/>' for lon in range(0, 180, 30))
    pin = "".join(f'<g class="pin" data-lat="{la}" data-lon="{lo}"><circle class="pr" r="0" fill="{color}" opacity="0.3"/>'
                  f'<circle class="pc" r="0" fill="{color}" stroke="{CARD}" stroke-width="5"/></g>' for la, lo in pins)
    orb = (f'<g transform="rotate(-18 {o} {o})"><ellipse cx="{o}" cy="{o}" rx="{_f(r * 1.32)}" ry="{_f(r * 0.34)}" fill="none" '
           f'stroke="{color}" stroke-width="4" stroke-dasharray="14 14" opacity="0.8"/>'
           f'<circle class="sat" cx="{_f(o + r * 1.32)}" cy="{o}" r="14" fill="{color}" data-rx="{_f(r * 1.32)}" data-ry="{_f(r * 0.34)}"/></g>') if orbit else ""
    return (f'<div id="{gid}" style="position:absolute;left:{cx - o:.0f}px;top:{cy - o:.0f}px;width:{s}px;height:{s}px">'
            f'<svg viewBox="0 0 {s} {s}" width="{s}" height="{s}" data-r="{r}" data-o="{o}">'
            f'<circle cx="{o}" cy="{o}" r="{r}" fill="{SOFT}" stroke="{INK}" stroke-width="5"/>{lats}{mers}{pin}{orb}</svg></div>')


def venn(vid, cx, cy, r=210, left="", right="", mid="", colors=(ACC, ACC2), overlap=0.42):
    """Two overlapping circles slide together, the overlap label lands last. Animate: H.venn("#id", t)."""
    off = r * (1 - overlap)
    circ = "".join(f'<div class="vc" data-dx="{-dx:.0f}" style="position:absolute;left:{cx + dx - r:.0f}px;top:{cy - r:.0f}px;width:{2 * r}px;'
                   f'height:{2 * r}px;border-radius:50%;background:{c};opacity:0.9"></div>'
                   for dx, c in ((-off, colors[0]), (off, colors[1])))
    lab = lambda x, t, cls: (f'<span class="{cls} cap" style="left:{x - 150:.0f}px;width:300px;top:{cy - 22:.0f}px;text-align:center;'
                             f'font-size:38px;color:{ON2}">{t}</span>')
    midl = (f'<span class="vm" style="position:absolute;left:{cx - 90:.0f}px;top:{cy - 90:.0f}px;width:180px;height:180px;border-radius:50%;'
            f'background:{CARD};box-shadow:var(--shadow);{CENTER};font-family:var(--fd);font-weight:700;font-size:44px;'
            f'text-transform:uppercase;color:{INK};text-align:center;line-height:1">{mid}</span>') if mid else ""
    return (f'<div id="{vid}" style="position:absolute;inset:0">{circ}{lab(cx - off - r * 0.28, left, "vl")}'
            f'{lab(cx + off + r * 0.28, right, "vl")}{midl}</div>')


def funnel(fid, cx, y, labels, w0=860, w1=300, h=120, gap=16, colors=None):
    """Stacked trapezoid funnel, widest at the top. Animate: H.funnel("#id", t, step)."""
    n = len(labels)
    colors = colors or [ACC if k == n - 1 else (ACC2 if k % 2 else INK) for k in range(n)]
    out = ""
    for k, t in enumerate(labels):
        wt, wb = w0 - (w0 - w1) * k / n, w0 - (w0 - w1) * (k + 1) / n
        inset = (wt - wb) / 2 / wt * 100
        fg = ON2 if colors[k] in (ACC, CARD2) else CARD
        out += (f'<div class="fl" style="position:absolute;left:{cx - wt / 2:.0f}px;top:{y + k * (h + gap)}px;width:{wt:.0f}px;height:{h}px;'
                f'background:{colors[k]};clip-path:polygon(0 0,100% 0,{100 - inset:.1f}% 100%,{inset:.1f}% 100%);{CENTER}">'
                f'<span style="font-family:var(--fs);font-weight:800;font-size:38px;text-transform:uppercase;letter-spacing:0.03em;color:{fg}">{t}</span></div>')
    return f'<div id="{fid}" style="position:absolute;inset:0">{out}</div>'


def flow(fid, nodes, size=170, color=ACC, curve=0.35):
    """Process: icon nodes joined by connectors that draw on, one segment per step.
    nodes: [(cx, cy, icon, label)]. Animate: H.flow("#id", [t_node0, t_node1, ...])."""
    segs = ""
    for (x0, y0, *_), (x1, y1, *_) in zip(nodes, nodes[1:]):
        mx, my = (x0 + x1) / 2, (y0 + y1) / 2
        nx, ny = -(y1 - y0) * curve, (x1 - x0) * curve
        segs += (f'<path class="fs" d="M {x0} {y0} Q {_f(mx + nx)} {_f(my + ny)} {x1} {y1}" fill="none" stroke="{color}" stroke-width="10" '
                 f'stroke-dasharray="1 1" pathLength="1" stroke-dashoffset="1"/>')
    nd = ""
    for k, (x0, y0, icon, lab) in enumerate(nodes):
        last = k == len(nodes) - 1
        nd += (f'<div class="fn" style="position:absolute;left:{x0 - size / 2:.0f}px;top:{y0 - size / 2:.0f}px;width:{size}px;height:{size}px;'
               f'border-radius:50%;background:{CARD2 if last else CARD};box-shadow:var(--shadow);{CENTER}">'
               f'{ic(ICON[icon], int(size * 0.52), ON2 if last else INK)}</div>'
               f'<span class="fb cap" style="left:{x0 - 160:.0f}px;width:320px;text-align:center;top:{y0 + size / 2 + 16:.0f}px;font-size:32px;'
               f'color:{ACC if last else INK}">{lab}</span>')
    return (f'<div id="{fid}" style="position:absolute;inset:0"><svg width="1080" height="1920" style="position:absolute;left:0;top:0;overflow:visible">'
            f'{segs}</svg>{nd}</div>')


def odometer(oid, text, y, size=260, color=ACC):
    """Rolling-digit counter (slot-machine style): every digit in `text` rolls into place, other
    characters stay. Animate: H.roll("#id", t, d). Ticks: ROLL_TICKS(t, d, n_digits)."""
    out = ""
    a = ' class="acc"' if color == ACC else ""  # gradient per glyph: a parent gradient would not paint moving strips
    for ch in text:
        if ch.isdigit():
            strip = "".join(f'<span{a} style="display:block;height:{size}px">{k % 10}</span>' for k in range(20))
            # the column takes the width of its final digit (a hidden copy), so "1" does not leave a gap
            out += (f'<span style="position:relative;display:inline-block;height:{size}px;overflow:hidden;vertical-align:top">'
                    f'<span style="visibility:hidden">{ch}</span>'
                    f'<span class="strip" data-d="{ch}" data-h="{size}" data-layout-ignore style="position:absolute;left:-0.2em;right:-0.2em;top:0;text-align:center">{strip}</span></span>')
        else:
            out += f'<span{a} style="display:inline-block;height:{size}px">{ch}</span>'
    return (f'<div class="row" style="top:{y}px"><span id="{oid}" class="ln" style="font-family:var(--fd);font-size:{size}px;'
            f'line-height:{size}px;color:{color}">{out}</span></div>')


def orbit(oid, cx, cy, chips, rx=380, ry=300, hub="", hub_size=250, start_deg=-90):
    """Radial hub: chips fly out from the centre onto an ellipse, spokes draw in.
    chips: [text]. Animate: H.orbit("#id", t, step)."""
    n = len(chips)
    spokes, out = "", ""
    for k, t in enumerate(chips):
        a = math.radians(start_deg + 360 * k / n)
        x, y = cx + rx * math.cos(a), cy + ry * math.sin(a)
        spokes += (f'<line class="os" x1="{cx}" y1="{cy}" x2="{_f(x)}" y2="{_f(y)}" stroke="{TRACK}" stroke-width="6" '
                   f'pathLength="1" stroke-dasharray="1 1" stroke-dashoffset="1"/>')
        out += (f'<span class="oc pill" data-dx="{cx - x:.0f}" data-dy="{cy - y:.0f}" style="position:absolute;left:{x:.0f}px;top:{y:.0f}px;'
                f'transform:translate(-50%,-50%);font-size:34px">{t}</span>')
    hb = (f'<div class="oh" style="position:absolute;left:{cx - hub_size / 2:.0f}px;top:{cy - hub_size / 2:.0f}px;width:{hub_size}px;'
          f'height:{hub_size}px;border-radius:50%;background:{CARD2};box-shadow:var(--shadow);{CENTER};color:{ON2}">{hub}</div>')
    return (f'<div id="{oid}" style="position:absolute;inset:0"><svg width="1080" height="1920" style="position:absolute;left:0;top:0">{spokes}</svg>'
            f'{hb}{out}</div>')


def burst(bid, cx, cy, n=16, radius=360, shape="dot", color=ACC, size=34):
    """Deterministic particle burst from a point (golden-angle spread). shape: "dot", "spark",
    "coin" (gold) or an ICON name. Animate: H.burst("#id", t)."""
    out = ""
    for k in range(n):
        a = k * 2.39996
        rr = radius * (0.55 + 0.45 * ((k * 7) % 10) / 10)
        dx, dy = rr * math.cos(a), rr * math.sin(a)
        sz = size * (0.6 + 0.4 * ((k * 3) % 5) / 4)
        if shape == "dot":
            body = f'<span style="display:block;width:{sz:.0f}px;height:{sz:.0f}px;border-radius:50%;background:{color}"></span>'
        elif shape == "spark":
            body = ic('<path d="M50 0 L60 40 L100 50 L60 60 L50 100 L40 60 L0 50 L40 40Z"/>', int(sz * 1.4), color)
        else:
            body = ic(ICON["goldcoin" if shape == "coin" else shape], int(sz * 1.6), color)
        out += (f'<i class="bp" data-dx="{dx:.0f}" data-dy="{dy:.0f}" data-r="{(k * 47) % 360 - 180}" '
                f'style="position:absolute;left:{cx}px;top:{cy}px;transform:translate(-50%,-50%);opacity:0;font-style:normal">{body}</i>')
    return f'<div id="{bid}" style="position:absolute;inset:0" data-layout-ignore>{out}</div>'


def typer(tid, text, y, size=60, color=INK, font="s", caret=True):
    """Typewriter line (types per character, optional blinking caret). Animate: H.type("#id", t, cps)."""
    fam = "var(--fd)" if font == "d" else "var(--fs)"
    car = f'<span class="caret" style="display:inline-block;width:0.08em;height:0.9em;margin-left:0.06em;vertical-align:-0.1em;background:{ACC}"></span>' if caret else ""
    return (f'<div class="row" style="top:{y}px"><span class="ln sm" style="font-family:{fam};font-size:{size}px;color:{color}">'
            f'<span id="{tid}" data-text="{text}"></span>{car}</span></div>')


# ---------------------------------------------------------------- app / tutorial devices
def phone(pid, cx, top, w=480, h=800, screen="", url=None):
    """Minimal 2D phone mock (never a screenshot): frame, dynamic island, optional URL bar, and
    `screen` HTML positioned inside a (w-36) x (h-36) screen box. Animate: H.card / H.rise on #pid,
    screen parts with any helper; taps with tap()."""
    bar = (f'<div class="ub" style="position:absolute;left:24px;right:24px;top:62px;height:56px;border-radius:28px;background:{CARD};'
           f'display:flex;align-items:center;gap:12px;padding:0 20px;font-family:var(--fs);font-weight:800;font-size:28px;color:{INK}">'
           f'{ic(ICON["lock"], 30)}<span class="ut">{url}</span></div>') if url else ""
    return (f'<div id="{pid}" style="position:absolute;left:{cx - w / 2:.0f}px;top:{top}px;width:{w}px;height:{h}px;border-radius:72px;'
            f'background:{CARD};box-shadow:var(--shadow);padding:18px">'
            f'<div class="scr" style="position:relative;width:100%;height:100%;border-radius:56px;background:{SOFT};overflow:hidden">'
            f'<div style="position:absolute;left:50%;top:16px;width:130px;height:34px;margin-left:-65px;border-radius:17px;background:var(--stage3)"></div>'
            f'{bar}{screen}</div></div>')


def tap(tid, x, y, size=90):
    """Finger-tap marker (dot + expanding ring) at x, y of its container. Animate: H.tap("#id", t)."""
    return (f'<div id="{tid}" style="position:absolute;left:{x - size / 2:.0f}px;top:{y - size / 2:.0f}px;width:{size}px;height:{size}px;pointer-events:none">'
            f'<div class="tr" style="position:absolute;inset:0;border-radius:50%;border:6px solid {ACC};opacity:0"></div>'
            f'<div class="td" style="position:absolute;inset:22%;border-radius:50%;background:{ACC};opacity:0;box-shadow:0 0 0 10px color-mix(in srgb,{ACC} 30%,transparent)"></div></div>')


def chatstack(cid, x, y, msgs, w=760, size=38, gap=26):
    """Incoming chat bubbles that pop in one by one (questions from many people). msgs: [(initial, text)].
    Animate: H.chat("#id", t, step)."""
    out, top = "", 0
    for k, (ini, text) in enumerate(msgs):
        right = k % 2 == 1
        disc = (f'<span style="flex:none;width:76px;height:76px;border-radius:50%;background:{CARD2 if k % 2 else ACC};color:{ON2};'
                f'{CENTER};font-family:var(--fd);font-weight:700;font-size:40px">{ini}</span>')
        bub = (f'<span style="background:{CARD};box-shadow:var(--shadow);border-radius:{"36px 36px 8px 36px" if right else "36px 36px 36px 8px"};'
               f'padding:22px 30px;font-family:var(--fs);font-weight:800;font-size:{size}px;line-height:1.25;color:{INK};max-width:{w - 110}px">{text}</span>')
        row = (disc + bub) if not right else (bub + disc)
        out += (f'<div class="cb" style="position:absolute;{"right" if right else "left"}:0;top:{top}px;display:flex;align-items:flex-end;gap:18px;'
                f'transform-origin:{"100%" if right else "0%"} 100%">{row}</div>')
        top += int(size * 1.25 * (1 + len(text) // 26)) + 44 + gap
    return f'<div id="{cid}" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{top}px">{out}</div>'


def cells(cid, cx, y, n=12, cell=58, gap=10, mark="•", color=ACC):
    """A row of n input boxes that fill one by one (PIN / IC / code entry). Animate: H.cells("#id", t, d)."""
    wd = n * cell + (n - 1) * gap
    out = "".join(f'<div style="position:absolute;left:{k * (cell + gap)}px;top:0;width:{cell}px;height:{int(cell * 1.25)}px;border-radius:14px;'
                  f'background:{CARD};box-shadow:inset 0 0 0 3px {TRACK};{CENTER}"><span class="cm" style="font-family:var(--fd);font-weight:700;'
                  f'font-size:{int(cell * 0.8)}px;line-height:1;color:{color}">{mark}</span></div>' for k in range(n))
    return f'<div id="{cid}" style="position:absolute;left:{cx - wd / 2:.0f}px;top:{y}px;width:{wd}px;height:{int(cell * 1.25)}px">{out}</div>'


def rail(rid, y, n, k, label=None, w=720):
    """Tutorial progress rail: n segments, the first k-1 already full, segment k fills on cue,
    with a "LANGKAH k/n" label. Animate: H.rail("#id", t)."""
    seg = (w - (n - 1) * 12) / n
    segs = "".join(f'<div style="position:absolute;left:{j * (seg + 12):.0f}px;top:0;width:{seg:.0f}px;height:14px;border-radius:7px;background:{TRACK}">'
                   + (f'<div class="{"rk" if j == k - 1 else ""}" style="position:absolute;inset:0;border-radius:7px;background:{ACC};transform-origin:0 50%"></div>'
                      if j < k else "") + '</div>' for j in range(n))
    lab = label or f"Langkah {k}/{n}"
    return (f'<div id="{rid}" data-layout-allow-overlap style="position:absolute;left:{(1080 - w) / 2:.0f}px;top:{y}px;width:{w}px;height:70px">{segs}'
            f'<span class="cap" style="left:0;top:30px;font-size:30px;color:{ACC}">{lab}</span></div>')


def ROLL_TICKS(t0, d, n_digits, vol=0.26):
    """Soft ticks while an odometer rolls (one per digit as it lands)."""
    return [("click-soft", round(t0 + d * (0.55 + 0.45 * k / max(1, n_digits - 1)), 2), vol) for k in range(n_digits)]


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
.cam{position:absolute;inset:0;transform-origin:50% 40%}
.mk{background:linear-gradient(color-mix(in srgb,var(--acc) 38%,transparent),color-mix(in srgb,var(--acc) 38%,transparent)) no-repeat 0 92%/0% 0.42em;padding:0 0.06em}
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
  // ---- advanced devices (see the matching Python helpers)
  ring(sel, t, pct, d = 1.4, fmt = (v) => v + "%") { tl.fromTo(sel + " .rv", { strokeDashoffset: 100 }, { strokeDashoffset: 100 - pct, duration: d, ease: "power2.out" }, at(t)); H.count(sel + " .rnum", t, 0, pct, d, fmt); },
  gauge(sel, t, pct, d = 1.6) { tl.fromTo(sel + " .gv", { strokeDashoffset: 100 }, { strokeDashoffset: 100 - pct, duration: d, ease: "power3.out" }, at(t)); tl.fromTo(sel + " .nd", { rotation: -90 }, { rotation: -90 + 1.8 * pct, duration: d, ease: "back.out(1.4)" }, at(t)); },
  chart(sel, t, d = 1.8) {
    const p = document.querySelector(sel + " .ll"), dot = document.querySelector(sel + " .ld"), L = p.getTotalLength(), o = { v: 0 };
    const put = () => { const q = p.getPointAtLength(L * o.v); dot.setAttribute("cx", q.x); dot.setAttribute("cy", q.y); };
    tl.fromTo(p, { strokeDashoffset: 1 }, { strokeDashoffset: 0, duration: d, ease: "power1.inOut" }, at(t));
    tl.fromTo(o, { v: 0 }, { v: 1, duration: d, ease: "power1.inOut", immediateRender: false, onUpdate: put }, at(t)); put();
    tl.fromTo(sel + " .ld", { opacity: 0 }, { opacity: 1, duration: 0.2 }, at(t));
    tl.fromTo(sel + " .la", { opacity: 0 }, { opacity: 0.16, duration: 0.8 }, at(t) + d * 0.5);
    if (document.querySelector(sel + " .lv")) tl.fromTo(sel + " .lv", { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.4, ease: "back.out(2)" }, at(t) + d);
  },
  waffle(sel, t, d = 1.4) { tl.fromTo(sel + " .c", { opacity: 0, scale: 0.4 }, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2)", stagger: { amount: 0.5, from: "start" } }, at(t)); tl.fromTo(sel + " .f", { opacity: 0, scale: 0 }, { opacity: 1, scale: 1, duration: 0.25, ease: "back.out(2.2)", stagger: { amount: d } }, at(t) + 0.45); },
  globe(sel, t0, t1, speed = 30) {
    const svg = document.querySelector(sel + " svg"), r = +svg.dataset.r, c = +svg.dataset.o, o = { a: 0 }, R = Math.PI / 180;
    const mers = [...svg.querySelectorAll(".mer")], pins = [...svg.querySelectorAll(".pin")], sat = svg.querySelector(".sat");
    const put = () => {
      mers.forEach((m) => m.setAttribute("rx", Math.abs(r * Math.sin((+m.dataset.lon + o.a) * R)).toFixed(1)));
      pins.forEach((g) => { const la = +g.dataset.lat * R, lo = (+g.dataset.lon + o.a) * R, z = Math.cos(la) * Math.cos(lo);
        g.setAttribute("transform", `translate(${(c + r * Math.cos(la) * Math.sin(lo)).toFixed(1)} ${(c - r * Math.sin(la)).toFixed(1)})`);
        g.style.opacity = z > 0.05 ? 1 : 0; });
      if (sat) { const b = o.a * 2 * R; sat.setAttribute("cx", (c + sat.dataset.rx * Math.cos(b)).toFixed(1)); sat.setAttribute("cy", (c + sat.dataset.ry * Math.sin(b)).toFixed(1)); }
    };
    tl.fromTo(o, { a: 0 }, { a: speed * (t1 - t0), duration: t1 - t0, ease: "none", immediateRender: false, onUpdate: put }, at(t0)); put();
  },
  pins(sel, t, step = 0.25) { document.querySelectorAll(sel + " .pin").forEach((g, k) => { tl.fromTo(g.querySelector(".pc"), { attr: { r: 0 } }, { attr: { r: 16 }, duration: 0.4, ease: "back.out(3)" }, at(t) + k * step); tl.fromTo(g.querySelector(".pr"), { attr: { r: 0 }, opacity: 0.5 }, { attr: { r: 60 }, opacity: 0, duration: 1.0, ease: "power2.out" }, at(t) + k * step); }); },
  venn(sel, t) { tl.fromTo(sel + " .vc", { x: (i, el) => +el.dataset.dx * 2.2, opacity: 0 }, { x: 0, opacity: 0.9, duration: 0.9, ease: "expo.out" }, at(t)); tl.fromTo(sel + " .vl", { opacity: 0 }, { opacity: 1, duration: 0.3, stagger: 0.1 }, at(t) + 0.5); if (document.querySelector(sel + " .vm")) tl.fromTo(sel + " .vm", { opacity: 0, scale: 0.3 }, { opacity: 1, scale: 1, duration: 0.5, ease: "back.out(2)" }, at(t) + 0.9); },
  funnel(sel, t, step = 0.3) { tl.fromTo(sel + " .fl", { opacity: 0, y: -60, scaleX: 0.7 }, { opacity: 1, y: 0, scaleX: 1, duration: 0.5, ease: "expo.out", stagger: step }, at(t)); },
  flow(sel, times) {
    const segs = document.querySelectorAll(sel + " .fs"), nodes = document.querySelectorAll(sel + " .fn"), labs = document.querySelectorAll(sel + " .fb");
    times.forEach((tt, k) => { tl.fromTo(nodes[k], { opacity: 0, scale: 0.3 }, { opacity: 1, scale: 1, duration: 0.45, ease: "back.out(1.8)" }, at(tt));
      tl.fromTo(labs[k], { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.35, ease: "power2.out" }, at(tt) + 0.1);
      if (k && segs[k - 1]) tl.fromTo(segs[k - 1], { strokeDashoffset: 1 }, { strokeDashoffset: 0, duration: 0.45, ease: "power2.inOut" }, Math.max(0, at(tt) - 0.45)); });
  },
  roll(sel, t, d = 1.3) { tl.fromTo(sel + " .strip", { y: 0 }, { y: (i, el) => -(10 + +el.dataset.d) * +el.dataset.h, duration: d, ease: "power3.out", stagger: 0.1 }, at(t)); },
  orbit(sel, t, step = 0.12) { tl.fromTo(sel + " .oh", { opacity: 0, scale: 0.3 }, { opacity: 1, scale: 1, duration: 0.5, ease: "back.out(1.8)" }, at(t)); tl.fromTo(sel + " .os", { strokeDashoffset: 1 }, { strokeDashoffset: 0, duration: 0.5, ease: "power2.out", stagger: step }, at(t) + 0.3); tl.fromTo(sel + " .oc", { x: (i, el) => +el.dataset.dx, y: (i, el) => +el.dataset.dy, xPercent: -50, yPercent: -50, opacity: 0, scale: 0.3 }, { x: 0, y: 0, xPercent: -50, yPercent: -50, opacity: 1, scale: 1, duration: 0.7, ease: "expo.out", stagger: step }, at(t) + 0.3); },
  burst(sel, t) { tl.fromTo(sel + " .bp", { x: 0, y: 0, xPercent: -50, yPercent: -50, opacity: 0, scale: 0.2, rotation: 0 }, { x: (i, el) => +el.dataset.dx, y: (i, el) => +el.dataset.dy, opacity: 1, scale: 1, rotation: (i, el) => +el.dataset.r, duration: 0.9, ease: "power3.out" }, at(t)); tl.to(sel + " .bp", { opacity: 0, duration: 0.5, ease: "power1.in" }, at(t) + 0.7); },
  type(sel, t, cps = 24) { const el = document.querySelector(sel), s = el.dataset.text, o = { n: 0 }; const put = () => { el.textContent = s.slice(0, Math.round(o.n)); };
    tl.fromTo(o, { n: 0 }, { n: s.length, duration: s.length / cps, ease: "none", immediateRender: false, onUpdate: put }, at(t)); put(); },
  mark(sel, t, d = 0.45) { tl.fromTo(sel + " .mk", { backgroundSize: "0% 0.42em" }, { backgroundSize: "100% 0.42em", duration: d, ease: "power2.inOut", stagger: 0.15 }, at(t)); },
  wipe(sel, t, d = 0.55) { tl.fromTo(sel, { clipPath: "inset(0% 100% 0% 0%)" }, { clipPath: "inset(0% 0% 0% 0%)", duration: d, ease: "power3.inOut" }, at(t)); },
  draw(sel, t, d = 0.8) { tl.fromTo(sel, { strokeDashoffset: 1 }, { strokeDashoffset: 0, duration: d, ease: "power2.inOut" }, at(t)); },
  tap(sel, t) { tl.fromTo(sel + " .td", { opacity: 0, scale: 0.4 }, { opacity: 1, scale: 1, duration: 0.18, ease: "power2.out" }, at(t)); tl.fromTo(sel + " .tr", { opacity: 0.9, scale: 0.5 }, { opacity: 0, scale: 1.9, duration: 0.6, ease: "power2.out" }, at(t) + 0.08); tl.to(sel + " .td", { opacity: 0, duration: 0.25 }, at(t) + 0.45); },
  chat(sel, t, step = 0.6) { tl.fromTo(sel + " .cb", { opacity: 0, scale: 0.5, y: 40 }, { opacity: 1, scale: 1, y: 0, duration: 0.45, ease: "back.out(1.7)", stagger: step }, at(t)); },
  cells(sel, t, d = 1.0) { tl.fromTo(sel + " .cm", { opacity: 0, scale: 0.2 }, { opacity: 1, scale: 1, duration: 0.18, ease: "back.out(3)", stagger: d / 12 }, at(t)); },
  rail(sel, t) { tl.fromTo(sel + " .rk", { scaleX: 0 }, { scaleX: 1, duration: 0.6, ease: "expo.out" }, at(t)); },
  // camera on the scene's .cam layer: slow push-in, pan, or a zoom into a region
  cam(t, vars, d = 1.2, ease = "power2.inOut") { tl.to(CAM, Object.assign({ duration: d, ease }, vars), at(t)); },
};
"""


ENTER_JS = {
    "blur": 'tl.fromTo("#{w}", {{ opacity: 0, filter: "blur(16px)" }}, {{ opacity: 1, filter: "blur(0px)", duration: 0.38, ease: "power2.out" }}, 0);',
    "zoom": 'tl.fromTo("#{w}", {{ opacity: 0, scale: 1.12, filter: "blur(14px)" }}, {{ opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.42, ease: "expo.out" }}, 0);',
    "rise": 'tl.fromTo("#{w}", {{ opacity: 0, y: 160, filter: "blur(12px)" }}, {{ opacity: 1, y: 0, filter: "blur(0px)", duration: 0.45, ease: "expo.out" }}, 0);',
    "push": 'tl.fromTo("#{w}", {{ opacity: 0, x: 420, filter: "blur(10px)" }}, {{ opacity: 1, x: 0, filter: "blur(0px)", duration: 0.45, ease: "expo.out" }}, 0);',
    "iris": 'tl.fromTo("#{w}", {{ clipPath: "circle(0% at 50% 45%)" }}, {{ clipPath: "circle(75% at 50% 45%)", duration: 0.5, ease: "power3.inOut" }}, 0);',
    "wipe": 'tl.fromTo("#{w}", {{ clipPath: "inset(100% 0% 0% 0%)" }}, {{ clipPath: "inset(0% 0% 0% 0%)", duration: 0.45, ease: "power3.inOut" }}, 0);',
    "flip": 'tl.fromTo("#{w}", {{ opacity: 0, rotationY: -70, transformPerspective: 1600, filter: "blur(8px)" }}, {{ opacity: 1, rotationY: 0, filter: "blur(0px)", duration: 0.55, ease: "expo.out" }}, 0);',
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
    def __init__(self, title, starts, end, voice_dur, cuts=(), bgm_volume=0.14, no_cut_whoosh=(), theme="classic", audio=True):
        """starts: scene start times (film time, as written); end: film end (as written);
        voice_dur: length of assets/audio/voice.mp3; cuts: [(a, b)] removed from the voice
        after timing, in the as-written timeline; no_cut_whoosh: scene ids without a cut whoosh;
        theme: a THEMES name or a dict of tokens, chosen to fit the topic (see STYLE.md);
        audio=False writes no voice/music/SFX (silent galleries and tests)."""
        self.audio = audio
        self.overlays, self.main_js = [], []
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

    def overlay(self, html, js=""):
        """Raw clip HTML placed in index.html above every scene (e.g. a <video class="clip"> that stays in
        a fixed frame across several scenes), plus optional JS on the root timeline `M` (film times, no cuts)."""
        self.overlays.append(html)
        if js:
            self.main_js.append(js)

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
      <div class="stage" data-layout-allow-overflow><div id="{sid}-cam" class="cam">{sc['html']}</div></div>
    </div>
  </div>
  <script>
const T0 = {hstart};
const CAM = "#{sid}-cam";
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

        if not self.audio:
            audio = []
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

        beds = "" if not self.audio else (
            f'      <audio id="voice" class="clip" src="assets/audio/voice.mp3" data-start="0" data-duration="{self.voice_dur}" data-track-index="2" data-volume="1"></audio>\n'
            f'      <audio id="bgm" class="clip" src="assets/audio/bgm.mp3" data-start="0" data-duration="{self.end}" data-track-index="3" data-volume="{self.bgm_volume}" data-fade-out="3"></audio>\n')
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
{beds}{chr(10).join(self.overlays)}{chr(10).join(sfx_html)}
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
      const M = window.__timelines["main"];
{chr(10).join(self.main_js)}
    </script>
  </body>
</html>
"""
        open(f"{P}/index.html", "w").write(index)
        return len(self.scenes), len(audio)
