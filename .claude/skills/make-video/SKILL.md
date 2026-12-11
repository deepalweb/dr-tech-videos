---
name: make-video
description: Make a new DR TECH or Vishwalokaya short video (Reel/Short/TikTok, 1080x1920) in this repo, from idea to finished compressed MP4. Use it whenever the owner asks for a new video, sends a voice file (AI Studio Sinhala parts or any recording), gives a topic or script for History, Science, Technology, tips, horror or stories, or says "next video", "create a video for this", even if they don't say "skill".
---

# Make a video (DR-Tech-Videos)

The owner runs faceless pages for a Sinhala audience. The aim is a finished, checked MP4 with few rounds of back-and-forth,
because each round costs the owner time and quota. Load the `hyperframes` skill first; it holds the render contract.
CLI = `node ~/.claude/skills/hyperframes/scripts/plugin-cli.mjs <command>`, run inside the project folder.

## 1. Pick the page and the style

| Content | Page | Style | Copy this folder |
|---|---|---|---|
| History ("CASE nnn" series) | විශ්ව ලෝකය AI Stories | Halftone Dossier | `sigiriya/` |
| Science / how things work | විශ්ව ලෝකය AI Stories | Grid-Paper explainer (`GRID-EXPLAINER-STYLE.md`) | `water/` |
| Technology explainer | either | Line-Art Cutaway (`CHANNEL-STYLE.md`) | `style-tests/tech/`, `charge-cutaway/` |
| DR TECH service/tip (leads) | DR TECH | Line-Art Cutaway + phone/WhatsApp end card | `charge-cutaway/` |
| Vishwa Denuma kids' "how things work" | විශ්ව ලෝකය | Cartoon, mascot Denu | `vishwa-denuma/01-ship-cartoon/` |
| Horror | විශ්ව ලෝකය | Liminal Found Footage / Woodcut | none yet |
| Funny tip, light "what if" story | either | **Stickman**, your call | none yet (draw in SVG) |

Stickman: decide yourself per video, and say in one line why. Use it only where humour fits. Never use it for History,
Science diagrams or horror: it makes them look like a joke. No copyrighted characters.

## 2. Script

**Topic and lines must suit basic 2D animation** (owner's rule; see the topic rule in CLAUDE.md). Picture each beat as a simple
SVG drawing (one object or diagram, a few moving parts, arrows, labels). If a beat needs real footage, realistic faces,
crowds or complex 3D, rewrite that beat or pick another topic.

About 100 words ≈ 30–45 s (Reels must be 3–90 s; longer becomes a normal video post).
Write it on the 8-beat plan in `improve-video` (hook in 2 s, promise, value early, two open loops, best point last,
one ask that loops back to the start), using the row for the video's type. Run the draft through the
`improve-video` skill's script check before showing it. Owner approves the script before any voice work, unless they
already sent the voice.

## 3. Voice

- **Sinhala (standard, since 2026-12-09):** generate it here: `python -I -X utf8 tools/gemini_tts.py script.txt voice.wav`
  (key and model in the git-ignored `.env`; never print the key). It splits into parts of ≤ 6 lines and prints each length.
  Send the owner `voice.wav` to **listen once** (Sinhala TTS is a Preview feature; we can't hear it) before building.
  Fallback: the owner records in Google AI Studio in parts of ≤ ~6 lines and sends the files **plus the exact text**
  of each. If the text is missing, ask for it once; alignment needs it.
  1. Check each part's length and end (cut-off at ~48 s).
  2. Join: `ffmpeg -f concat` with ~0.35 s gaps; `atempo=1.15` if slow; save `voice.wav`.
  3. Owner-pasted timestamps often don't match the real audio. Trust the audio.
- **English:** `npx hyperframes tts --text-file script.txt --voice am_michael --speed 1.12 --output voice.wav`,
  then `transcribe voice.wav --engine parakeet --language en`.
- ffmpeg PATH (bash): `export PATH="$PATH:$LOCALAPPDATA/Microsoft/WinGet/Links"`.

## 4. Timing (Sinhala)

```
python -I -X utf8 ../tools/align_si.py script.txt voice.wav --starts "0,-,2.12,..."
```
Pieces split at `. , ! ? —`; `-` = auto. Run it once, then check the printed starts against `silencedetect` pauses.
Short one-word questions and English words are good landmarks. Fix with `--starts`. It writes `assets/words.js`.

## 5. Build the scenes

Copy the template folder (keep paths short). Copy `C:\Windows\Fonts\NirmalaB.ttf` to `assets/fonts/` (never commit it).
Lay scenes on the voice's sentence starts. Captions: phrases of ≤ 4 words that change at pauses, with one key word coloured.
Fix misspellings with the caption fix map, not by editing the voice text.

Rules learned the hard way (each one broke a render before):
- Safe zone 1080×1920: content y 288–1248, x 120–888; below y 840 keep x ≤ 780 (TikTok buttons).
- Never put a CSS transform on something GSAP moves. Centre with `xPercent:-50` in the tween.
- An SVG `<g transform=...>` loses its translate when GSAP tweens y. Put the transform on an outer `<g>` and animate an
  inner `<g id>`.
- Paths inside `<use>` can't be animated; inline them.
- A later `fromTo` on the same element needs `immediateRender:false`, or its "from" state flashes at t=0.
- Hide elements at start with CSS `opacity:0`, not `tl.set` at 0.
- Sound effects: `~/.claude/skills/media-use/audio/assets/sfx` (whoosh, pop, impact-bass, chime, error, click, riser…), on
  visible actions only.
- 2D only (SVG/CSS), no WebGL: CPU-only laptop.

## 6. Check, look, render, finish

1. `check --json`: fix every error.
2. `snapshot --at t1,t2,...` (one per scene + caption changes). **Look at the frames** for overlaps, cut-off text,
   wrong spellings, empty scenes.
   Before rendering, check the build rules of `improve-video`: speech from frame 1, a visual change every 3–4 s,
   progress chip for steps, comment card and loop ending.
3. `render --output renders/<name>.mp4` (~3 min per 40 s; run in background).
4. Compress + loudness, save to the repo root as `videoN-<topic>.mp4`:
```
ffmpeg -y -i renders/x.mp4 -c:v libx264 -preset slow -crf 22 -pix_fmt yuv420p -movflags +faststart -af loudnorm=I=-11:TP=-1:LRA=6 -c:a aac -b:a 192k ../videoN-topic.mp4
```
5. Send the file to the owner with a short scene table (time · voice · picture). Say plainly that you can't hear audio,
   so they should watch once with sound.
6. Offer to post it (the `post-video` skill). Don't post without their yes.

Commit only when asked. Exclude `renders/`, fonts, `.env`.
