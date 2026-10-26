# Style: minimal-kinetic

A clean, minimal kinetic-infographic look for TikTok/Reels (1080×1920). Taken from the
*grammar* of a reference video the user gave (a creator promo with light-grey stage, red
accent numbers and white cards); never its content, logo or layout. Its colours were only the
first theme (`classic`): the palette now follows each film's topic.
Used for: `syukur/` (SYUKUR, 2:12, classic), `public-gold/` (0:55, gold).

## Look

The grammar (type, cards, pills, icons, motion) is fixed; **the colours are not**. Every colour is a
CSS variable from a theme, and each film picks the theme that fits its topic, so the same kit can
look like molten gold, a calm mosque or a warning siren. Choose for beauty and power, not habit.

### Themes (`kit.THEMES`, `Film(..., theme="name")`, per scene `scene(..., theme="name")`)

| Theme | Use for | Stage | Text | Accent |
| --- | --- | --- | --- | --- |
| `classic` | general advice, motivation (`syukur/`) | light grey `#FAF9F7→#E2E0DC` | black `#141414` | red `#E5402A` |
| `gold` | gold, savings, investment, money, luxury (`public-gold/`) | warm black `#2E261A→#0B0907` | ivory `#FFF6E0` | molten gold `#F2C14E` + gradient |
| `emerald` | calm religious / spiritual, gratitude, prayer | ivory `#FBF8F0→#E3DBC8` | deep green `#0F3B2E` | emerald `#0E7A55`, soft gold `#B8862B` |
| `gold-light` | gold topics when a bright look is wanted (`pg-tutorial/`) | cream/champagne `#FFFDF7→#EEDFBE` | dark brown `#2A2014` | deep gold `#A87512` + gradient |
| `ember` | hell, punishment, sin, warning, danger | charcoal red `#2B1512→#0A0505` | warm white | fire red `#FF4A2E` + gradient |
| `ocean` | tech, health, knowledge, trust | cool light `#F7FAFD→#D9E4EF` | navy `#0F1E33` | blue `#1E6BFF`, teal `#14B8A6` |
| `midnight` | money habits, salary, budgeting, fintech; great over speaker footage (`simpan-gaji/`) | midnight navy `#17254F→#050A1C` | ice white `#F2F7FF` | mint `#5EF2C0` + gradient, amber `#FFB547` |

- A talk can change mood: keep the film theme and switch only the scene that needs it
  (e.g. an `emerald` religious talk with an `ember` scene about the punishment).
- New topic, none fits? Pass a dict of tokens (same keys as `THEMES["classic"]`) for a custom palette.
- Python tokens for film scripts: `INK, ACC, ACC2, HOT, GREY, CARD, CARD2, ON2, CUT, TRACK, SOFT, LINE, TONE2`
  (`RED` is an alias of `ACC` for old scripts). Never write hex colours in a film script.
- `HOT` is the alert red in every theme: "salah", cross-out strokes, danger.
- **Real objects keep their real colour.** Gold ingots/coins (`goldbar`, `goldstack`, `goldcoin`) are
  always drawn in flat 2D gold tones (`G1–G5`: `#FFF3C4 #F9D86B #E9B43C #C08A25 #8F6418`), in any theme.
- Accent words take the theme gradient when it has one (`gold`, `ember`), else flat accent.

### Fixed parts

| Token | Value |
| --- | --- |
| Card | theme `card`, radius 40, theme shadow (dark themes add a thin accent hairline) |
| Display font | Oswald 700, UPPERCASE, line-height 1.0 |
| Label font | Montserrat 800, UPPERCASE, tracking .02–.03em |
| Arabic | Amiri 700 (`assets/fonts/amiri-arabic-700.woff2`) |

- Headline sizes: kicker 44–54 px (grey Montserrat), line 100–130 px, hero word 170–250 px in the accent.
- One idea per screen, centred; content sits around 30–65 % of the height (`.stage` shifts it down 100 px).
- Text only inside y 200–1330 px and x 90–990 px (TikTok UI); nothing below 1330 px.
- **No people or characters, ever.** Pictures are solid icons (100×100 viewBox) in theme cards.

## Components (kit.py)

| Helper | What it draws |
| --- | --- |
| `line(id, text, y, size, color, font="d"/"s")` | one centred line (whole-line animations) |
| `words(id, "Allah *bagi lagi*", y, size)` | per-word line; `*word*` gets the accent |
| `pill(id, text, y, dark, num)` | strong pill / plain pill with an accent numbered circle (colours from the theme) |
| `card(id, x, y, w, h, inner, dark)` | white (or black) rounded card |
| `icard(id, icon, cx, cy, size, label)` | icon card with optional label |
| `ICON[...]` | house, hearts, health, bowl, eye, mosque, gift, globe, scale, weight, hourglass, check, warn, moon, up, down, calendar, door, car, coins, book, wallet, piggy, repeat, chat, target, plan; gold (always gold): goldbar, goldstack, goldcoin |
| bars / counter | `.bar` + `H.growX`, `H.count(sel, t, from, to, d, fmt)` |

**Advanced devices** (ring, gauge, linechart, waffle, globe, venn, funnel, flow, odometer, orbit,
burst, typer, marker highlight, mask wipe, stroke draw, scene camera `H.cam`, entrances
push/iris/wipe/flip): see `templates/PLAYBOOK.md` §6 and `gallery/gallery.jpg`. Pick devices from
the playbook's meaning → device map; the patterns below are examples, not a menu to repeat.

Patterns already built in `syukur/tools/build.py`: comparison bars (s01), 2×2 icon grid that
dims (s02), VS cards struck through (s03), checklist + 99 % counter (s04), numbered icon list
(s05), phone-frame card with a progress bar (s06), two stacked up/down cards (s07), tilted
3D grid of tiles behind a hero card (s09), bar chart + "+3" counter (s10), vertical
timeline with a red final node (s14), end card (s16).

## Motion

- Headlines: per-word blur-in (`H.words`), per-word rise (`"rise"`), whole-line blur (`H.line`),
  hero word punch-in from 1.8× with blur (`H.punch`). Vary them; never one entrance for all.
- Cards: tilt in from `rotationX: 38` with blur and land flat (`H.card`). Pills/icons: `H.pop`.
- Scene cuts: `enter="blur" | "zoom" | "rise" | "push" | "iris" | "wipe" | "flip"`, scenes overlap 0.35 s;
  rotate them, and use `iris`/`wipe` when the theme changes between light and dark.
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
2. In `build.py`: `film = Film(title, STARTS, end, voice_dur, cuts=..., no_cut_whoosh=..., theme=...)`,
   then `film.scene(name, html=..., js=..., sfx=[...], enter=...)` per scene, then `film.write(dir)`.
3. `python3 tools/build.py .` → `npx hyperframes check` → `snapshot` → draft render for preview.
