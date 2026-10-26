# Video-Infografik

Repo for turning the user's voice recordings into 2D **infographic animation** videos for
TikTok (1080×1920) with HyperFrames. The user writes in Bahasa Melayu; reply in Bahasa Melayu.

## The user's standing rules (apply to every video)

1. **Voice only.** Use the user's own voice from the recording; ignore the original visuals.
   Never replace the voice with TTS. **Exception the user asked for (pg-tutorial v7):** when a recording shows the
   speaker talking to camera, the user may want that original footage kept full-frame behind the infographic in
   the voiced parts (overlay `<video>` at z-index 0, dark top/bottom scrim, dark theme, text in the sky and on the
   body, never over the face; cover burned-in titles with a clean sky patch). Grade that footage to a bright, soft
   "studio light" look (ffmpeg eq/curves/colortemperature, see pg-tutorial REVIEW) and put ONE fixed scrim in the
   index between footage and scenes (never per scene: per-scene scrims double and flash during entrances); text
   over bright sky gets a dark glass backing. Ask if unsure; default is infographic only.
2. **No drawn people, no characters, no 3D.** (Real speaker footage only under the exception in rule 1.) Only 2D infographic: big moving text, icons, cards,
   charts, counters, timelines. (Rejected so far: flat scenes with characters, 3D cartoon.)
3. **Clean the voice**: shorten pauses, cut repeated words/phrases and fillers
   ("aaa", "emm", "eee", "haa", "okey" used as filler). Keep the original voice, no effects.
4. **Big key-point text** inside the TikTok safe zone (y 200–1330, x 90–990), not full captions.
5. **Music**: calm, premium, ambient-corporate bed, low under the voice (volume ≈ 0.14).
6. **SFX subtle, never overdone**: whoosh when text enters, pop when a main point lands,
   tick when a number counts up, riser before an important reveal.
7. **Preview first.** Show a draft render (`-q draft`) and wait for approval; render the
   final quality only when the user says so. **Final = smooth 4K:** `npx hyperframes@0.8.198 render -q delivery
   --resolution portrait-4k --fps 60 --video-frame-format png -o renders/<Film>-4K60.mp4`; any slowed footage is
   first motion-interpolated to 60 fps (`pipeline/slow_tutorial_60.py`) so nothing stutters.
8. **Colour follows the topic, never a fixed palette.** A template is a grammar (type, cards,
   motion), not a colour scheme: pick the palette that makes *this* talk look best and most
   powerful (`Film(..., theme=...)`, see the theme table in `templates/minimal-kinetic/STYLE.md`):
   gold/savings/investment → black + gold; calm religious → ivory + emerald + soft gold;
   hell/punishment/warning → red ("ember", or a single scene with `scene(..., theme="ember")`);
   tech/health/knowledge → blue/teal; general → classic grey + red. Objects keep their real
   colour: **gold bars and coins are always gold** (yellow–brown tones, flat 2D), never black or red.
   Red stays available in every theme for "wrong", cross-outs and danger (`HOT`).
   Say in REVIEW.md which palette was chosen and why.
9. **Every film is new and more impressive than the last.** Never rebuild the same scenes
   (icon-card pop-ups, bar charts, pill lists) film after film. Read `templates/PLAYBOOK.md`
   (the infographic brain) and `FILMS.md` (what earlier films used) before storyboarding, then
   pick devices from what the voice says: stats, rings, gauges, line charts, pictograms, globe,
   maps, venn, funnel, flow, odometer, orbit, bursts, camera moves, HyperFrames registry blocks.
   Hard rules there: storyboard table first, ≥6 device families per minute-long film, no device
   twice in a row, basics ≤30 %, a signature "wow" every ~30 s, ≥3 devices the previous film did
   not use, only numbers the speaker said. New device ideas go into the kit + gallery + playbook.
10. **Silent parts → footage + explanation.** When the recording has a stretch with no voice (e.g. a screen-recorded
   tutorial: open the website, log in, register…), keep that footage small inside a phone frame (crop to the
   screen; play it slower than the raw recording, ~75 % speed, so every tap is easy to follow) and explain every step beside it with animated text (`rail` k/n, step number,
   bullet notes timed to the action; see PLAYBOOK rule 9 and `pg-tutorial/`). There, make the music clearly
   louder (a brighter track, ≈ −19 LUFS with SFX) and the SFX more present so it never feels silent;
   under the voice the music stays low (≈ 15 dB below the voice).
11. When the user sends a **style reference** (link or video), copy its *style grammar*
   (palette, type, components, motion, transitions), never its content, logo or layout,
   and save it as a new template (below).

## Layout

| Path | What |
| --- | --- |
| `templates/<style>/` | one folder per approved style: `STYLE.md` (the grammar) + `kit.py` (components, icons, motion helpers, project writer) |
| `pipeline/` | voice pipeline: download, transcribe, pauses, fillers, clean, music (see `pipeline/README.md`) |
| `templates/PLAYBOOK.md` | **the infographic brain**: variety rules, meaning → device map, camera/transitions, registry blocks, kit devices, backlog |
| `templates/minimal-kinetic/gallery/` | silent gallery of every advanced kit device (`gallery.jpg` = visual reference; rebuild = regression test) |
| `FILMS.md` | log of every film: theme, devices, signature (read before a new film, add a row after) |
| `<film>/` | one HyperFrames project per video (e.g. `syukur/`); `tools/build.py` holds that film's scenes |

### Style library

| Style | Folder | Status | Example |
| --- | --- | --- | --- |
| minimal-kinetic | `templates/minimal-kinetic/` | approved direction (preview stage); palette per topic via themes | `syukur/` (classic), `public-gold/` (gold), `pg-tutorial/` (gold, tutorial) |

Add a row for every new style the user gives.

## Workflow for a new video

1. Download the recording (Drive: `drive.usercontent.google.com/download?id=…&confirm=t`).
2. `pipeline/`: transcribe → find pauses/repeats → cut → find + cut fillers → clean → music.
   Save `TRANSKRIP.md` in the film folder.
3. Scaffold: `npx hyperframes@0.8.198 init <film> --example blank --resolution portrait --non-interactive --skip-transcribe`,
   copy SFX from the hyperframes media-use bundle into `<film>/assets/sfx/` (whoosh, whoosh-short, pop, click-soft, riser + CREDITS.md),
   fonts into `<film>/assets/fonts/`.
4. Storyboard (rule 9): beats → meaning → device table in `REVIEW.md`, checked against
   `FILMS.md` and `templates/PLAYBOOK.md`; search the registry (`npx hyperframes@0.8.198 catalog <words>`).
   Choose the palette from the topic (rule 8), then write `<film>/tools/build.py` with the chosen
   template's `kit.py` (`Film(..., theme=...)`, `scene`, helpers); use the colour tokens
   (`INK`, `ACC`, `HOT`, `TRACK`…), never hex literals, and time every reveal to the spoken word.
5. `python3 tools/build.py .` → `npx hyperframes check --json` (fix all) → `npx hyperframes snapshot --at …`
   and look at the frames → draft render to `<film>/preview/` (git-ignored) → send it to the user.
6. Write `<film>/REVIEW.md` (storyboard, creative calls, what was measured, weakest parts), add the
   film's row to `FILMS.md`. Commit and push.

## Adding a new style template

1. Get frames from the reference (uploaded file: `ffmpeg -vf fps=2`; TikTok link: open
   `https://www.tiktok.com/player/v1/<video_id>` in Playwright and screenshot; yt-dlp is blocked).
2. Write down the grammar as numbers: palette hex, fonts/weights/sizes, components, layout zone,
   entrances/transitions, pacing, SFX.
3. Create `templates/<style>/STYLE.md` + `kit.py` (start from an existing kit), add it to the table above.

## Environment gotchas

- Render on this machine is CPU only: a 2:15 draft takes ~4 min; snapshots are fast; a 4K60 final is much slower (run it in the background).
- `minterpolate` drops a few frames per clip: encode each step separately with `-frames:v <exact count>` (see `pipeline/slow_tutorial_60.py`).
- `faster-whisper` + PyAV 19: pass a numpy array, not a path (see `pipeline/transcribe.py`).
- Whisper never writes fillers; find them acoustically (`pipeline/find_fillers.py`).
- No HeyGen account: music comes from local MusicGen (`pipeline/musicgen.py`, ~2.5 min / 29 s).
- GSAP on SVG `<g>` gives wrong transform origins; animate HTML wrappers instead.
- Gradient accent text (`.acc`, background-clip) does not paint children that move; put the class on
  each moving glyph (see `odometer`).
- Light ↔ dark theme change between scenes: hard-edge entrance (`iris`/`wipe`), or the contrast check fails.
- Dash-drawn SVG strokes: no round caps (a hidden round cap still paints a dot; lint flags it).
