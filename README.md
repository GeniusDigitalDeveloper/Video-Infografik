# Video-Infografik

2D infographic animation videos made from the creator's own voice with
[HyperFrames](https://hyperframes.heygen.com). No people, no characters: moving text,
icons, cards, charts.

- `templates/` — reusable styles (`STYLE.md` + `kit.py`). Current: **minimal-kinetic**.
- `pipeline/` — voice pipeline: transcribe, cut pauses/repeats/fillers, clean, music.
- `syukur/` — first film (SYUKUR) in the minimal-kinetic style.
- `public-gold/` — simpan emas tanpa tunggu gaji besar (Public Gold), minimal-kinetic.
- `CLAUDE.md` — rules and workflow for Claude Code.

Build a film: `python3 syukur/tools/build.py syukur && cd syukur && npx hyperframes@0.8.198 preview`.
