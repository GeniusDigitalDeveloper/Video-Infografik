"""Device gallery: one silent scene per advanced device in kit.py, across the colour themes.
It is the visual reference for templates/PLAYBOOK.md and the regression test for the kit.
Numbers on screen are sample data, not facts.
Usage: python3 tools/build.py <project_dir>   (then: npx hyperframes@0.8.198 snapshot --at ...)"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from kit import *  # noqa: E402,F401,F403

D = 4.5
STARTS = [round(k * D, 2) for k in range(13)]
film = Film("DEVICE GALLERY", STARTS, end=len(STARTS) * D, voice_dur=0, theme="gold", audio=False)
scene = film.scene
T = lambda k, dt=0.0: round(STARTS[k] + dt, 2)  # noqa: E731

# 1 ring: a share of a whole (gold)
scene("ring",
      html=line("g1-k", "Contoh data · ring", 230, 46, GREY, font="s", cls="sm") +
      words("g1-a", "Yang *mula simpan*", 300, 100) +
      ring("g1-r", 540, 760, r=230, width=44, label="Daripada kita") +
      typer("g1-t", "Jangan tunggu esok.", 1110, 52),
      js=f"""
H.words("#g1-a", {T(0, 0.3)});
H.pop("#g1-r", {T(0, 0.6)}, 0.5); H.ring("#g1-r", {T(0, 0.8)}, 70, 1.6);
H.type("#g1-t", {T(0, 2.4)}, 22);
""", sfx=[])

# 2 gauge: a level / risk / score (ocean)
scene("gauge", theme="ocean", enter="push",
      html=line("g2-k", "Contoh data · gauge", 230, 46, GREY, font="s", cls="sm") +
      words("g2-a", "Tahap *risiko*", 300, 120) +
      gauge("g2-g", 540, 820, r=300, lo="Rendah", hi="Tinggi") +
      line("g2-n", "82%", 900, 130, ACC),
      js=f"""
H.line("#g2-k", {T(1, 0.1)}); H.words("#g2-a", {T(1, 0.3)});
H.pop("#g2-g", {T(1, 0.6)}, 0.5); H.gauge("#g2-g", {T(1, 0.9)}, 82, 1.8);
H.count("#g2-n", {T(1, 0.9)}, 0, 82, 1.8, (v) => v + "%"); H.line("#g2-n", {T(1, 0.9)});
""", sfx=[])

# 3 line chart: a trend over time (gold) with a slow camera push
scene("trend", enter="iris",
      html=line("g3-k", "Contoh data · line chart", 230, 46, GREY, font="s", cls="sm") +
      words("g3-a", "Nilai *naik*", 300, 130) +
      card("g3-card", 110, 500, 860, 640,
           linechart("g3-l", 60, 90, 740, 440, [10, 14, 12, 19, 17, 26, 24, 33, 38, 47], end_label="+370%",
                     xlabels=("2017", "2020", "2023", "2026"))),
      js=f"""
H.line("#g3-k", {T(2, 0.1)}); H.words("#g3-a", {T(2, 0.3)});
H.card("#g3-card", {T(2, 0.5)}); H.chart("#g3-l", {T(2, 0.9)}, 2.0);
H.cam({T(2, 0.4)}, {{ scale: 1.06 }}, 3.8, "none");
""", sfx=[])

# 4 waffle: "x out of 100" (emerald)
scene("waffle", theme="emerald", enter="wipe",
      html=line("g4-k", "Contoh data · pictogram", 230, 46, GREY, font="s", cls="sm") +
      words("g4-a", "*3* daripada 10", 300, 120) +
      waffle("g4-w", 175, 500, cols=10, rows=10, filled=30, cell=60, gap=14) +
      words("g4-b", "Orang _konsisten_ simpan", 1270 - 100, 48, INK, font="s", cls="sm"),
      js=f"""
H.line("#g4-k", {T(3, 0.1)}); H.words("#g4-a", {T(3, 0.3)});
H.waffle("#g4-w", {T(3, 0.5)}, 1.3);
H.words("#g4-b", {T(3, 2.3)}); H.mark("#g4-b", {T(3, 2.8)});
""", sfx=[])

# 5 globe: worldwide / everyone / scale (ocean)
scene("globe", theme="ocean", enter="zoom",
      html=line("g5-k", "Contoh · globe", 230, 46, GREY, font="s", cls="sm") +
      words("g5-a", "Seluruh *dunia*", 300, 120) +
      globe("g5-g", 540, 800, r=270, pins=[(3, 101), (25, 55), (51, 0), (40, -74), (-33, 151), (35, 139)]),
      js=f"""
H.line("#g5-k", {T(4, 0.1)}); H.words("#g5-a", {T(4, 0.3)});
H.pop("#g5-g", {T(4, 0.4)}, 0.6); H.globe("#g5-g", {T(4, 0.0)}, {T(5, 0.4)}, 40); H.pins("#g5-g", {T(4, 1.0)}, 0.25);
H.cam({T(4, 0.5)}, {{ scale: 1.08, y: -20 }}, 3.6, "sine.inOut");
""", sfx=[])

# 6 venn: where two ideas meet (classic)
scene("venn", theme="classic", enter="flip",
      html=line("g6-k", "Contoh · venn", 230, 46, GREY, font="s", cls="sm") +
      words("g6-a", "Ilmu + amal", 300, 120) +
      venn("g6-v", 540, 790, r=250, left="Ilmu", right="Amal", mid="Berkat") +
      line("g6-b", "= Berkat", 1110, 90, ACC),
      js=f"""
H.line("#g6-k", {T(5, 0.1)}); H.words("#g6-a", {T(5, 0.3)});
H.venn("#g6-v", {T(5, 0.6)}); H.punch("#g6-b", {T(5, 2.0)});
""", sfx=[])

# 7 funnel: narrowing / escalation (ember, a punishment-type beat)
scene("funnel", theme="ember", enter="rise",
      html=line("g7-k", "Contoh · funnel", 230, 46, GREY, font="s", cls="sm") +
      words("g7-a", "Dosa *bertimbun*", 300, 120) +
      funnel("g7-f", 540, 520, ["Lalai", "Biasa", "Ketagih", "Binasa"], w0=880, w1=320, h=130),
      js=f"""
H.line("#g7-k", {T(6, 0.1)}); H.words("#g7-a", {T(6, 0.3)});
H.funnel("#g7-f", {T(6, 0.7)}, 0.4); H.shake("#g7-f", {T(6, 2.6)});
""", sfx=[])

# 8 flow: steps of a process (emerald), zig-zag path
scene("flow", theme="emerald", enter="push",
      html=line("g8-k", "Contoh · aliran proses", 230, 46, GREY, font="s", cls="sm") +
      words("g8-a", "4 langkah", 300, 120) +
      flow("g8-f", [(270, 560, "plan", "Niat"), (810, 700, "repeat", "Usaha"), (270, 900, "moon", "Doa"), (810, 1060, "check", "Tawakal")], size=160),
      js=f"""
H.line("#g8-k", {T(7, 0.1)}); H.words("#g8-a", {T(7, 0.3)});
H.flow("#g8-f", [{T(7, 0.7)}, {T(7, 1.4)}, {T(7, 2.1)}, {T(7, 2.8)}]);
""", sfx=[])

# 9 odometer: a big amount that rolls in (gold)
scene("odometer", enter="wipe",
      html=line("g9-k", "Contoh data · odometer", 230, 46, GREY, font="s", cls="sm") +
      words("g9-a", "Simpanan 10 tahun", 320, 80) +
      odometer("g9-o", "RM12,500", 470, size=210) +
      pill("g9-p", "Sikit-sikit, lama-lama jadi bukit", 800, dark=True, size=38),
      js=f"""
H.line("#g9-k", {T(8, 0.1)}); H.words("#g9-a", {T(8, 0.3)});
H.line("#g9-o", {T(8, 0.6)}); H.roll("#g9-o", {T(8, 0.6)}, 1.6);
H.pop("#g9-p", {T(8, 2.1)}, 0.45);
""", sfx=[])

# 10 orbit: one idea with many parts (ocean)
hub = f'<span style="font-family:var(--fd);font-weight:700;font-size:64px;line-height:1;text-transform:uppercase">Tabiat</span>'
scene("orbit", theme="ocean", enter="iris",
      html=line("g10-k", "Contoh · orbit / radial", 230, 46, GREY, font="s", cls="sm") +
      words("g10-a", "Satu tabiat, *6 kesan*", 300, 96) +
      orbit("g10-o", 540, 800, ["Disiplin", "Tenang", "Simpanan", "Fokus", "Sihat", "Yakin"], rx=330, ry=300, hub=hub),
      js=f"""
H.line("#g10-k", {T(9, 0.1)}); H.words("#g10-a", {T(9, 0.3)});
H.orbit("#g10-o", {T(9, 0.6)}, 0.14);
""", sfx=[])

# 11 burst: a celebration / payoff (gold coins)
scene("burst", enter="blur",
      html=line("g11-k", "Contoh · burst", 230, 46, GREY, font="s", cls="sm") +
      burst("g11-b", 540, 640, n=18, radius=430, shape="coin", size=64) +
      line("g11-a", "Berjaya!", 540, 220, ACC) +
      words("g11-c", "Mula _hari ini_", 840, 70),
      js=f"""
H.line("#g11-k", {T(10, 0.1)});
H.burst("#g11-b", {T(10, 0.5)}); H.punch("#g11-a", {T(10, 0.5)});
H.words("#g11-c", {T(10, 1.4)}); H.mark("#g11-c", {T(10, 1.9)});
""", sfx=[])

# 12 app tutorial: progress rail + phone mock + tap + typed field (emerald)
scr = (f'<div style="position:absolute;left:28px;top:150px;width:388px;font-family:var(--fs);font-weight:800;font-size:28px;'
       f'text-transform:uppercase;color:{GREY}">Kod pengenalan</div>'
       f'<div style="position:absolute;left:28px;top:190px;width:388px;height:60px;border-radius:16px;background:{CARD};'
       f'box-shadow:inset 0 0 0 3px {ACC};display:flex;align-items:center;padding:0 18px;font-family:var(--fs);font-weight:800;'
       f'font-size:30px;color:{ACC}"><span id="g12-v" data-text="PG01234567"></span></div>'
       f'<div id="g12-b" style="position:absolute;left:28px;top:300px;width:388px;height:76px;border-radius:38px;background:{ACC};'
       f'{CENTER};font-family:var(--fs);font-weight:800;font-size:32px;text-transform:uppercase;color:{ON2}">Daftar</div>' + tap("g12-t", 222, 338))
scene("tutorial", theme="emerald", enter="wipe",
      html=rail("g12-r", 140, 6, 3) + words("g12-a", "Contoh · *tutorial app*", 220, 84) +
      phone("g12-ph", 540, 360, 480, 760, scr, url="contoh.com.my"),
      js=f"""
H.rail("#g12-r", {T(11, 0.2)}); H.words("#g12-a", {T(11, 0.3)});
H.rise("#g12-ph", {T(11, 0.5)}); H.type("#g12-v", {T(11, 1.1)}, 20); H.pop("#g12-b", {T(11, 1.8)}, 0.4); H.tap("#g12-t", {T(11, 2.6)});
""", sfx=[])

# 13 questions + code entry: chat stack and input cells (ocean)
scene("chat", theme="ocean", enter="push",
      html=line("g13-k", "Contoh · chat + kotak input", 230, 46, GREY, font="s", cls="sm") +
      chatstack("g13-c", 160, 330, [("A", "Macam mana nak mula?"), ("B", "Perlu modal besar ke?")]) +
      cells("g13-p", 540, 820, 6, 100, 16, "•") + line("g13-b", "Masukkan PIN", 990, 60),
      js=f"""
H.line("#g13-k", {T(12, 0.1)}); H.chat("#g13-c", {T(12, 0.3)}, 0.6);
H.cells("#g13-p", {T(12, 1.5)}, 1.0); H.line("#g13-b", {T(12, 1.6)});
""", sfx=[])

n_scenes, n_sfx = film.write(sys.argv[1])
print("scenes", n_scenes)
