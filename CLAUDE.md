# DR-Tech-Videos — faceless short-video factory

Vertical (1080×1920) faceless Shorts/Reels made with **HyperFrames** (HTML → MP4) and Claude Code, all free tools.
New PC? Run `setup.ps1` once (see README.md).

## Channels (owner: DR TECH, Pita Kotte, Sri Lanka; audience speaks Sinhala)
| Channel | What | Style to use |
|---|---|---|
| FB `drtechserviceslk` + TikTok `@drtechservices` + YouTube `@drtechlk` Shorts | Home/on-site IT repair, laptops, printers, Azure for SMEs. Goal: calls/WhatsApp leads | **Cartoon drawn in code** (`cartoon-2d/STYLE.md`, owner's pick Dec 2026; Line-Art Cutaway rejected); Sinhala voice; end card DR TECH · 076 084 6996 · WhatsApp. Ideas: `dr-tech/IDEAS.md` |
| TikTok `@drtechai` | AI & digital-growth tips (best post: TikTok-ads tip, ~10× others) | **Dark Tech Keynote** or the dark Myth-or-Fact look |
| FB `vishwalokayai` "විශ්ව ලෝකය AI Stories" | Sinhala horror / facts / strange stories | Horror: Liminal Found Footage or Woodcut; facts/explainers: **Grid-Paper Sinhala Explainer** (`GRID-EXPLAINER-STYLE.md`, main style) or Halftone Dossier; folk tales: Shadow Puppetry or Red Paper-cut. No copyrighted characters (Marvel etc.) |
| same page, **Vishwa Denuma** series | "How things work" + local-angle knowledge, 30–40 s | **Cartoon style drawn in code** (`cartoon-2d/STYLE.md`, mascot Denu); template `vishwa-denuma/01-ship-cartoon/`. Reference page: `vishwa-denuma/REFERENCE-onnaithin.md` |
| FB + YouTube Shorts **FactFrontier** (new, Dec 2026) | English educational facts and explainers (science, history, tech) for a global audience | **English voice** (Kokoro `am_michael`, the `water-en/` pipeline, captions ≤ 3 words). Style by category, as below: Science → Grid-Paper, History → Halftone Dossier, Tech → Line-Art Cutaway. No Sinhala and no DR TECH end card. **Pick only topics that simple 2D animation can explain** (see the topic rule under Workflow). Template: **`sea/`** (kid polish + spoken A/B quiz, 2026-12-15). Posts and comment replies through `deepalweb/social-stats` (see `post-video`): FB Page `899799816550720`, Instagram `factfrontiervlog`, YouTube channel `UC6DSZPK3fJ8uogUdx1sx_Lw` |
**Educational explainers: style by category** (owner's choice, Dec 2026): History → Halftone Dossier (`sigiriya/`, "CASE nnn" series),
Science → Grid-Paper (`water/`, `style-tests/sci`), Technology → Line-Art Cutaway (`style-tests/tech`).
**Stickman look** (idea from kaomei/stickman-video-director, drawn in code here, no image API): Claude decides per video and uses it
only where it fits: DR TECH tips/humour and light "what if" stories. Never for History, Science diagrams or horror.
Tips/how-to posts beat plain promos. Opuscar style guides: `opuscar-styles/` (index in its README).

## Folder map
- **Two cartoon styles, two folders (owner, 2026-12-21):** `cartoon-2d/` (flat cartoon with outlines; DR TECH and Vishwa Denuma use it)
  and `cartoon-3d/` (soft toy/clay 3D look, drawn in SVG/CSS, no WebGL). Each has `STYLE.md` (the rules + change log) and a README with its templates.
  Every style change goes into the matching `STYLE.md`; keep the two looks apart. Use 3D only when the owner asks for it.
- `CHANNEL-STYLE.md` — the Line-Art Cutaway rules for vertical video (palette, type, layout, motion, sound).
- `GRID-EXPLAINER-STYLE.md` — Grid-Paper Sinhala Explainer (hand-drawn world + travelling camera + 2-word red-highlight captions), reverse-engineered from a reference page; copy the grammar, never their content.
- `charge-cutaway/` — **template to copy for new DR TECH videos** (video 1 in Cutaway style).
- `water/` — video 2 (Vishwalokaya, Grid-Paper Explainer, Sinhala): **template for Sinhala explainers**; plan in `water-script.md`.
- `water-en/` — English cut of video 2 (Kokoro am_michael, one clip per line → `tools/align_en.py` maps script words + scene times onto the voice via `assets/timemap.js`). Captions up to 3 words for English.
- `charge/` — video 1 in the dark Myth-or-Fact style.
- `STORYLINES.md`, `SCRIPT.md`, `charge-script.txt` — video 1's planning files (pattern for new videos).
- `*.mp4` at the root — finished videos. Each project's `renders/` is git-ignored.

**Project skills:** `.claude/skills/make-video` (idea → finished MP4), `.claude/skills/improve-video` (retention rules + `audit.sh` to measure a video) and `.claude/skills/post-video` (posting via the social-stats "Post video" workflow,
`upload.sh` for the public link). Use them; keep them in step with this file when the workflow changes.
Owner-facing guide: `HOW-TO-MAKE-VIDEOS.md` (update it too when the owner's steps change).
**This repo is the one home of the video-style skills (owner, 2026-12-21).** The owner uses it from every device and improves the
style here continuously: whenever the owner changes a rule, likes or rejects a look, or a video teaches something, write it into the
matching skill / style file in the same session, commit and push, then merge it into `main` without asking (owner, 2026-12-21)
so the next session on any device starts from it.

## Workflow for a new video (keep it cheap: fewer rounds)
1. Idea → 3 storylines (only if asked) → script (~100 words ≈ 35–40 s) → user approves.
   **Topic rule (all channels, owner's rule 2026-12-11):** we make basic 2D animation (SVG/CSS), so choose topics and write
   every line so that a simple drawing can show it: one object or diagram, a few moving parts, arrows, labels, a cutaway.
   Before writing, picture each beat as a simple drawing. If a beat needs real footage, realistic faces, crowds or a complex
   3D scene, change the beat or drop the topic.
2. Copy the template folder; put the script in a .txt.
3. Voice (English, free): `npx hyperframes tts --text-file script.txt --voice am_michael --speed 1.12 --output voice.wav`
4. Word timings: `npx hyperframes transcribe voice.wav --engine parakeet --language en` → `transcript.json`
5. Edit `index.html` scenes to the new timings; sound effects from the bundled library (`media-use` skill, `audio/assets/sfx`, Pixabay licence, no credit needed).
6. `npx hyperframes check`, then `npx hyperframes snapshot --at …` and look at the frames; fix; `npx hyperframes render`.
Load the `hyperframes` skill first; it says how to run the CLI (`node <skills>/hyperframes/scripts/plugin-cli.mjs …`).

## Machine notes (Windows)
- `HYPERFRAMES_PYTHON` must point at the Kokoro venv: `%USERPROFILE%\.hfvenv\Scripts\python.exe` (setup.ps1 sets it).
- ffmpeg from winget lives in `%LOCALAPPDATA%\Microsoft\WinGet\Links`; add it to PATH in a shell that predates the install.
- Whisper isn't built on Windows here; use `--engine parakeet` (English/European only).
- Keep paths short: very long paths break `git clone` and some Windows tools.
- Laptop has no GPU: everything renders on CPU (~2–3 min per 40 s video). Draw styles in 2D (SVG/CSS); skip WebGL/3D.

## Sinhala videos (`water/` is the template)
**Standard workflow (owner's choice, Dec 2026; changed 2026-12-09):** the Sinhala voice is now made here with the Gemini API:
`python -I -X utf8 tools/gemini_tts.py script.txt voice.wav [--voice Charon]` (key + model in the git-ignored `.env`: `GEMINI_API_KEY`,
`GEMINI_TTS_MODEL=gemini-3.1-flash-tts-preview`; it splits into parts of ≤ 6 lines and joins them). **The owner listens once** (Sinhala is a
Preview language and Claude can't hear it); if a word is wrong, re-run with another voice or fix the line. Manual AI Studio (below) stays the fallback.
Never print or commit the key; `.env.txt` is NOT ignored, so check the file is named exactly `.env`. We merge voice + video and make the captions.
1. Write the script; owner approves it.
2. Owner generates the voice in AI Studio in **parts of ≤ ~6 lines** (longer text gets cut off at ~48 s), same voice and
   style for every part, and sends the files **plus the exact text each one reads**. Check each file's length/end before using it.
3. Join the parts (`ffmpeg -f concat`, ~0.35 s gap), speed up if slow (`atempo=1.15` worked), save as `voice.wav`.
4. `tools/align_si.py script.txt voice.wav [old_words.json]`: check the printed sentence starts against the pauses
   (one-word questions = short isolated sounds are good landmarks); fix with `--starts`.
5. Captions for a recorded/generated voice: **short phrases (≤ 4 words) changing at the voice's pauses, one steady red key word**
   (word-by-word karaoke drifts without real word timings). Long phrases wrap to 2 lines inside 960 px.
6. Snapshot, render, loudness-normalise (below).

- **Voice + word timings in one step** (Microsoft edge-tts, online; commercial terms unclear; owner found it too robotic):
  `%USERPROFILE%\.hfvenv\Scripts\python.exe tools/si_tts.py script.txt voice.mp3 words.json --rate +10%` (voices `si-LK-SameeraNeural` male, `si-LK-ThiliniNeural` female).
  Then write `assets/words.js` (`window.WORDS=[[text,start,end],…]`); the captions read it. No Parakeet needed.
- **A ready-made voice file** (owner's recording, any TTS): `python tools/align_si.py script.txt voice.wav [old_words.json] [--starts t1,t2,…]`
  times words from pauses + a syllable clock (no speech recognition) and, given the old cut's words, writes `assets/timemap.js`
  so the scenes follow the new voice. Check the matched sentence starts it prints; fix any with `--starts` (one time per piece split at . , ! ? —, `-` = auto).
  Current `water/` uses the owner's AI Studio voice sped 1.15× (`atempo=1.15`).
- **Font**: copy `C:\Windows\Fonts\NirmalaB.ttf` into `assets/fonts/` (git-ignored: Microsoft font, not redistributable).
- **Finish**: loudness-normalise to −11 LUFS and re-encode (the camera motion + wobble filter make raw renders ~40 MB):
  `ffmpeg -i renders/x.mp4 -c:v libx264 -preset slow -crf 18 -pix_fmt yuv420p -movflags +faststart -af loudnorm=I=-11:TP=-1:LRA=6 -c:a aac -b:a 192k out.mp4` (~15 MB for 93 s).
- **Visual polish (water/ has all of it)**: every station framed to its drawing (`BOX` + `frame()`), slow push-in while on screen (`PUSH`),
  `#wob` SVG filter for hand-drawn lines, soft ground-shadow ellipses, ambient motion on real time (`.drift` clouds, `.sway` palms,
  `.swim` fish, bubbles, blinks), cutaway cards slowly zooming, white-outlined captions. Wrap animated `<use>` in a positioned `<g>`.
- Use `python -I -X utf8` when printing Sinhala (the Windows console is cp1252).

## Posting (own Meta + Google apps via `deepalweb/social-stats`; Windsor.ai removed 2026-12-16)
- Posting, stats and comment replies run as GitHub Actions in the **private** repo `deepalweb/social-stats` (tokens only in its
  Actions secrets). **විශ්ව ලෝකය** = page `SINHALA` (FB `1000661203131992` + Instagram vishwalokaya.ai + YouTube `UCKGSM5t1RcjBLr8U3oVWXyg`);
  FactFrontier = `FACTFRONTIER`. DR TECH has no token yet. TikTok: by hand. Full steps: `.claude/skills/post-video/SKILL.md`.
- The platforms pull the video from a **public URL**: attach the MP4 to a release of this repo (owner's rule, 2026-12-11; the repo
  `deepalweb/dr-tech-videos` is **public** now, so never commit `.env`, keys or fonts): `bash .claude/skills/post-video/upload.sh video.mp4`
  prints the direct link. (Litterbox, the old host, gave 500s.)
- Then start the social-stats **Post video** workflow (`page`, `platform` all/both/facebook/instagram/youtube, `video_url`, `caption`, `yt_title`, `mode` test/publish); the result lands in social-stats `data/posting/log.jsonl`.
- **Always show the owner the page, video and caption and get a "yes" before posting.** Exception (owner, 2026-12-11): FactFrontier is made and posted daily by a cloud scheduled task without asking (Saturday's long video: the owner posts it by hand; FactFrontier comment replies need no approval, 2026-12-15); its playbook is `FACTFRONTIER-AUTOPILOT.md`, its log `factfrontier/LOG.md` on branch `claude/factfrontier`. Check the post afterwards at `facebook.com/reel/<video id>`.
  Second exception (owner, 2026-12-16): every finished Vishwalokaya video also goes to the විශ්ව ලෝකය **YouTube** channel
  without asking, through social-stats (see the `post-video` skill). Its Facebook and Instagram posts still need the yes.
- First post: Sigiriya (video3), 2026-12-06, reel 1875233243825178.
- FactFrontier #1 (octopus, `ff01-octopus-hearts.mp4`), 2026-12-11: FB reel 29834123986227769, Instagram media 18094330310310722,
  YouTube `QteGUJbf9Rs`. Hosted on a release of the public repo `deepalweb/factfrontier-media` (Litterbox was down).
- Video 13 (lion flag, `video13-lion-flag.mp4`), 2026-12-11: FB reel 1154789287473965, Instagram media 18436052365145281.
  YouTube refused at the time (Windsor trial limit; Windsor is gone now).

## Not solved yet
- **Sinhala font**: Nirmala UI is a stand-in; an open heavy rounded Sinhala font would match the style better.
- **Music**: none yet (Openverse CC0/CC BY possible, credit CC BY in the description).
