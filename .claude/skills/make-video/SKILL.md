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
| DR TECH service/tip (leads) | DR TECH | **2D cartoon** (`cartoon-2d/STYLE.md`) + phone/WhatsApp end card | `dr-tech/01-ssd/` |
| Vishwa Denuma kids' "how things work" | විශ්ව ලෝකය | **2D cartoon** (`cartoon-2d/STYLE.md`), mascot Denu | `vishwa-denuma/01-ship-cartoon/` |
| Any video the owner wants in **3D cartoon** | as asked | 3D-look cartoon (`cartoon-3d/STYLE.md`) | none yet: the first one becomes the template |
| Horror | විශ්ව ලෝකය | Liminal Found Footage / Woodcut | none yet |
| Funny tip, light "what if" story | either | **Stickman**, your call | none yet (draw in SVG) |
| **FactFrontier** English short (science, body, tech, "where does it go?") | FactFrontier | Kid-friendly polish on the category style: hero character with a face, faces on objects, sky/warm backgrounds, `#wob`, `#22252C` 6 px outlines, whip-slides, progress bar | **`sea/`** (official template since 2026-12-15) |

FactFrontier: English voice (`am_michael` 1.12), captions ≤ 3 words, 38–45 s, script on the formula in
`FACTFRONTIER-AUTOPILOT.md` (branch `claude/factfrontier`). It ends with a **spoken A/B quiz**: "Quick quiz! <question>?
Comment A, for <answer>. Or B, for <wrong answer>." (the commas make Kokoro say the letters clearly); each option pill pops
as its letter is spoken, then "COMMENT A OR B" pulses and the hook banner returns for the loop. A is a fact from the video.
Posting: the `post-video` skill's FactFrontier section (social-stats queue, not Windsor).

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

**Script gate (owner's rules 2026-12-13 and 2026-12-15; every Vishwalokaya script must pass all of it before it is shown).** Viewers leave
at 13–15 s (Dec 2026 watch-time data; the best reel, Kadugannawa, held 23 s on a danger hook and a loop ending). Time each
line at ~2.1 words/s after the speed-up and check:
1. **Hook ≤ 2 s:** danger, problem or conflict words first; no title, date or filler. Frame 0 shows it moving, with a big
   headline pill (voice, text and visual hook together).
2. **Line 2 says why it's hard** (the obstacle).
3. **Teaser by ~5 s:** one short line promising a surprise at the end, e.g. "අන්තිමට තියෙන්නේ කවුරුත් නොදන්න කතාවක්…".
   This is open loop 1 and the reason to stay past 13 s. Never "පියවර 3කින් බලමු" ceremony.
4. **First real fact by ~10 s.**
5. **Never answer the hook early.** The middle gives only part of the answer; the full answer comes in the last ~5 s.
   (Nine Arch said "රහස තියෙන්නේ හැඩයේ" at 11 s and viewers left there; Kadugannawa kept Sensation Rock for the end.)
6. **A new question every 7–8 s** (re-hooks, so ~4 in a video): each answer opens the next one with "ඒත්…" / "ඒ නිසා…".
   Tell it as a story (problem → danger or failed try → fix → twist), never a list ("ඊළඟට", "තවද", "හෝඩුවාව 1, 2, 3").
7. **Twist or best point last** (it pays off the hook and the teaser), then **one ask** whose last line runs back into
   line 1 (loop). The ask is **"…? ඔව් නම් A, නැත්නම් B!"** with A/B cards on screen (owner's rule 2026-12-15; don't
   swap it for an open question).
8. **75–80 words, 30–34 s** (Facebook rewards the share watched: 14 s of 30 s beats 14 s of 39 s). Cut setup, keep the twist.
9. **Build rule from it:** between 10 s and 25 s something moves or appears every ~2 s (zoom, arrow, tag, camera cut);
   `audit.sh` longest stretch ≤ 2.5 s there.
When you show the script, add a small table: line · ~time · which gate item it covers. If an item fails, fix the script,
don't ship it.

## 3. Voice

- **Sinhala (standard since 2026-12-15): one clip per phrase**, inside the project folder:
  `python -I -X utf8 ../tools/si_phrases.py script.txt --tempo 1.15` writes `voice.wav`, `assets/words.js` and prints
  STARTS for `scenes.js`. **Write years and tricky numbers in Sinhala words in `script.txt`** (video 21: the TTS read
  "1893දී" as 1933; "එක්දහස් අටසිය අනූතුනේදී" fixed it). Keep the digits in the caption (merge the words in
  `words.js`). To fix one line, edit its clip and re-run with `--reuse`. Every phrase start is exact, so captions stay in sync (video 21's first cut, timed by
  `align_si.py`, drifted). Keep `--tempo` ≤ 1.2: at 1.25 the owner heard the quality drop. Skip step 4 then.
  Old way: `tools/gemini_tts.py script.txt voice.wav` (parts of ≤ 6 lines) + `align_si.py`. Key and model are in the
  git-ignored `.env`; never print the key.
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

Look rules from the owner's review of video 21 (2026-12-15):
- **The top pill must not repeat the caption.** Make it a curiosity hook ("ලංකාවේ උසම රහස!"), never the first spoken line.
- **No empty bottom half.** The band under the drawing (y ~1086–1700) gets slow moving detail all video long (tea rows,
  pines, waves, road), shifted by exactly one pattern width over the video so the loop still matches.
- **The ending gets its own picture.** Don't show the opening drawing during the ask; end on a new close-up of the payoff
  (video 21: the train entering the misty summit tunnel, with the A/B cards), and cut back to the opening picture only in
  the last ~0.5 s for the loop.
- Caption phrase breaks: match phrase starts to word starts with a tolerance of ~0.06 s, or phrases merge.

## 6. Check, look, render, finish

1. `check --json`: fix every error.
2. `snapshot --at t1,t2,...` (one per scene + caption changes). **Look at the frames** for overlaps, cut-off text,
   wrong spellings, empty scenes.
   Before rendering, check the build rules of `improve-video`: speech from frame 1, a visual change every 3–4 s,
   progress chip for steps, comment card and loop ending.
3. `render --output renders/<name>.mp4` (~3 min per 40 s; run in background).
4. Compress + loudness, save to the repo root as `videoN-<topic>.mp4`:
```
ffmpeg -y -i renders/x.mp4 -c:v libx264 -preset slow -crf 18 -pix_fmt yuv420p -movflags +faststart -af loudnorm=I=-11:TP=-1:LRA=6 -c:a aac -b:a 192k ../videoN-topic.mp4
```
5. Send the file to the owner with a short scene table (time · voice · picture). Say plainly that you can't hear audio,
   so they should watch once with sound.
6. Vishwalokaya: post it to YouTube right away, no need to ask (owner, 2026-12-16; `post-video` skill). Offer the
   Facebook/Instagram post; don't post there without their yes.

Commit only when asked. Exclude `renders/`, fonts, `.env`.
