# Style: Grid-Paper Sinhala Explainer, vertical (1080×1920)

Reverse-engineered on 2026-12-04 from one 6-min sample reel (360×640, 30 fps) of the FB page "ඔන්න ඉතින්"
(50K followers; top reels 397K / 280K / 82K / 79K / 70K views) plus 10 of its reel covers.
We copy the **production grammar only**. Never copy their topics, scripts, characters, drawings, page name,
series labels or audio. Our characters, props and palette details are our own.

## Why it works
A cheap, endlessly reusable formula: **one continuous Sinhala narration → a camera travelling over a single hand-drawn
world → 2-word captions with the spoken word in red.** Almost no hard cuts (3 in 6 min); the picture is always moving,
and the narration never stops (only 2 gaps > 0.25 s in 6 min).

## The look
- **Grid paper everywhere.** Background `#F8F8F8`, thin grid lines `#EBEBEB`, cells ≈ 120–135 px. No gradients except the caption fade.
- **Flat, hand-drawn vector.** Slightly wobbly dark outlines (~5–6 px at 1080, near-black/brown `#1A1A1A`), flat fills, no shading,
  tiny texture dots on soil. Looks like a children's-book infographic, not corporate flat design.
- **Palette (sampled):** sea `#C3E1F2`, map land `#E2E9CA`, grass `#8CC35A`, soil/cliff `#C9A27E`, sand `#E8D5A8`,
  roof/brick red `#C8513A`, suit navy `#3A62A0`, signal/data gold `#F2C230`, alert red `#E63B37`, ink `#111111`.
- **One accent red `#E63B37`** for: the caption's current word, X marks, "?" circles, numbers/labels (`10,000 km`, `×37`), route lines on maps.
- **Gold/yellow glow** = "important / this one": burst lines around an object, yellow halo around a speech bubble, highlight boxes.

## World & camera (the core of the style)
- Build each video as **one big continuous illustration** (house → cliff → sea floor → other country; or a world map) and move
  a **camera** over it: pans, slow push-ins, pull-outs to a globe. Scenes "change" because the camera travels, not because we cut.
- Cross-sections are a signature: ground cut open to show cables/pipes, sea cut open to show the floor, buildings cut open.
- When we must change place, use a **scroll/slide of the whole canvas** (down into the sea, across the map) in ~0.4–0.6 s with ease-in-out.
- **Inset bubbles**: a rounded rectangle with a tail ("magnifier pop-up") opens over a map spot to show a close-up (a ship, a city, a flag).
- Maps: simple flat country shapes, pale land on light blue sea, dotted red route lines that **draw on** point-to-point.

## Characters (ours to design)
- Simple full-body figures, big heads (≈1/4 of height), round eyes with white highlights, small mouth, flat clothing.
- Local Sri Lankan look for our everyday cast (e.g. a grandmother in a sari, a young man in a T-shirt); foreign/historic characters
  by costume + a small flag beside them.
- Motion is minimal: idle breathing bob (2–3 px), arm raise, phone held up, a pop-in with tiny overshoot. Nobody walks across the screen.
- Reuse one cast across videos so viewers recognise the page.

## Motion vocabulary
| Move | How | Typical length |
|---|---|---|
| Pop-in (props, icons, flags, bubbles) | scale 0 → 110 % → 100 % | 0.25 s |
| Draw-on (dotted signal paths, routes, cables) | stroke-dash or dots appearing in sequence | 0.5–1 s |
| Red X / "?" circle | strokes draw on, then hold | 0.3 s |
| Emphasis | yellow burst lines + slight scale-up of the subject | 0.3 s |
| Counter/number | number counts up or stamps in red (`0.25 s`, `×37`, `$41,000,000`) | 0.5 s |
| Camera | continuous pan/zoom between beats, ease-in-out | 0.4–1.5 s |
Something new appears roughly **every 1–2 s**; a camera move every 3–6 s.

## Captions (exact recipe)
- **Two words per cue** (one if the word is long), centred, around **y ≈ 1500–1530** (78 % down the frame).
- Font: heavy rounded Sinhala display face, cap height ≈ 60 px (font-size ≈ 84 px), ink `#111111`.
- **Karaoke highlight:** the word being spoken is red `#E63B37`, the other is black; the red moves to the next word as it's spoken.
- Cue enters with a quick fade/scale-up (~3 frames). No box behind it.
- Above the captions, the illustration fades to white with a vertical gradient (≈ y 1300 → 1450), so captions sit on clean paper.
- Captions run the **whole** video, matching the voice word-for-word.

## Audio
- **Narration:** one warm, conversational Sinhala voice, storyteller tone (talking to "you": "ඔයා…"), fast and continuous, no dead air.
- **Music bed:** soft, light melodic loop (plucks/pads), constantly under the voice, mixed ≈ 18–20 dB below narration.
- **SFX:** small pops on every pop-in, light whooshes on camera moves, a "ding"/sparkle on emphasis, an error "buzz" on red X.
  Quiet; never louder than the voice.
- **Master:** loud and compressed, integrated ≈ **−10 LUFS**, loudness range ≈ 2.5 LU, peaks to 0 dBFS
  (for us: −11 to −10 LUFS with a true-peak limiter at −1 dBTP).

## Story structure
1. **Hook (0–5 s):** a relatable everyday moment + a surprising claim ("your video call actually goes *under the sea*").
2. **Wrong guess:** show the obvious answer and cross it out with a red X ("not satellites").
3. **Journey:** follow the thing step by step through the one world (phone → tower → cable → beach → sea floor → other country).
4. **Numbers & comparisons:** stamp big red numbers, counters, ×N, then zoom out to the big picture (globe).
5. **Twist / history / danger:** a mini-story inside (who built it first, what breaks it).
6. **Wrap-up** back to the opening character, then **end card**: our own Follow button with a tapping hand + "ෆලෝ කරන්න" in the caption style.

## Cover / thumbnail (frame 0 or a separate cover)
Grid-paper background; small dark pill with yellow text = **our** series name; line 1 headline in heavy black Sinhala;
line 2 in a **red rounded box, white text, tilted ≈ −2°**, ending in "!" or "?"; a small yellow sticky tag (tilted, black border)
with a place name or teaser question ("අංක 1 කවුද?"); the key illustration fills the bottom half.

## Our version for HyperFrames (2D, CPU-only)
- Draw the world as one large SVG (e.g. 1080 × 6000) and animate a camera `transform` over it; props as separate SVG groups.
- Wobbly hand-drawn line: SVG `feTurbulence` + `feDisplacementMap` at low scale, or draw paths with slight jitter.
- Captions: drive the red word from the word timings in `transcript.json` (Sinhala: from the known script + voice, see CLAUDE.md "Not solved yet").
- Fonts: Noto Sans Sinhala Black / an open-licence heavy rounded Sinhala font in `assets/fonts/`.
- Sounds: `pop`, `whoosh-short`, `chime`, `error`, `click` from the bundled library; music bed from a CC0 source.
- Length: the sample is 6 min; start ours at **60–90 s** (render time on this laptop is roughly 3–4 min per minute of video).
