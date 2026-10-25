---
name: video-infografik
description: Make or edit a 2D infographic animation video (TikTok 1080x1920) from the user's own voice recording with HyperFrames, in one of the saved style templates, or save a new style the user sends as a reference. Use for any request like "edit video ni guna HyperFrames", "buat infografik", "guna voice aku", "tiru style video ni", "simpan template".
---

# Video infografik

Read `CLAUDE.md` at the repo root first: it holds the user's standing rules (voice only, no
people, no 3D, cut pauses/repeats/fillers, safe-zone text, calm music, subtle SFX, preview
before final) and the workflow. Then:

- New video: follow "Workflow for a new video" in `CLAUDE.md`, the voice steps in
  `pipeline/README.md`, and the chosen style's `templates/<style>/STYLE.md` + `kit.py`.
  `syukur/tools/build.py` is a complete worked example of the `minimal-kinetic` kit.
- New style reference: follow "Adding a new style template" in `CLAUDE.md`; copy the
  grammar, never the content.
- Also load the HyperFrames skills (`/hyperframes`, `/hyperframes-cli`, `/media-use`) for the
  render contract when they are installed (`npx hyperframes init` installs them).
- Colour: pick the theme that fits the topic (gold → black + gold, religious → emerald,
  punishment/warning → ember red, tech/health → ocean, general → classic); gold objects are
  always gold. Never default to red/black just because the template example used it.
- Stop at a draft preview and wait; final render only when the user approves.
