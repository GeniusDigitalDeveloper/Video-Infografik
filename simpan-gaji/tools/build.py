"""SIMPAN GAJI: "Gaji masuk, hujung bulan duit pergi mana?" — the speaker's own footage (studio-light grade, same
cuts as the voice, 60 fps) behind the infographic, with full-screen infographic cutaways that open by shrinking the
speaker into a round "face bubble" at the top (signature move) and close by growing it back. minimal-kinetic kit,
new "midnight" theme (navy + mint + amber; gold objects stay gold).

Times are written in the ORIGINAL recording timeline; CUTS (the pauses removed from the voice and the footage)
remap them onto assets/audio/voice.mp3 (65.354 s). Index-level tweens (footage, scrim) use film.rm().
Usage: python3 tools/build.py <project_dir>"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "templates", "minimal-kinetic"))
from kit import *  # noqa: E402,F401,F403

CUTS = [(5.76, 6.02), (9.30, 10.30), (12.86, 13.18), (20.48, 20.72)]
STARTS = [0, 6.0, 10.62, 13.18, 20.72, 24.10, 31.20, 36.40, 40.90, 44.30, 48.90, 56.60, 62.90]
END = 68.7
# topic = salary / money habits; the user wants a palette unlike the gold films -> "midnight"
# bgm volume 1.0: assets/audio/bgm.mp3 is pre-mixed low under the voice
film = Film("SIMPAN GAJI", STARTS, end=END, voice_dur=65.354, cuts=CUTS, bgm_volume=1.0, theme="midnight",
            no_cut_whoosh=[f"s{i:02d}" for i in range(1, len(STARTS) + 1)])
scene = film.scene
SFX_DUR.update({"whoosh-air": 1.536, "whoosh-short": 0.575, "ping-hit": 1.04, "key-press": 0.432, "typing": 1.54,
                "riser-tail": 3.432, "sparkle": 1.80, "chime-hit": 2.16, "impact-bass-1": 2.116, "glitch-3": 3.096})
NXT = {t: STARTS[k + 1] if k + 1 < len(STARTS) else END for k, t in enumerate(STARTS)}


def RISE(reveal_t, vol=0.12):
    """riser-tail.mp3 crests at its end: start it so the crest lands on the reveal."""
    return ("riser-tail", round(reveal_t - 3.3, 2), vol)


def AIR(t, vol=0.16):
    return ("whoosh-air", round(t - 0.25, 2), vol)


# ---------------------------------------------------------------- the speaker's footage (index, z-index 0) + one fixed scrim
film.overlay('      <video id="spk" class="clip" src="assets/video/speaker.mp4" data-start="0" data-duration="66.9" data-track-index="18" '
             'muted playsinline style="position:absolute;left:0;top:0;width:1080px;height:1920px;object-fit:cover;z-index:0;'
             'transform-origin:0 0"></video>\n')
film.overlay('      <div id="scrim" style="position:absolute;left:0;top:0;width:1080px;height:1920px;z-index:0;pointer-events:none;'
             'background:linear-gradient(180deg,rgba(3,8,24,0.55) 0%,rgba(3,8,24,0.28) 22%,rgba(3,8,24,0) 34%,rgba(3,8,24,0) 50%,'
             'rgba(3,8,24,0.34) 60%,rgba(3,8,24,0.60) 100%)"></div>\n')
ON_FOOTAGE = (".bgfill{background:transparent!important}"
              ".row{filter:drop-shadow(0 3px 12px rgba(0,0,0,0.65))}"
              ".glass{background:rgba(6,12,32,0.62);padding:10px 34px 12px;border-radius:28px}")

# ---------------------------------------------------------------- cutaways: speaker shrinks into a face bubble
# The cutaway's stage fill has a round hole (CSS mask driven by --hx/--hy/--hr) that shrinks from full screen onto
# the face while the footage (index) scales into it, so the face rides inside the bubble to the top; at the end both
# grow back and the next speaker scene takes over. Face (eyes) at (540, 790) in the frame.
FACE = (540, 790)
BUB = (540, 330, 140)  # bubble centre x, y and radius on screen
S_ = 0.55              # footage scale inside the bubble
TX, TY = BUB[0] - FACE[0] * S_, BUB[1] - FACE[1] * S_
D_IN, D_OUT = 0.8, 0.6


def hole_css(sid):
    m = "radial-gradient(circle var(--hr) at var(--hx) var(--hy),transparent 98.5%,#000 100%)"
    return (f"#{sid}-wrap{{--hx:{FACE[0]}px;--hy:{FACE[1]}px;--hr:1300px}}"
            f".bgfill{{-webkit-mask:{m};mask:{m}}}"
            ".bring{position:absolute;border-radius:50%;left:calc(var(--hx) - var(--hr) - 9px);top:calc(var(--hy) - var(--hr) - 109px);"
            "width:calc(var(--hr) * 2 + 18px);height:calc(var(--hr) * 2 + 18px);border:7px solid var(--acc);"
            "box-shadow:0 0 34px color-mix(in srgb,var(--acc) 55%,transparent),inset 0 0 24px rgba(0,0,0,0.35)}")


def cutaway(name, t0, html, js, sfx, enter="blur"):
    """A full-screen infographic scene (t0 .. next start) that opens/closes on the face bubble."""
    k = len(film.scenes) + 1
    sid = f"s{k:02d}"
    t1 = NXT[t0]
    f0, f1 = film.rm(t0), film.rm(t1)
    # two phases so the edge of the shrinking footage never shows: (1) the hole closes onto the face while the footage
    # stays full-frame, (2) hole and footage shrink/move together (the hole always fits inside the footage).
    r_mid, p1 = 300, 0.38
    hole = (f'tl.fromTo("#{sid}-wrap", {{ "--hr": "1300px", "--hy": "{FACE[1]}px" }}, {{ "--hr": "{r_mid}px", duration: {p1}, ease: "power2.in" }}, {f0} - T0);\n'
            f'tl.to("#{sid}-wrap", {{ "--hr": "{BUB[2]}px", "--hy": "{BUB[1]}px", duration: {D_IN - p1}, ease: "power2.out" }}, {f0 + p1} - T0);\n'
            f'tl.to("#{sid}-wrap", {{ "--hr": "{r_mid}px", "--hy": "{FACE[1]}px", duration: {D_OUT - 0.25}, ease: "power2.in" }}, {f1 - D_OUT} - T0);\n'
            f'tl.to("#{sid}-wrap", {{ "--hr": "1300px", duration: 0.25, ease: "power2.out" }}, {f1 - 0.25} - T0);\n'
            f'tl.to("#{sid}-wrap .stage", {{ opacity: 0, duration: 0.3, ease: "power1.in" }}, {f1 - D_OUT} - T0);\n')
    film.main_js.append(
        f'M.fromTo("#spk", {{ x: 0, y: 0, scale: 1 }}, {{ x: {TX:.1f}, y: {TY:.1f}, scale: {S_}, duration: {D_IN - p1}, ease: "power2.out", immediateRender: false }}, {f0 + p1:.3f});\n'
        f'M.to("#spk", {{ x: 0, y: 0, scale: 1, duration: {D_OUT - 0.25}, ease: "power2.in" }}, {f1 - D_OUT:.3f});\n'
        f'M.to("#scrim", {{ opacity: 0, duration: 0.5 }}, {f0});\nM.to("#scrim", {{ opacity: 1, duration: 0.5 }}, {f1 - D_OUT:.3f});')
    sfx = sfx + [("whoosh-air", round(t0 - 0.1, 2), 0.16), ("whoosh-air", round(t1 - D_OUT - 0.15, 2), 0.12)] \
        if (t1 - D_OUT - 0.15) > 0 else sfx
    scene(name, enter=enter, css=hole_css(sid), html='<div class="bring" data-layout-ignore></div>' + html, js=hole + js, sfx=sfx)


def speaker(name, html, js, sfx, enter="blur", css=""):
    scene(name, enter=enter, css=ON_FOOTAGE + css, html=html, js=js, sfx=sfx)


def txt(tid, text, x, y, size=34, color=INK, font="s", extra=""):
    fam = "var(--fd)" if font == "d" else "var(--fs)"
    return (f'<div id="{tid}" style="position:absolute;left:{x}px;top:{y}px;font-family:{fam};font-weight:{700 if font == "d" else 800};'
            f'font-size:{size}px;line-height:1.1;text-transform:uppercase;letter-spacing:0.02em;color:{color};{extra}">{text}</div>')


def gline(lid, text, y, size=110):
    """Accent (gradient) line on a dark glass backing: the glass sits on the outer span, the gradient on the inner one."""
    return (f'<div class="row" style="top:{y}px"><span id="{lid}" class="ln glass" style="font-family:var(--fd);font-size:{size}px">'
            f'<span class="acc" style="color:{ACC}">{text}</span></span></div>')


def flap(fid, text, y, size=150, tw=None, gap=12):
    """Split-flap board (airport style): one dark tile per letter; animate with flapRun("#id", t)."""
    tw = tw or int(size * 0.74)
    th = int(size * 1.18)
    n = len(text)
    x0 = (1080 - (n * tw + (n - 1) * gap)) / 2
    tiles = ""
    for k, ch in enumerate(text):
        if ch == " ":
            continue
        tiles += (f'<div class="ft" style="position:absolute;left:{x0 + k * (tw + gap):.0f}px;top:0;width:{tw}px;height:{th}px;border-radius:16px;'
                  f'background:linear-gradient(180deg,{CARD} 0%,{CARD} 49.5%,var(--stage3) 50%,{SOFT} 50.5%,{SOFT} 100%);'
                  f'box-shadow:0 14px 30px rgba(0,0,0,0.45),inset 0 0 0 2px rgba(94,242,192,0.14);{CENTER}">'
                  f'<span class="fp acc" data-c="{ch}" style="font-family:var(--fd);font-weight:700;font-size:{size}px;line-height:1;color:{ACC}">{ch}</span></div>')
    return f'<div id="{fid}" style="position:absolute;left:0;top:{y}px;width:1080px;height:{th}px">{tiles}</div>'


FLAP_JS = """
const flapRun = (sel, t, cycles = 7, step = 0.045) => {
  document.querySelectorAll(sel + " .fp").forEach((el, k) => {
    const fin = el.dataset.c, S = "AEKMRSTUZBOGNHWLP", seq = [];
    for (let j = 0; j < cycles; j++) seq.push(S[(k * 5 + j * 3) % S.length]);
    seq.push(fin);
    const o = { v: 0 }, put = () => { el.textContent = seq[Math.min(seq.length - 1, Math.floor(o.v))]; };
    tl.fromTo(el.parentNode, { opacity: 0, rotationX: -90, transformPerspective: 900 }, { opacity: 1, rotationX: 0, duration: 0.32, ease: "back.out(2)" }, at(t) + k * 0.05);
    tl.fromTo(o, { v: 0 }, { v: seq.length - 0.5, duration: cycles * step + k * 0.07, ease: "none", immediateRender: false, onUpdate: put }, at(t) + k * 0.05);
    put();
  });
};
"""

GOLDBAR = ic(ICON["goldbar"], 96)
CART = ('<path d="M6 14 L20 14 L30 62 L80 62 L90 28 L26 28" fill="none" stroke="currentColor" stroke-width="9" stroke-linejoin="round"/>'
        '<circle cx="36" cy="80" r="8"/><circle cx="74" cy="80" r="8"/>')
PLANE = '<path d="M6 46 L94 8 L70 92 L48 62 L80 22 L40 56 Z"/>'
SHIELD = '<path d="M50 6 L88 20 L88 48 C88 72 70 88 50 96 C30 88 12 72 12 48 L12 20 Z"/>'

# ---------------------------------------------------------------- S01 hook (speaker): "Saya nak tanya satu soalan… gaji masuk"
# The recording's own burned-in intro title is removed from the footage (tools/remove_title.py); this is the new intro.
toast = (f'<div style="position:absolute;left:28px;top:26px;width:104px;height:104px;border-radius:30px;background:{ACC};{CENTER}">'
         f'{ic(ICON["bank"], 64, ON2)}</div>'
         + txt("s01-n1", "Gaji dah masuk", 158, 30, 46, INK, "d")
         + txt("s01-n2", "Akaun bank · baru sahaja", 160, 88, 28, GREY)
         + f'<div id="s01-ck" style="position:absolute;right:30px;top:42px;width:72px;height:72px">{ic(ICON["check"], 72, ACC)}</div>')
speaker("hook", css=".qchip{background:var(--acc);padding:12px 30px;border-radius:999px;filter:none}",
        html=line("s01-k", "Satu soalan", 130, 44, ON2, font="s", cls="sm qchip") +
        words("s01-a", "Siapa dah", 225, 104, cls="glass") +
        words("s01-b", "*bekerja*?", 335, 124) +
        f'<div id="s01-t" class="card" style="left:90px;top:940px;width:900px;height:156px;background:{CARD}">{toast}</div>' +
        line("s01-c", "Setiap bulan", 1130, 50, INK, font="s", cls="sm"),
        js="""
H.pop("#s01-k", 0.10, 0.5);
H.line("#s01-a", 2.06);
H.punch("#s01-b", 3.08);
H.line("#s01-c", 4.04);
tl.fromTo("#s01-t", { opacity: 0, y: -90, scale: 0.92 }, { opacity: 1, y: 0, scale: 1, duration: 0.55, ease: "back.out(1.7)" }, at(4.40));
H.pop("#s01-ck", 4.90, 0.4);
""", sfx=[("ping-hit", 3.10, 0.16), ("whoosh-short", 4.32, 0.08), ("ping-hit", 4.90, 0.22)])

# ---------------------------------------------------------------- S02 cutaway: month-end, the balance line dives
cutaway("bulan",
        6.0,
        html=words("s02-a", "Bila *hujung bulan*…", 420, 84) +
        card("s02-card", 90, 540, 900, 540,
             txt("s02-y", "Baki akaun", 50, 36, 30, GREY) +
             linechart("s02-l", 50, 100, 800, 360, [100, 92, 80, 71, 58, 44, 31, 18, 6], color=HOT, end_label="?",
                       xlabels=("Awal bulan", "", "Hujung bulan"))) +
        line("s02-q", "Duit pergi mana?", 1110, 104, ACC),
        js="""
H.words("#s02-a", 6.84);
H.card("#s02-card", 6.70);
H.chart("#s02-l", 7.00, 1.3);
H.punch("#s02-q", 7.90);
H.shake("#s02-q", 7.96);
""", sfx=[("glitch-3", 7.88, 0.07), ("ping-hit", 7.92, 0.18)])

# ---------------------------------------------------------------- S03 (speaker): "Duit pergi mana ya? Cuba komen…"
comment = (f'<div style="position:absolute;left:30px;top:24px;width:88px;height:88px;border-radius:50%;background:{ACC2};{CENTER}">'
           f'{ic(ICON["chat"], 50, ON2)}</div>'
           f'<div style="position:absolute;left:144px;top:30px;right:120px;height:76px;border-radius:38px;background:{SOFT};'
           f'display:flex;align-items:center;padding:0 28px;font-family:var(--fs);font-weight:800;font-size:34px;color:{INK}">'
           f'<span id="s03-v" data-text="Saya pernah rasa!"></span>'
           f'<span style="display:inline-block;width:4px;height:38px;margin-left:4px;background:{ACC}"></span></div>'
           f'<div id="s03-s" style="position:absolute;right:26px;top:30px;width:76px;height:76px;border-radius:50%;background:{ACC};{CENTER}">'
           f'{ic(PLANE, 40, ON2)}</div>')
speaker("komen",
        html=gline("s03-a", "Duit pergi mana?", 150, 104) +
        words("s03-b", "Pernah rasa _macam ni_?", 300, 66, cls="glass") +
        f'<div id="s03-c" class="card" style="left:90px;top:960px;width:900px;height:136px;background:{CARD}">{comment}</div>' +
        line("s03-d", "Komen di bawah ↓", 1130, 46, INK, font="s", cls="sm"),
        js="""
H.line("#s03-b", 11.32);
H.mark("#s03-b", 12.20);
H.card("#s03-c", 10.62, 0.6);
H.type("#s03-v", 11.10, 16);
H.pop("#s03-s", 12.50, 0.35);
H.line("#s03-d", 11.64);
""", sfx=[("whoosh-short", 10.58, 0.08), ("typing", 11.12, 0.10), ("ping-hit", 12.52, 0.16)])

# ---------------------------------------------------------------- S04 cutaway: not the income, it's the way you save (venn)
cutaway("masalah",
        13.18,
        html=words("s04-a", "Masalahnya *bukan*", 420, 80) +
        f'<div class="row" style="top:540px"><span id="s04-b" class="ln" style="position:relative;font-family:var(--fd);font-size:96px;color:{GREY}">'
        f'Tak cukup pendapatan<span id="s04-x" style="position:absolute;left:-12px;right:-12px;top:50%;height:12px;margin-top:-6px;border-radius:6px;'
        f'background:{HOT};transform-origin:0 50%"></span></span></div>' +
        venn("s04-v", 540, 920, r=190, left="Cara<br>simpan", right="Diri<br>kita", mid="Sesuai") +
        words("s04-c", "Belum jumpa cara yang *sesuai*", 1150, 54, font="s", cls="sm"),
        js="""
H.words("#s04-a", 14.08);
H.line("#s04-b", 15.28);
H.growX("#s04-x", 15.80, 1, 0.45);
H.dim("#s04-b", 16.40, 0.4);
H.venn("#s04-v", 18.22);
H.words("#s04-c", 17.56);
H.bump("#s04-v .vm", 19.30);
""", sfx=[("key-press", 15.82, 0.22), RISE(19.18, 0.12), ("ping-hit", 19.16, 0.24)])

# ---------------------------------------------------------------- S05 (speaker): "cuba ubah cara kita menyimpan" (split-flap board)
speaker("ubah",
        html=words("s05-k", "Kalau selalu jadi macam ni…", 130, 46, INK, font="s", cls="sm glass") +
        flap("s05-f", "UBAH", 200, size=130) +
        flap("s05-g", "CARA SIMPAN", 370, size=66, gap=8),
        js=FLAP_JS + """
H.line("#s05-k", 20.82);
flapRun("#s05-f", 22.80);
flapRun("#s05-g", 23.50, 6, 0.04);
""", sfx=[("typing", 22.82, 0.10), ("typing", 23.52, 0.08), ("ping-hit", 23.70, 0.18)])

# ---------------------------------------------------------------- S06 cutaway: money in the bank -> temptation gauge -> "BELI!"
tags = [("s06-t1", "Sale!", 80, 620, -8), ("s06-t2", "Baru", 830, 600, 7), ("s06-t3", "Promo", 92, 830, -5)]
tag_html = "".join(f'<span id="{i}" class="pill" style="position:absolute;left:{x}px;top:{y}px;font-size:36px;transform:rotate({r}deg);'
                   f'background:{ACC2};color:{ON2}">{t}</span>' for i, t, x, y, r in tags)
cutaway("bank",
        24.10,
        html=f'<div id="s06-i" style="position:absolute;left:118px;top:424px">{ic(ICON["bank"], 88, INK)}</div>' +
        words("s06-a", "Duit dalam *bank*", 430, 76) +
        gauge("s06-g", 540, 900, r=270, width=46, lo="Tahan", hi="Tergoda", color=HOT) + tag_html +
        line("s06-b", "Mudah tergoda", 1010, 64, INK, font="s", cls="sm") +
        f'<div class="row" style="top:1090px"><span id="s06-s" class="ln" style="font-family:var(--fd);font-size:128px;color:{HOT};'
        f'display:inline-flex;align-items:center;gap:22px"><span style="display:inline-flex;color:{HOT}">{ic(CART, 112, HOT)}</span>Beli!</span></div>',
        js="""
H.pop("#s06-i", 24.90, 0.45);
H.words("#s06-a", 25.02);
H.pop("#s06-g", 25.70, 0.5);
H.gauge("#s06-g", 26.40, 88, 1.4);
H.line("#s06-b", 26.50);
H.pop("#s06-t1", 28.44, 0.4); H.pop("#s06-t2", 28.70, 0.4); H.pop("#s06-t3", 29.00, 0.4);
H.stamp("#s06-s", 29.62);
H.shake("#s06-g", 29.66);
""", sfx=[("key-press", 28.46, 0.16), ("key-press", 28.72, 0.16), ("key-press", 29.02, 0.16),
          ("impact-bass-1", 29.62, 0.16), ("ping-hit", 29.64, 0.16)])

# ---------------------------------------------------------------- S07 (speaker): "simpan emas… gram demi gram" (gold-bar strip fills)
slots = ""
for k in range(14):
    x, y = 105 + (k % 7) * 126, 950 + (k // 7) * 104
    slots += (f'<div class="gs" style="position:absolute;left:{x}px;top:{y}px;width:114px;height:92px;border-radius:20px;'
              f'border:3px dashed {TRACK};background:rgba(6,12,32,0.45)"></div>'
              f'<div class="gb" style="position:absolute;left:{x + 9}px;top:{y - 6}px;width:96px;height:96px">{GOLDBAR}</div>')
speaker("emas",
        html=words("s07-a", "Mula simpan *emas*", 150, 96, cls="glass") +
        words("s07-b", "Lebih _bersemangat_", 300, 66, cls="glass") +
        f'<div id="s07-s">{slots}</div>' +
        line("s07-c", "Gram demi gram", 1175, 54, ACC2, font="s", cls="sm"),
        js="""
H.line("#s07-a", 31.82);
H.line("#s07-b", 33.50);
H.mark("#s07-b", 33.90);
tl.fromTo("#s07-s .gs", { opacity: 0, scale: 0.8 }, { opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2)", stagger: 0.03 }, at(34.10));
tl.fromTo("#s07-s .gb", { opacity: 0, y: -70, scale: 0.6 }, { opacity: 1, y: 0, scale: 1, duration: 0.4, ease: "back.out(2.2)", stagger: 0.11 }, at(34.80));
H.line("#s07-c", 34.88);
""", sfx=[("sparkle", 34.80, 0.14), ("key-press", 34.88, 0.14), ("key-press", 35.46, 0.14), ("ping-hit", 36.30, 0.14)])

# ---------------------------------------------------------------- S08 cutaway: the more you collect, the line climbs (camera push)
cutaway("tambah",
        36.40,
        html=words("s08-a", "Lagi banyak *kumpul*", 420, 84) +
        f'<div id="s08-z" style="position:absolute;inset:0;transform-origin:50% 60%">' +
        card("s08-card", 90, 540, 900, 540,
             txt("s08-y", "Simpanan emas", 50, 36, 30, GREY) +
             f'<div id="s08-gb" style="position:absolute;right:40px;top:16px;width:84px;height:84px">{ic(ICON["goldbar"], 84)}</div>' +
             linechart("s08-l", 50, 110, 800, 350, [4, 9, 12, 20, 26, 37, 45, 60, 78], end_label="↑",
                       xlabels=("Gram", "", "Gram"))) + "</div>" +
        burst("s08-x", 890, 700, n=12, radius=170, shape="spark", color=ACC2, size=34) +
        line("s08-b", "Simpanan bertambah", 1110, 84, ACC),
        js="""
H.words("#s08-a", 36.90);
H.card("#s08-card", 36.80);
H.chart("#s08-l", 37.10, 2.3);
tl.fromTo("#s08-z", { scale: 1 }, { scale: 1.05, duration: 3.0, ease: "sine.inOut" }, at(37.0));
H.burst("#s08-x", 39.45);
H.punch("#s08-b", 39.52);
""", sfx=[("sparkle", 39.42, 0.14), ("ping-hit", 39.54, 0.2)])

# ---------------------------------------------------------------- S09 (speaker): "Asingkan duit simpanan dahulu setiap kali gaji" (payslip tear)
perf = f'border-left:5px dashed {TRACK}'
slip = (f'<div id="s09-m" class="card" style="left:90px;top:940px;width:600px;height:200px;background:{CARD};border-radius:36px 0 0 36px">'
        + txt("s09-m1", "Slip gaji", 44, 40, 34, GREY)
        + txt("s09-m2", "Belanja", 44, 92, 64, INK, "d")
        + "</div>"
        f'<div id="s09-t" class="card" style="left:690px;top:940px;width:300px;height:200px;background:{ACC};border-radius:0 36px 36px 0;{perf};'
        f'transform-origin:0% 100%;{CENTER}">'
        + f'<span style="font-family:var(--fs);font-weight:800;font-size:30px;letter-spacing:0.03em;text-transform:uppercase;color:{ON2}">① Dulu</span>'
        + f'<span style="font-family:var(--fd);font-weight:700;font-size:56px;text-transform:uppercase;color:{ON2}">Simpan</span></div>')
speaker("asing",
        html=words("s09-a", "Asingkan *simpanan*", 150, 92, cls="glass") +
        line("s09-b", "Terlebih dahulu", 300, 70, ACC2, cls="glass") + slip +
        line("s09-c", "Setiap kali gaji masuk", 1175, 46, INK, font="s", cls="sm"),
        js="""
H.line("#s09-a", 40.90);
H.card("#s09-m", 41.10, 0.6); H.card("#s09-t", 41.10, 0.6);
H.punch("#s09-b", 41.92);
tl.to("#s09-t", { x: 40, y: -40, rotation: 9, duration: 0.5, ease: "back.out(2)" }, at(42.00));
H.line("#s09-c", 42.36);
H.dim("#s09-m", 42.60, 0.55);
""", sfx=[("whoosh-short", 41.06, 0.08), ("key-press", 42.00, 0.22), ("ping-hit", 42.02, 0.18)])

# ---------------------------------------------------------------- S10 cutaway: goals + means -> part of it into gold (funnel)
chip = lambda cid, t, x: (f'<span id="{cid}" class="pill" style="position:absolute;left:{x}px;top:540px;font-size:38px">'
                          f'<span style="display:inline-flex">{ic(ICON["check"], 44, ACC)}</span>{t}</span>')
cutaway("tukar",
        44.30,
        html=words("s10-a", "Kalau *sesuai* dengan", 420, 76) +
        chip("s10-c1", "Matlamat", 150, ) + chip("s10-c2", "Kemampuan", 560) +
        funnel("s10-f", 540, 640, ["Gaji", "Simpanan", "Emas"], w0=860, w1=360, h=110, colors=[INK, ACC2, ACC]) +
        f'<div id="s10-g" style="position:absolute;left:480px;top:1030px;width:120px;height:120px">{ic(ICON["goldbar"], 120)}</div>' +
        burst("s10-x", 540, 1090, n=12, radius=190, shape="spark", color=ACC2, size=30) +
        line("s10-b", "Tukar sebahagian kepada emas", 1165, 52, INK, font="s", cls="sm"),
        js="""
H.words("#s10-a", 44.60);
H.pop("#s10-c1", 44.82, 0.45); H.pop("#s10-c2", 45.56, 0.45);
H.funnel("#s10-f", 46.40, 0.45);
H.line("#s10-b", 46.98);
H.pop("#s10-g", 47.84, 0.55); H.burst("#s10-x", 47.86);
""", sfx=[("key-press", 44.84, 0.16), ("key-press", 45.58, 0.16), RISE(47.84, 0.12), ("sparkle", 47.80, 0.14), ("ping-hit", 47.86, 0.2)])

# ---------------------------------------------------------------- S11 (speaker): gold helps you diversify + stay disciplined, not wasteful
benefit = lambda bid, n, t, y: (f'<div id="{bid}" class="card" style="left:110px;top:{y}px;width:860px;height:104px;background:{CARD};'
                                f'display:flex;align-items:center;gap:24px;padding:0 30px">'
                                f'<span style="flex:none;width:64px;height:64px;border-radius:50%;background:{ACC};{CENTER};font-family:var(--fd);'
                                f'font-weight:700;font-size:40px;color:{ON2}">{n}</span>'
                                f'<span style="font-family:var(--fd);font-weight:700;font-size:54px;text-transform:uppercase;color:{INK}">{t}</span></div>')
speaker("disiplin",
        html=words("s11-a", "*Emas* bantu kita", 150, 96, cls="glass") +
        benefit("s11-b1", 1, "Pelbagaikan simpanan", 900) + benefit("s11-b2", 2, "Lebih berdisiplin", 1022) +
        f'<div class="row" style="top:290px"><span id="s11-c" class="ln glass" style="font-family:var(--fd);font-size:74px;color:{INK};'
        f'display:inline-flex;align-items:center;gap:18px"><span style="display:inline-flex">{ic(SHIELD, 70, ACC)}</span>Tak mudah '
        f'<span style="position:relative;color:{HOT}">boros<span id="s11-x" style="position:absolute;left:-8px;right:-8px;top:52%;height:10px;'
        f'border-radius:5px;background:{HOT};transform-origin:0 50%"></span></span></span></div>',
        js="""
H.line("#s11-a", 49.20);
H.card("#s11-b1", 50.32, 0.6);
H.card("#s11-b2", 53.70, 0.6);
H.line("#s11-c", 54.44);
H.growX("#s11-x", 55.40, 1, 0.4);
""", sfx=[("ping-hit", 51.12, 0.16), ("ping-hit", 53.72, 0.16), ("key-press", 55.42, 0.2)])

# ---------------------------------------------------------------- S12 cutaway: "spend or save?" — a seesaw that tips both ways
pan = lambda pid, icon_html, label, x, col: (
    f'<div id="{pid}" class="pan" style="position:absolute;left:{x}px;top:0;width:260px;height:320px;transform-origin:50% 0">'
    f'<div style="position:absolute;left:126px;top:0;width:8px;height:70px;background:{GREY}"></div>'
    f'<div class="card" style="left:0;top:70px;width:260px;height:240px;background:{CARD};{CENTER};box-shadow:var(--shadow),inset 0 0 0 4px {col}">'
    f'{icon_html}<span style="font-family:var(--fd);font-weight:700;font-size:54px;text-transform:uppercase;color:{col};margin-top:8px">{label}</span></div></div>')
cutaway("tanya",
        56.60,
        html=words("s12-a", "Ada duit *lebih*?", 420, 92) +
        f'<div id="s12-sw" style="position:absolute;left:230px;top:640px;width:620px;height:20px;border-radius:10px;background:{INK};transform-origin:50% 50%">'
        + pan("s12-p1", f'<span style="display:inline-flex;color:{HOT}">{ic(CART, 110, HOT)}</span>', "Belanja", -130, HOT)
        + pan("s12-p2", ic(ICON["goldstack"], 120), "Simpan", 490, ACC) + "</div>"
        f'<div id="s12-pv" style="position:absolute;left:490px;top:650px;width:100px;height:110px;background:{TONE2};'
        f'clip-path:polygon(50% 0,100% 100%,0 100%)"></div>' +
        line("s12-b", "Atau", 1080, 60, GREY, font="s", cls="sm") +
        line("s12-c", "Komen jawapan anda!", 1160, 64, ACC),
        js="""
H.words("#s12-a", 58.26);
H.rise("#s12-pv", 58.90, 0.5);
H.growX("#s12-sw", 59.00, 1, 0.6);
tl.fromTo("#s12-sw .pan", { opacity: 0 }, { opacity: 1, duration: 0.3 }, at(59.20));
tl.to("#s12-sw", { rotation: -9, duration: 0.7, ease: "back.out(1.6)" }, at(59.80));
tl.to("#s12-sw .pan", { rotation: 9, duration: 0.7, ease: "back.out(1.6)" }, at(59.80));
H.line("#s12-b", 60.68);
tl.to("#s12-sw", { rotation: 9, duration: 0.8, ease: "back.out(1.6)" }, at(61.36));
tl.to("#s12-sw .pan", { rotation: -9, duration: 0.8, ease: "back.out(1.6)" }, at(61.36));
H.punch("#s12-c", 61.10);
""", sfx=[("key-press", 59.82, 0.16), ("ping-hit", 61.12, 0.18), ("key-press", 61.38, 0.16)])

# ---------------------------------------------------------------- S13 CTA (speaker): "nak belajar simpan emas? DM saya"
dm = (f'<div id="s13-r" style="position:absolute;left:-14px;top:-14px;right:-14px;bottom:-14px;border-radius:70px;border:5px solid {ACC}"></div>'
      f'<span style="display:inline-flex">{ic(PLANE, 74, ON2)}</span>'
      f'<span style="font-family:var(--fd);font-weight:700;font-size:96px;text-transform:uppercase;color:{ON2}">DM saya</span>')
speaker("cta",
        html=words("s13-a", "Nak belajar", 150, 74, cls="glass") +
        gline("s13-b", "Simpan emas?", 270, 116) +
        f'<div id="s13-d" style="position:absolute;left:220px;top:950px;width:640px;height:140px;border-radius:70px;background:{ACC};'
        f'display:flex;align-items:center;justify-content:center;gap:24px;box-shadow:0 24px 60px rgba(0,0,0,0.5)">{dm}</div>' +
        line("s13-c", "InsyaAllah saya bantu", 1150, 50, INK, font="s", cls="sm"),
        js="""
H.line("#s13-a", 63.04);
H.punch("#s13-b", 63.60);
tl.fromTo("#s13-d", { opacity: 0, y: 80, scale: 0.7 }, { opacity: 1, y: 0, scale: 1, duration: 0.6, ease: "back.out(1.8)" }, at(64.74));
tl.fromTo("#s13-r", { opacity: 0.9, scale: 1 }, { opacity: 0, scale: 1.25, duration: 1.1, ease: "power2.out", repeat: 2, repeatDelay: 0.3 }, at(65.1));
H.line("#s13-c", 65.30);
H.floaty("#s13-d", 65.6, 68.4, 8, 2.2);
""", sfx=[("whoosh-short", 64.68, 0.08), ("chime-hit", 64.78, 0.16), ("ping-hit", 66.30, 0.1)])

# cut sounds into the speaker scenes that follow a cutaway are the cutaway's own "whoosh-air" out; the first scene has none
n_scenes, n_sfx = film.write(sys.argv[1])
print("scenes", n_scenes, "sfx", n_sfx)
