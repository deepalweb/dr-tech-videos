# 3D cartoon style (our own, 3D look drawn in 2D code)
Sister style of `cartoon-2d/`. The look of a soft toy / clay 3D animation, but **drawn in SVG + CSS**, not real 3D:
the laptop has no GPU and renders on CPU, so no WebGL/Three.js. Keep the two styles apart: no black outlines here,
no flat fills there. Our own characters only; never copy a studio's characters, colours or covers.

**Status: first draft (2026-12-21), not yet tested in a video.** The first video in this style becomes `cartoon-3d/01-…/`, the template.

## Look
- **Volume by light, not lines.** No black outline. Every shape gets a gradient from a light top-left to a darker
  bottom-right (light comes from the top-left), plus a small white highlight ellipse (opacity 0.5–0.7) and a thin
  lighter **rim light** on the shadow side. Spheres use `radialGradient` (centre at 35 % / 30 %), bodies `linearGradient`.
- **Rounded, chunky shapes**: toy proportions (head ≈ 1/3 of body height), capsule arms and legs, big round eyes
  with a large white catch-light. Corners always rounded; nothing thin or sharp.
- **Soft shadows**: a blurred dark ellipse under everything that stands (contact shadow), and a soft ambient-occlusion
  darkening where parts touch. Shadows are blurred ellipses made once, not live drop-shadow filters on moving parts.
- **Depth**: 3 layers (far background blurred and paler, middle ground, foreground). The background is softly lit
  (gradient sky, rounded hills or a simple room with a floor gradient).
- Palette (saturated but soft): sky `#9FD8F5` → `#E6F6FF`, grass `#6CCB5F`, ground `#E9C48C`, red `#F0524A`,
  orange `#FF9A3C`, yellow `#FFD54A`, blue `#4A90E2`, purple `#8E6CEF`, skin `#E5A97E` (shade `#B97A52`),
  dark `#2B2F3A` (text only). Each colour has a light tint (top) and a dark shade (bottom) for its gradient.

## Turning and depth motion (fake 3D)
- Objects turn with CSS `perspective: 1200px` + `rotateY` / `rotateX` on flat cards; a turning coin, phone or box is
  2–3 faces built from cards (`transform-style: preserve-3d`).
- The camera pushes in with a **parallax**: far layers move less than near ones.
- Squash and stretch on every jump and landing; things wobble a little when they stop.

## Type
- Rounded heavy font for titles and captions (Archivo Black until a rounded one is chosen; Sinhala: Nirmala Bold stand-in).
- Captions: white text with a soft dark shadow (not a hard outline), key word in yellow `#FFD54A`, 2–3 words,
  72–80 px, same safe area as the 2D style (bottom edge at y 1208, inside x 120–780).

## Render cost (CPU)
- Gradients are cheap; **blur filters are not**. Blur only static things (background layer, shadows) and keep blurs
  out of moving parts. Check render time on the first test; target ≤ 4 min for 40 s.

## Sound
- Same as the 2D style: pops, boings, whooshes from the bundled library; music later.

## Change log (one line per change: date, what, why)
- 2026-12-21: folder and first draft of the rules made at the owner's request (two cartoon styles: 2D and 3D).
