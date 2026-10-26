# Infographic playbook (the brain)

Read this before storyboarding **any** film. A template (`templates/<style>/`) is only a grammar:
type, cards, motion, colour tokens. It is **not** a list of scenes to repeat. Every film gets its
own visual ideas, chosen from what the voice says, and should look more impressive than the last.
The user's words: *"jangan setiap video letak benda yang sama (pop-up kotak, graph bar) — advance
lagi, lebih cantik, lebih gah: statistik, chart, bentuk global, apa saja."*

Visual reference for the kit devices: `templates/minimal-kinetic/gallery/gallery.jpg`
(source: `gallery/tools/build.py`, silent, 11 devices × 5 themes).

## 1. Hard rules for variety

1. **Storyboard first.** Before writing `build.py`, put a table in the film's `REVIEW.md`:
   `beat | words said | meaning type (§3) | device | why this device | wow?`. Pick the device
   from the meaning, not from the last film.
2. **Many families.** A ~1 min film uses at least **6 different device families** (§3 rows);
   a 2 min film at least 8.
3. **No repeats inside a film.** The same device at most twice per film, never in two
   consecutive scenes; the same scene entrance never three times in a row.
4. **Basic devices are fallbacks.** Icon card pop-ups, plain bar charts, pill lists and checklist
   cards together are at most ~30 % of the scenes.
5. **A signature moment every ~30 s**: a "wow" device (globe, line chart drawing with a camera
   push, odometer roll, coin/spark burst, orbit, waffle filling, map/route, zoom-through camera,
   a registry block). Name the film's signature in `FILMS.md`.
6. **Do not copy the previous film.** Read `FILMS.md` first. The new film uses at least
   **3 devices the previous film did not use**, and its signature device must be different.
7. **Only real numbers.** Show numbers the speaker says. Never invent statistics. If the talk has
   no data, use conceptual devices (venn, orbit, flow, funnel, metaphor objects), not fake charts.
   (The gallery's numbers are labelled sample data.)
8. **Colour follows the topic** (CLAUDE.md rule 8); objects keep their real colour (gold is gold).
9. **Silent parts: show the footage + explain it.** Where the recording has no voice (screen-recorded
   tutorials, b-roll), keep the real footage small in a phone frame (`Film.overlay` with one `<video>` cropped
   to the screen and time-fitted per step) and explain each step around it. Keep the footage small and
   centred (≈ 360 px wide), step number + icon on the left, key data on the right (chip, odometer, ring, "12 digit"),
   and an animated sentence under the phone saying what happens (`pg-tutorial/` v3 is the reference). Music and SFX
   rise there so it never feels silent. (A redrawn `phone` mock is the fallback when there is no footage.)
10. **Log it.** After the film, add its row to `FILMS.md` (theme, devices, signature, entrances).

## 2. Process

1. Transcribe and clean the voice (`pipeline/`).
2. Split the transcript into beats (one idea per screen, 2–6 s each).
3. For each beat, classify the meaning (§3), list 2–3 candidate devices from that row, pick the
   strongest one that the film has not used yet; check `FILMS.md`.
4. Check the HyperFrames registry for anything better than hand-building (§5).
5. Build, `hyperframes check` (0 errors, 0 warnings), snapshots at settled moments and look,
   draft render, send.

## 3. What the voice says → which device

Columns: **basic** (fine, but don't lean on it) · **better** · **wow**. Kit helpers are in
`kit.py` (§6); registry blocks are installed with `npx hyperframes@0.8.198 add <name>` (§5).

| Meaning | Basic | Better | Wow |
| --- | --- | --- | --- |
| A number / amount (RM, years, people) | count-up line (`H.count`) | `odometer` roll + ticks | `odometer` + `burst` coins/sparks; registry `apple-money-count`, `number-wheel` |
| A percentage / share / "x out of y" | progress bar | `ring` donut, `waffle` pictogram | `waffle` with icons filling, `ring` + camera push; registry `conic-progress-ring`, `star-rating-fill` |
| A level / score / risk / intensity | bar | `gauge` with needle | `gauge` that swings past then settles; colour shift to `HOT` |
| Comparison of two things | VS cards | `venn`, split stacked bar | registry `before-after-wipe` / `comparison-split`; scale icon tipping |
| Ranking / many items | bar chart | horizontal bars with labels | registry `bar-chart-race`, `week-in-merges` |
| Trend / growth / decline over time | rising bars | `linechart` drawing with a dot | `linechart` + `H.cam` push-in + end label pop; registry `decline-chart`, `mk-line-graph`, `chart-story` |
| Process / steps / how-to | numbered pills | `flow` zig-zag path with icon nodes | `flow` + camera following each node; registry `hw-pipeline`, `onboarding-stepper-flow` |
| Time / history / future | vertical timeline | calendar / hourglass flip | odometer of years, camera pan along a timeline (registry `pan-stations`) |
| Cause → effect / consequence | arrow between cards | `flow` with a branch | `funnel` escalation, domino chain (backlog) |
| One idea, many aspects / benefits | icon grid | `orbit` radial hub | `orbit` + spokes drawing; registry `radial-surround`, `grid-card-assemble` |
| Narrowing / filter / escalation | list | `funnel` | `funnel` + `ember` scene theme + shake |
| Scale / world / everyone / ummah | globe icon | `globe` with pins | `globe` spinning + orbit satellite + camera push; registry `world-map` |
| Place / journey / route | map pin | path with a traveller | registry `nyc-paris-flight`-style route, `offset-path-traveler` |
| Definition / concept / quote / ayat | big line | `typer` typewriter, `_marker_` highlight (`H.mark`) | mask wipe (`H.wipe`), registry `hw-write-title`, `text-shimmer`, Arabic card with progress bar |
| Speaker on camera (user wants them kept) | — | footage full-frame under the scenes, scrim, dark theme | text in the sky + on the body, never the face; burned-in titles removed from the footage (`simpan-gaji/tools/remove_title.py`); **face-bubble cutaways** (below) |
| Must-not-miss info (a code, a link, a PIN) | coloured chip | `HOT` red card | **red alert pop-up over the footage** (index overlay): bounce in, pulsing red glow, riser + pop, then dock beside the frame (`pg-tutorial/` dealer code) |
| Warning / sin / punishment / danger | warn icon | `ember` theme scene, shake, `HOT` strike | `funnel` downward + `gauge` to red; registry `rgb-glitch-text` (sparingly) |
| Reward / success / blessing | check icon | `ring` to 100 %, stamp | `burst` (coins, sparks), light/glow, camera pull-back |
| Question / hook (first 3 s) | pill + headline | typewriter question | number wheel / ticker that locks (registry `ticker-takeover`), odometer of a shocking number |
| Money / savings / finance | coin icon | gold icons, split wallet bar | odometer RM + coin burst; growing ingot stacks; `linechart` of value |
| Habit / repetition / consistency | checklist | habit tracker grid, `repeat` icon spin | `waffle` filling day by day; streak counter odometer |
| Call to action / contact | pill | chat pill + card | registry `chat-thread` phone mock, `press-ripple` / `gesture-tap` on a button |
| "Many people ask…" / FAQ hook | quote line | `chatstack` bubbles | bubbles stacking + punch of the question |
| App / website tutorial, screen recording | numbered list | `rail` k/n + `phone` mock with typed fields | `phone` + `tap` ripples step by step, `cells` for IC/PIN, `odometer` for amounts, `burst` on success |

## 4. Camera and transitions

- Every scene sits on a camera layer (`.cam`): `H.cam(t, {scale: 1.06}, 3.5, "none")` is a slow
  push-in for data scenes; `H.cam(t, {scale: 1.6, x: -200, y: 120}, 0.8)` zooms into a region
  (zoom-through); combine with the next scene's `zoom` entrance for a "fly-in".
- Scene entrances: `blur`, `zoom`, `rise`, `push`, `iris`, `wipe`, `flip` — rotate them.
- **Light ↔ dark theme change between scenes: use a hard-edge entrance (`iris` or `wipe`).**
  A blur/zoom crossfade puts light text under a dark veil and fails the contrast check.
- Landed text stays still; motion moves to the next element. One slow drift (float, spin) at most.
- **Face bubble (speaker films, `simpan-gaji/`)**: a full-screen infographic cutaway opens by shrinking the speaker
  into a glowing round bubble at the top (the cutaway's stage fill has a CSS-mask hole driven by `--hx/--hy/--hr`,
  tweened together with a scale/translate of the index `<video>`, so the face rides inside it) and closes by growing it
  back. Alternate speaker scenes and cutaways ("talk ↔ show"); give big devices the cutaways.

## 5. HyperFrames registry (≈450 blocks)

Search before hand-building: `npx hyperframes@0.8.198 catalog <words>` (e.g. `catalog chart`,
`catalog map`), install with `npx hyperframes@0.8.198 add <name>`, then restyle it to the theme
tokens and time it to the voice. Most useful for infographics:

- Data: `data-chart`, `chart-story`, `mk-line-graph`, `decline-chart`, `bar-chart-race`,
  `animated-bar-chart`, `mk-progress-stat`, `mk-usage-arc`, `conic-progress-ring`, `count-up`,
  `number-wheel`, `number-pop-in`, `apple-money-count`, `star-rating-fill`.
- Maps: `world-map` (with globe inset), `nyc-paris-flight`, `us-map*` (pattern for a Malaysia map).
- Diagrams: `flowchart-vertical`, `hw-pipeline`, `radial-surround`, `grid-card-assemble`,
  `exploded-stack`, `pan-stations`, `pull-back-reveal`.
- Text: `hw-write-title`, `hw-title`, `text-shimmer`, `morph-text`, `ticker-takeover`,
  `line-swap`, `colorama-wipe`, `mk-emphasis-type`.
- Annotation: `hw-callout-circle`, `hw-arrow`, `hw-underline`, `vox-annotate`, `cursor-annotate`.
- Proof / CTA: `chat-thread`, `notes-typing`, `testimonial-proof-card`, `press-ripple`, `gesture-tap`.
- Backgrounds (use lightly): `starfield`, `mesh-gradient-bg`, `halftone-field`, `vignette`.

## 6. Kit devices (`templates/minimal-kinetic/kit.py`)

| Helper (HTML) | Animate | Use for |
| --- | --- | --- |
| `ring(id, cx, cy, r, width, label)` | `H.ring(sel, t, pct, d)` | share, progress, completion |
| `gauge(id, cx, cy, r, lo=, hi=)` | `H.gauge(sel, t, pct, d)` | level, score, risk |
| `linechart(id, x, y, w, h, values, end_label=, xlabels=)` | `H.chart(sel, t, d)` | trend, growth, decline |
| `waffle(id, x, y, cols, rows, filled, cell, icon=)` | `H.waffle(sel, t, d)` | x out of 100, days, people-free counts |
| `globe(id, cx, cy, r, pins=[(lat, lon)])` | `H.globe(sel, t0, t1, deg/s)`, `H.pins(sel, t)` | world, everyone, scale |
| `venn(id, cx, cy, r, left, right, mid)` | `H.venn(sel, t)` | two ideas meeting |
| `funnel(id, cx, y, labels)` | `H.funnel(sel, t, step)` | narrowing, escalation |
| `flow(id, [(cx, cy, icon, label)])` | `H.flow(sel, [t0, t1, …])` | steps, process, path |
| `odometer(id, "RM12,500", y, size)` | `H.roll(sel, t, d)` + `ROLL_TICKS` | big amounts, years |
| `orbit(id, cx, cy, [chips], hub=)` | `H.orbit(sel, t, step)` | one idea, many parts |
| `burst(id, cx, cy, n, shape="coin"/"spark"/"dot"/icon)` | `H.burst(sel, t)` | payoff, celebration |
| `typer(id, text, y)` | `H.type(sel, t, cps)` | definitions, questions |
| `words(…, "kata _penting_")` | `H.mark(sel, t)` | marker highlight on a key word |
| any element | `H.wipe(sel, t)`, `H.draw(svgSel, t)` | mask reveal, stroke draw |
| scene camera | `H.cam(t, vars, d, ease)` | push-in, pan, zoom-through |
| `phone(id, cx, top, w, h, screen, url=)` | `H.card`/`H.rise` + parts | 2D phone mock (never a screenshot) for app/web steps |
| `tap(id, x, y)` | `H.tap(sel, t)` | finger tap on a button/link |
| `chatstack(id, x, y, [(initial, text)])` | `H.chat(sel, t, step)` | questions from many people |
| `cells(id, cx, y, n)` | `H.cells(sel, t, d)` | IC / PIN / code entry |
| `rail(id, y, n, k)` | `H.rail(sel, t)` | tutorial progress "Langkah k/n" |
| older basics | `line`, `words`, `pill`, `card`, `icard`, bars, `H.count`, timeline… | fallbacks |

Gold objects: `ICON["goldbar"|"goldstack"|"goldcoin"]` (always gold). Themes: STYLE.md.

Film-local devices to promote into the kit + gallery (first used in `simpan-gaji/tools/build.py`):
`cutaway()` face bubble, `flap()` split-flap board (`flapRun`), seesaw / balance scale that tips both ways,
payslip whose stub tears off, bank notification toast, comment box with typed reply, gold-bar slot strip.

## 7. Backlog: devices to build when a talk calls for them

Add each one to `kit.py` + the gallery the first time it is used, then to §3 and §6:
isometric block stacks that grow; domino chain (cause → effect); balance scale (done in `simpan-gaji/`, promote);
heartbeat / pulse line; Malaysia map with states lighting up; calendar page flip; phone
notification stack; thermometer filling; hourglass with flowing sand; stairs / mountain climb
progress; tree growing branches; puzzle pieces joining; magnifier revealing hidden text; iceberg
(seen vs hidden); pie that splits into slices; sankey-style money flow; rocket / launch for growth;
lock → unlock; light rays for blessings; mosque silhouette skyline for religious closings.
