# Style: minimal-kinetic

A clean, minimal kinetic-infographic look for TikTok/Reels (1080×1920). Taken from the
*grammar* of a reference video the user gave (a creator promo with light-grey stage, red
accent numbers and white cards); never its content, logo or layout.
First used for: `syukur/` (SYUKUR, 2:12).

## Look

| Token | Value |
| --- | --- |
| Stage | radial `#FAF9F7` → `#EFEEEB` → `#E2E0DC` (soft vignette) |
| Ink | `#141414` |
| Accent (one only) | red `#E5402A`: key word, number, the "hot" node |
| Muted | `#8C8A86` for kicker/sub lines |
| Card | `#FFFFFF`, radius 40, shadow `0 26px 60px rgba(0,0,0,.10), 0 4px 12px rgba(0,0,0,.05)` |
| Display font | Oswald 700, UPPERCASE, line-height 1.0 |
| Label font | Montserrat 800, UPPERCASE, tracking .02–.03em |
| Arabic | Amiri 700 (`assets/fonts/amiri-arabic-700.woff2`) |

- Headline sizes: kicker 44–54 px (grey Montserrat), line 100–130 px, hero word 170–250 px in red.
- One idea per screen, centred; content sits around 30–65 % of the height (`.stage` shifts it down 100 px).
- Text only inside y 200–1330 px and x 90–990 px (TikTok UI); nothing below 1330 px.
- **No people or characters, ever.** Pictures are solid icons (100×100 viewBox) in white cards.

## Components (kit.py)

| Helper | What it draws |
| --- | --- |
| `line(id, text, y, size, color, font="d"/"s")` | one centred line (whole-line animations) |
| `words(id, "Allah *bagi lagi*", y, size)` | per-word line; `*word*` gets the red accent |
| `pill(id, text, y, dark, num)` | black pill / white pill with red numbered circle |
| `card(id, x, y, w, h, inner, dark)` | white (or black) rounded card |
| `icard(id, icon, cx, cy, size, label)` | icon card with optional label |
| `ICON[...]` | house, hearts, health, bowl, eye, mosque, gift, globe, scale, weight, hourglass, check, warn, moon, up, down, calendar, door, car, coins, book, goldbar, wallet, piggy, repeat, chat, target, plan |
| bars / counter | `.bar` + `H.growX`, `H.count(sel, t, from, to, d, fmt)` |

Patterns already built in `syukur/tools/build.py`: comparison bars (s01), 2×2 icon grid that
dims (s02), VS cards struck through (s03), checklist + 99 % counter (s04), numbered icon list
(s05), phone-frame card with a progress bar (s06), two stacked up/down cards (s07), tilted
3D grid of tiles behind a hero card (s09), bar chart + "+3" counter (s10), vertical
timeline with a red final node (s14), end card (s16).

## Motion

- Headlines: per-word blur-in (`H.words`), per-word rise (`"rise"`), whole-line blur (`H.line`),
  hero word punch-in from 1.8× with blur (`H.punch`). Vary them; never one entrance for all.
- Cards: tilt in from `rotationX: 38` with blur and land flat (`H.card`). Pills/icons: `H.pop`.
- Scene cuts: blur-dissolve, zoom-blur or rise-blur (`enter="blur" | "zoom" | "rise"`), scenes overlap 0.35 s.
- Landed text stays still. Motion goes to the next element; one slow drift at most (tilted grid).
- Time every reveal to the word in the voice (film times in the scene JS; the kit remaps cuts).

## Sound

- Voice: the user's own, cleaned (`pipeline/clean_voice.sh`), −16 LUFS.
- Music: calm premium ambient corporate bed (soft pads, felt-piano arpeggio, light pulse, no drums,
  no vocals, ~80 bpm), volume 0.14 under the voice, 3 s fade-out.
- SFX, subtle and few: **whoosh** when text/cards enter (0.14–0.18), **pop** when a main point lands
  (0.22–0.4), **tick** (`click-soft`, `TICKS(...)`) while a number counts up, **riser** into at most
  2–3 big reveals (`RISER(t)` starts 3.2 s before). Nothing else.

## Making a new film in this style

1. Copy `syukur/` structure: `assets/{audio,sfx,fonts}`, `tools/build.py` with your scenes.
2. In `build.py`: `film = Film(title, STARTS, end, voice_dur, cuts=..., no_cut_whoosh=...)`,
   then `film.scene(name, html=..., js=..., sfx=[...], enter=...)` per scene, then `film.write(dir)`.
3. `python3 tools/build.py .` → `npx hyperframes check` → `snapshot` → draft render for preview.
