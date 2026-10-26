# Video-Infografik

2D infographic animation videos made from the creator's own voice with
[HyperFrames](https://hyperframes.heygen.com). No people, no characters: moving text,
icons, cards, charts.

- `templates/PLAYBOOK.md` — the infographic brain: variety rules, meaning → device map, registry blocks.
- `templates/` — reusable styles (`STYLE.md` + `kit.py` + `gallery/`). Current: **minimal-kinetic** (palette per topic).
- `FILMS.md` — log of every film's theme and devices.
- `pipeline/` — voice pipeline: transcribe, cut pauses/repeats/fillers, clean, music.
- `syukur/` — first film (SYUKUR) in the minimal-kinetic style.
- `public-gold/` — simpan emas tanpa tunggu gaji besar (Public Gold), minimal-kinetic.
- `pg-tutorial/` — cara mula simpan emas GAP Public Gold: tutorial 8 langkah (bahagian senyap → teks animasi).
- `CLAUDE.md` — rules and workflow for Claude Code.

Build a film: `python3 syukur/tools/build.py syukur && cd syukur && npx hyperframes@0.8.198 preview`.
