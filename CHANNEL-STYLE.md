# Channel style: Line-Art Cutaway, vertical (1080×1920)

Adapted for our HyperFrames Shorts from the "Line-Art Cutaway" style in Lemo-Opuscar by Lemomo (LemoLab),
https://github.com/lemomo-ai/lemo-opuscar (style docs CC BY-NC 4.0, used under its permission to adapt the docs
for our own films; changed: 2D SVG drawing instead of 3D, 9:16 layout, our own palette roles and sounds).

## The look
- **Paper, not screens.** Warm white paper `#F6F5F0`, 40 px grid at 4% ink, small crosses every 200 px. No gradients, shadows, glows or dark backgrounds.
- **Ink lines with three weights.** Outline 6 px `#141414`; hidden/overlapping edges 3.5 px; details 2 px graphite `#5A5955`. Fills are light greys only: `#FBFBF9 #EDEDEA #DCDCD8 #BCBCB8`, dark grey `#4A4A49` only for dense parts (a battery cell, a chip).
- **One accent, one meaning: `#FF4D1A`.** Each video picks the ONE thing it explains (video 1: what wears the battery: heat and stress). The accent is used only for that, plus one key word in a title. Never for buttons, panels or decoration.
- **Hatching instead of colour fills** for "charge" or "material" (45° graphite lines).

## Type
- Titles: Inter 900, UPPERCASE, +2 px tracking, 76–96 px, ink; at most one accent word.
- Labels and specs: IBM Plex Mono 26–32 px, graphite, with units ("80 %", "07:00").
- **Text writes on left→right and wipes off left→right, like a plotter.** No fades, bounces or blur on type.

## Labels
Anchor dot on the part → straight leader line → NAME (Inter 700, 30 px uppercase) → at most one mono spec line. A label appears only while its part is the subject.

## Layout (safe zone x 120–888, y 288–1248; below y 840 keep x ≤ 780)
- **Title column**: top-left, x 120, y 300–600. Questions, verdicts and the last line live here, so start and end rhyme.
- **Object**: centred, y 600–980, filling at least a third of the frame height at key moments.
- **Subtitles**: bottom-left plate, x 120, bottom edge y 1208, paper-coloured, 5 px ink rule on the left, Inter 600 40 px, one phrase per cue, no highlight colour.

## Motion
- Smooth, long settles; parts lift with a tiny overshoot. Lines draw on (stroke-dash) over 0.3–0.6 s; dimension lines grow from the middle, then the number.
- Scene changes go **through a shape**: a circle opens from the last subject into the next scene. No fades, no slides, no hard cuts mid-word; cuts land between sentences.
- The paper grid and subtitle plate never move.

## Sound
- Plotter ticks (`key-press`) when text writes; soft clicks (`click-soft`/`click`) when a part seats or a toggle flips; a quiet `whoosh-short` for each circle transition. No bass hits, no error buzzers.
- Voice: calm, clear narrator (Kokoro am_michael), ~2.5–2.7 words/s.
- Music (optional, later): soft mallets/plucks, never drums or big swells.
