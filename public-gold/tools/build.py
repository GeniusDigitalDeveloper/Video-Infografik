"""PUBLIC GOLD — "Simpan emas, tak perlu tunggu gaji besar". 12 scenes in the minimal-kinetic
style (templates/minimal-kinetic).

Scene times are FILM times in the final cleaned voice (assets/audio/voice.mp3, 52.8 s): pauses,
a long breath and a hum were cut before timing, so no Film(cuts=...) are needed.
Usage: python3 tools/build.py <project_dir>"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "templates", "minimal-kinetic"))
from kit import *  # noqa: E402,F401,F403

STARTS = [0, 4.16, 5.84, 10.10, 13.76, 18.20, 22.94, 28.50, 34.90, 38.92, 42.64, 46.98]
# topic = gold savings -> "gold" theme: warm black stage, ivory type, molten-gold accent; red (HOT) only for "wrong"/cross-outs
film = Film("PUBLIC GOLD", STARTS, end=55.0, voice_dur=52.8, bgm_volume=0.14, theme="gold")
scene = film.scene


def strike(sid, x, y, w):
    return f'<div id="{sid}" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:30px;border-radius:15px;background:{HOT}"></div>'


# ---------------------------------------------------------------- S01 hook (frame 0 = the question)
bars = (f'<div class="cap" style="left:60px;top:60px;font-size:34px">Gaji sekarang</div>'
        f'<div class="bar" style="left:60px;top:110px;width:500px;background:{TRACK}"></div>'
        f'<div id="s01-b1" class="bar" style="left:60px;top:110px;width:500px;background:{GREY}"></div>'
        f'<div class="cap" style="left:60px;top:190px;font-size:34px;color:{RED}">Gaji &ldquo;besar&rdquo;</div>'
        f'<div class="bar" style="left:60px;top:240px;width:500px;background:{TRACK}"></div>'
        f'<div id="s01-b2" class="bar" style="left:60px;top:240px;width:500px;background:{RED}"></div>'
        f'<div id="s01-hg" style="position:absolute;right:50px;top:70px">{ic(ICON["hourglass"], 170)}</div>')
scene("hook",
      html=pill("s01-p", "Siapa rasa…", 240, num="?", size=50) +
      words("s01-a", "Kena tunggu", 350, 120) +
      line("s01-b", "Gaji besar", 480, 180, RED) +
      words("s01-c", "Baru boleh simpan?", 690, 60, INK, font="s", cls="sm") +
      card("s01-card", 160, 850, 760, 330, bars),
      js="""
tl.fromTo("#s01-p", { scale: 0.92 }, { scale: 1, duration: 0.6, ease: "expo.out" }, 0);
H.words("#s01-a", 1.46);
H.punch("#s01-b", 2.0);
H.words("#s01-c", 2.78);
H.card("#s01-card", 3.0);
H.growX("#s01-b1", 3.3, 0.3, 0.7);
H.growX("#s01-b2", 3.5, 0.97, 1.4);
H.pop("#s01-hg", 3.34, 0.45);
tl.to("#s01-hg svg", { rotation: 180, duration: 0.6, ease: "power2.inOut" }, at(3.75));
""", sfx=[("pop", 2.02, 0.35), ("whoosh-short", 3.0, 0.12), ("pop", 3.36, 0.22)])

# ---------------------------------------------------------------- S02 salah
xmark = (f'<svg viewBox="0 0 100 100" width="170" height="170"><circle cx="50" cy="50" r="44" fill="{HOT}"/>'
         '<path d="M32 32 L68 68 M68 32 L32 68" stroke="#fff" stroke-width="11" stroke-linecap="round"/></svg>')
scene("salah",
      html=line("s02-a", "Eh,", 300, 130) +
      line("s02-b", "Salah!", 450, 240, HOT) +
      card("s02-x", 410, 780, 260, 260, f'<div class="ic">{xmark}</div>', extra=CENTER) +
      line("s02-c", "Tuan-tuan", 1100, 48, GREY, font="s", cls="sm"),
      enter="zoom",
      js="""
H.line("#s02-a", 4.16);
H.stamp("#s02-b", 4.78);
H.pop("#s02-x", 4.95, 0.5);
H.line("#s02-c", 5.22);
""", sfx=[("pop", 4.80, 0.38)])

# ---------------------------------------------------------------- S03 tak perlu tunggu gaji besar
scene("takperlu",
      html=line("s03-k", "Sebenarnya…", 240, 54, GREY, font="s", cls="sm") +
      words("s03-a", "Tak perlu tunggu", 320, 100) +
      line("s03-b", "Gaji besar", 440, 150) +
      strike("s03-x", 210, 500, 660) +
      words("s03-c", "Untuk mula simpan", 650, 60, INK, font="s", cls="sm") +
      icard("s03-gold", "goldbar", 540, 890, 280, None, 0.8) +
      line("s03-d", "Emas", 1070, 130, RED),
      enter="rise",
      js="""
H.line("#s03-k", 5.84);
H.words("#s03-a", 6.66);
H.line("#s03-b", 7.38);
tl.fromTo("#s03-x", { scaleX: 0, rotation: -6 }, { scaleX: 1, rotation: -6, duration: 0.35, ease: "power4.out" }, at(8.02));
H.dim("#s03-b", 8.2, 0.45);
H.words("#s03-c", 8.68);
H.pop("#s03-gold", 9.06, 0.5);
H.punch("#s03-d", 9.5);
""", sfx=[("whoosh-short", 8.0, 0.12), ("pop", 9.08, 0.22), ("pop", 9.52, 0.38)])


# ---------------------------------------------------------------- S04 gaji kecil pun boleh
def stack(n):
    bars = "".join(f'<div style="margin-top:-38px">{ic(ICON["goldbar"], 90)}</div>' for _ in range(n))
    return f'<div style="display:flex;flex-direction:column;align-items:center;justify-content:flex-end;height:190px">{bars}</div>'


LEVELS = [("s04-c1", 1, "Sikit", 250), ("s04-c2", 2, "Sederhana", 540), ("s04-c3", 3, "Lebih", 830)]
scene("gajikecil",
      html=words("s04-a", "Gaji kecil pun", 260, 120) +
      line("s04-b", "Boleh simpan", 390, 150, RED) +
      pill("s04-p", "Ikut kemampuan masing-masing", 620, dark=True, size=38) +
      "".join(card(cid, x - 130, 760, 260, 330,
                   stack(n) + f'<span class="lab" style="font-size:30px;color:{RED if n == 3 else INK}">{lab}</span>',
                   extra=CENTER) for cid, n, lab, x in LEVELS),
      enter="zoom",
      js="""
H.words("#s04-a", 10.10);
H.punch("#s04-b", 11.02);
H.pop("#s04-p", 12.12, 0.45);
H.card("#s04-c1", 12.48, 0.6); H.card("#s04-c2", 12.90, 0.6); H.card("#s04-c3", 13.20, 0.6);
""", sfx=[("pop", 11.04, 0.35), ("whoosh-short", 12.45, 0.12), ("pop", 13.22, 0.22)])

# ---------------------------------------------------------------- S05 serendah RM100
scene("rm100",
      html=line("s05-k", "Mula dengan serendah", 260, 54, GREY, font="s", cls="sm") +
      line("s05-n", "RM0", 350, 300, RED) +
      line("s05-a", "Saja!", 680, 120) +
      pill("s05-p", "Atau lebih", 860, dark=False, num="+", size=44) +
      icard("s05-pig", "goldcoin", 540, 1070, 200, None, 0.72),
      enter="rise",
      js="""
H.line("#s05-k", 14.28);
H.punch("#s05-n", 15.25);
H.count("#s05-n", 15.40, 0, 100, 0.9, (v) => "RM" + v);
H.bump("#s05-n", 16.32);
H.line("#s05-a", 16.26);
H.pop("#s05-p", 16.86, 0.45);
H.pop("#s05-pig", 17.48, 0.5);
""", sfx=[RISER(15.40, 0.14)] + TICKS(15.40, 0.9, 100, 20, 0.28) + [("pop", 16.30, 0.35), ("pop", 17.50, 0.2)])

# ---------------------------------------------------------------- S06 bina tabiat
scene("tabiat",
      html=line("s06-k", "Yang penting…", 250, 54, GREY, font="s", cls="sm") +
      words("s06-a", "Kita kena bina", 330, 100) +
      line("s06-b", "Tabiat", 440, 250, RED) +
      icard("s06-i1", "piggy", 270, 840, 220) + pill("s06-p1", "Menyimpan", 805, dark=True, num="1", x=420, size=46) +
      icard("s06-i2", "repeat", 270, 1100, 220) + pill("s06-p2", "Konsisten", 1065, dark=False, num="2", x=420, size=46),
      enter="blur",
      js="""
H.line("#s06-k", 18.20);
H.words("#s06-a", 19.08);
H.punch("#s06-b", 20.08);
H.pop("#s06-i1", 20.6); H.slide("#s06-p1", 20.72, 120);
H.pop("#s06-i2", 21.7); H.slide("#s06-p2", 21.80, 120);
H.spin("#s06-i2 svg", 21.7, 27.0, 360);
""", sfx=[("pop", 20.10, 0.38), ("pop", 20.74, 0.22), ("pop", 21.82, 0.22)])

# ---------------------------------------------------------------- S07 ulang → kebiasaan (habit tracker)
TICK_SVG = (f'<svg viewBox="0 0 40 40" width="44" height="44"><path d="M8 21 L17 30 L33 10" fill="none" stroke="{ON2}" '
            'stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg>')
cells = "".join(f'<div class="cell"><div class="tk">{TICK_SVG}</div></div>' for _ in range(21))
tracker = (f'<div id="s07-cap" class="cap" style="left:54px;top:40px;font-size:36px">Secara <span style="color:{RED}">konsisten</span></div>'
           f'<div style="position:absolute;left:54px;top:110px" class="grid">{cells}</div>')
scene("kebiasaan",
      html=line("s07-k", "Tabiat ni…", 240, 54, GREY, font="s", cls="sm") +
      words("s07-a", "Sesuatu yang kita *ulang*", 320, 80) +
      card("s07-card", 140, 480, 800, 440, tracker) +
      words("s07-b", "Jadi *kebiasaan*", 990, 140),
      enter="zoom",
      css=".grid{display:grid;grid-template-columns:repeat(7,80px);gap:22px}"
          f".cell{{width:80px;height:80px;border-radius:20px;background:{SOFT};position:relative}}"
          f".tk{{position:absolute;inset:0;border-radius:20px;background:{RED};display:flex;align-items:center;justify-content:center}}",
      js="""
H.line("#s07-k", 22.94);
H.words("#s07-a", 24.44);
H.card("#s07-card", 24.9);
H.line("#s07-cap", 25.78);
tl.fromTo("#s07-card .tk", { opacity: 0, scale: 0.3 }, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(1.8)", stagger: 0.1 }, at(25.4));
H.words("#s07-b", 27.60, "rise");
""", sfx=[("whoosh-short", 24.9, 0.12), ("pop", 27.62, 0.38)])

# ---------------------------------------------------------------- S08 contohnya: simpan dulu, baru belanja
flow = (f'<div id="s08-w" style="position:absolute;left:50px;top:50px">{ic(ICON["wallet"], 150)}</div>'
        f'<div id="s08-in" style="position:absolute;left:230px;top:70px;font-family:var(--fd);font-weight:700;font-size:80px;line-height:1;text-transform:uppercase;color:{INK}">Gaji masuk</div>'
        f'<div id="s08-in2" class="cap" style="left:234px;top:162px;font-size:32px;color:{GREY}">Setiap bulan</div>'
        f'<div style="position:absolute;left:50px;top:270px;width:760px;height:90px;border-radius:24px;background:{TRACK}"></div>'
        f'<div id="s08-r" style="position:absolute;left:50px;top:270px;width:200px;height:90px;border-radius:24px 0 0 24px;background:{RED};transform-origin:0 50%"></div>'
        f'<div id="s08-k" style="position:absolute;left:250px;top:270px;width:560px;height:90px;border-radius:0 24px 24px 0;background:{TONE2};transform-origin:0 50%"></div>'
        f'<span id="s08-l1" class="pill" style="position:absolute;left:50px;top:395px;font-size:36px;color:{RED}"><i class="num">1</i>Simpan</span>'
        f'<span id="s08-l2" class="pill dark" style="position:absolute;right:50px;top:395px;font-size:36px"><i class="num">2</i>Belanja</span>')
scene("contoh",
      html=pill("s08-p", "Contohnya", 240, dark=False, num="!") +
      words("s08-a", "Setiap kali gaji", 340, 110) +
      card("s08-card", 110, 520, 860, 520, flow) +
      words("s08-sub", "Asingkan *sedikit* sebelum berbelanja", 1100, 36, GREY, font="s", cls="sm"),
      enter="rise",
      js="""
H.pop("#s08-p", 28.50, 0.45);
H.words("#s08-a", 29.68);
H.card("#s08-card", 30.0);
H.pop("#s08-w", 30.16, 0.45); H.line("#s08-in", 30.3); H.line("#s08-in2", 30.6);
H.growX("#s08-r", 31.46, 1, 0.6);
H.words("#s08-sub", 32.0);
H.slide("#s08-l1", 32.72, -100);
H.growX("#s08-k", 33.66, 1, 0.7);
H.slide("#s08-l2", 33.92, 100);
""", sfx=[("whoosh-short", 30.0, 0.12), ("pop", 32.74, 0.3), ("pop", 33.94, 0.25)])

# ---------------------------------------------------------------- S09 berdisiplin
scene("disiplin",
      html=line("s09-k", "Bila dah terbiasa…", 250, 54, GREY, font="s", cls="sm") +
      icard("s09-t", "target", 540, 540, 260, None, 0.66) +
      words("s09-a", "Kita lebih", 740, 100) +
      line("s09-b", "Berdisiplin", 850, 160, RED) +
      words("s09-c", "Dalam urus kewangan", 1060, 48, INK, font="s", cls="sm"),
      enter="zoom",
      js="""
H.line("#s09-k", 34.90);
H.pop("#s09-t", 35.5, 0.5);
H.words("#s09-a", 35.80);
H.punch("#s09-b", 36.60);
H.bump("#s09-t", 36.7);
H.words("#s09-c", 37.70);
""", sfx=[("pop", 35.52, 0.2), ("pop", 36.62, 0.38)])

# ---------------------------------------------------------------- S10 lebih terancang (growth chart)
chart = "".join(f'<div id="s10-c{k}" style="position:absolute;left:{70 + k * 125}px;bottom:70px;width:90px;height:{h}px;border-radius:18px;background:{ACC if k == 4 else ACC2};transform-origin:50% 100%"></div>'
                for k, h in enumerate((80, 130, 180, 240, 310)))
chart += (f'<div style="position:absolute;left:50px;right:50px;bottom:62px;height:6px;border-radius:3px;background:{LINE}"></div>'
          f'<div id="s10-plan" style="position:absolute;right:46px;top:40px">{ic(ICON["plan"], 120)}</div>'
          f'<div id="s10-m" class="cap" style="left:60px;top:56px;font-size:36px">Masa <span style="color:{RED}">depan</span></div>')
scene("terancang",
      html=line("s10-k", "Kita nak bina kewangan", 250, 54, GREY, font="s", cls="sm") +
      words("s10-a", "Lebih *terancang*", 330, 112) +
      card("s10-chart", 160, 540, 760, 540, chart),
      enter="rise",
      js="""
H.line("#s10-k", 38.92);
H.words("#s10-a", 40.10, "rise");
H.card("#s10-chart", 40.3);
H.growY("#s10-c0", 40.6); H.growY("#s10-c1", 40.85); H.growY("#s10-c2", 41.1); H.growY("#s10-c3", 41.35); H.growY("#s10-c4", 41.62);
H.pop("#s10-plan", 40.9, 0.45);
H.line("#s10-m", 41.62);
""", sfx=[("pop", 40.38, 0.32), ("whoosh-short", 40.3, 0.12), ("pop", 41.66, 0.25)])

# ---------------------------------------------------------------- S11 jangan tunggu kaya → mula
scene("mula",
      html=line("s11-k", "Jadi,", 250, 54, GREY, font="s", cls="sm") +
      words("s11-a", "Jangan tunggu", 320, 110) +
      line("s11-b", "Kaya", 440, 200) +
      strike("s11-x", 330, 525, 420) +
      words("s11-c", "Baru nak mula", 680, 60, INK, font="s", cls="sm") +
      line("s11-d", "Mula", 330, 300, RED) +
      words("s11-e", "Dengan apa yang kita", 690, 64, INK, font="s", cls="sm") +
      line("s11-f", "Mampu", 790, 220) +
      icard("s11-ok", "check", 540, 1130, 150, None, 0.8),
      enter="blur",
      js="""
H.line("#s11-k", 42.64);
H.words("#s11-a", 43.26);
H.line("#s11-b", 43.76);
H.words("#s11-c", 43.76);
tl.fromTo("#s11-x", { scaleX: 0, rotation: -6 }, { scaleX: 1, rotation: -6, duration: 0.3, ease: "power4.out" }, at(44.2));
H.out("#s11-k", 44.68); H.out("#s11-a", 44.68); H.out("#s11-b", 44.68); H.out("#s11-x", 44.68); H.out("#s11-c", 44.84);
H.punch("#s11-d", 44.88);
H.words("#s11-e", 45.32);
H.punch("#s11-f", 46.20);
H.pop("#s11-ok", 46.40, 0.5);
""", sfx=[RISER(44.88, 0.14), ("whoosh-short", 44.2, 0.1), ("pop", 44.90, 0.4), ("pop", 46.24, 0.3)])

# ---------------------------------------------------------------- S12 CTA: Public Gold, DM saya
cta = (f'<div id="s12-gold" style="display:flex">{ic(ICON["goldstack"], 220)}</div>'
       f'<div id="s12-s" style="font-family:var(--fs);font-weight:800;font-size:40px;letter-spacing:0.03em;text-transform:uppercase;color:{INK};margin-top:10px">Simpanan emas di</div>'
       f'<div id="s12-pg" style="font-family:var(--fd);font-weight:700;font-size:130px;line-height:1.05;text-transform:uppercase;color:{RED}">Public Gold</div>')
dm = (f'<div class="row" style="top:960px"><span id="s12-dm" class="pill dark" style="font-size:60px;padding:20px 44px;gap:22px">'
      f'{ic(ICON["chat"], 70, "var(--pills-fg)")}DM saya</span></div>')
scene("cta",
      html=words("s12-a", "Nak tahu lebih lanjut?", 250, 84) +
      card("s12-card", 140, 390, 800, 500, cta, extra=CENTER) +
      dm +
      words("s12-b", "InsyaAllah saya bantu terangkan", 1110, 42, GREY, font="s", cls="sm"),
      enter="zoom",
      js="""
H.words("#s12-a", 46.98);
H.card("#s12-card", 47.9);
H.pop("#s12-gold", 48.2, 0.5);
H.line("#s12-s", 48.40);
H.punch("#s12-pg", 49.36);
H.stamp("#s12-dm", 50.24);
tl.to("#s12-dm", { rotation: 0, duration: 0.4, ease: "power2.out" }, at(50.6));
H.words("#s12-b", 51.02);
H.floaty("#s12-gold", 49.0, 54.6, 8, 2.2);
""", sfx=[("whoosh-short", 47.9, 0.12), ("pop", 49.38, 0.38), ("pop", 50.26, 0.3)])


n_scenes, n_sfx = film.write(sys.argv[1])
print("scenes", n_scenes, "sfx", n_sfx)
