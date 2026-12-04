# DR-Tech-Videos — faceless short-video factory

Vertical (1080×1920) faceless Shorts/Reels made with **HyperFrames** (HTML → MP4) and Claude Code, all free tools.
New PC? Run `setup.ps1` once (see README.md).

## Channels (owner: DR TECH, Pita Kotte, Sri Lanka; audience speaks Sinhala)
| Channel | What | Style to use |
|---|---|---|
| FB `drtechserviceslk` + TikTok `@drtechservices` + YouTube `@drtechlk` Shorts | Home/on-site IT repair, laptops, printers, Azure for SMEs. Goal: calls/WhatsApp leads | **Line-Art Cutaway** (`CHANNEL-STYLE.md`); end card with phone/WhatsApp |
| TikTok `@drtechai` | AI & digital-growth tips (best post: TikTok-ads tip, ~10× others) | **Dark Tech Keynote** or the dark Myth-or-Fact look |
| FB `vishwalokayai` "විශ්ව ලෝකය AI Stories" | Sinhala horror / facts / strange stories | Horror: Liminal Found Footage or Woodcut; facts/explainers: **Grid-Paper Sinhala Explainer** (`GRID-EXPLAINER-STYLE.md`, main style) or Halftone Dossier; folk tales: Shadow Puppetry or Red Paper-cut. No copyrighted characters (Marvel etc.) |
| same page, **Vishwa Denuma** series | "How things work" + local-angle knowledge, 30–40 s | **Cartoon style drawn in code** (`vishwa-denuma/CARTOON-STYLE.md`, mascot Denu); template `vishwa-denuma/01-ship-cartoon/`. Reference page: `vishwa-denuma/REFERENCE-onnaithin.md` |
Tips/how-to posts beat plain promos. Opuscar style guides: `opuscar-styles/` (index in its README).

## Folder map
- `CHANNEL-STYLE.md` — the Line-Art Cutaway rules for vertical video (palette, type, layout, motion, sound).
- `GRID-EXPLAINER-STYLE.md` — Grid-Paper Sinhala Explainer (hand-drawn world + travelling camera + 2-word red-highlight captions), reverse-engineered from a reference page; copy the grammar, never their content.
- `charge-cutaway/` — **template to copy for new DR TECH videos** (video 1 in Cutaway style).
- `water/` — video 2 (Vishwalokaya, Grid-Paper Explainer, Sinhala): **template for Sinhala explainers**; plan in `water-script.md`.
- `water-en/` — English cut of video 2 (Kokoro am_michael, one clip per line → `tools/align_en.py` maps script words + scene times onto the voice via `assets/timemap.js`). Captions up to 3 words for English.
- `charge/` — video 1 in the dark Myth-or-Fact style. `sky/` — first test.
- `STORYLINES.md`, `SCRIPT.md`, `charge-script.txt` — video 1's planning files (pattern for new videos).
- `*.mp4` at the root — finished videos. Each project's `renders/` is git-ignored.

## Workflow for a new video (keep it cheap: fewer rounds)
1. Idea → 3 storylines (only if asked) → script (~100 words ≈ 35–40 s) → user approves.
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
- **Voice + word timings in one step** (Microsoft edge-tts, online; commercial terms unclear):
  `%USERPROFILE%\.hfvenv\Scripts\python.exe tools/si_tts.py script.txt voice.mp3 words.json --rate +10%` (voices `si-LK-SameeraNeural` male, `si-LK-ThiliniNeural` female).
  Then write `assets/words.js` (`window.WORDS=[[text,start,end],…]`); the captions read it. No Parakeet needed.
- **Font**: copy `C:\Windows\Fonts\NirmalaB.ttf` into `assets/fonts/` (git-ignored: Microsoft font, not redistributable).
- **Finish**: loudness-normalise the render to −11 LUFS: `ffmpeg -i renders/x.mp4 -c:v copy -af loudnorm=I=-11:TP=-1:LRA=6 -c:a aac -b:a 192k out.mp4`.
- Use `python -I -X utf8` when printing Sinhala (the Windows console is cp1252).

## Not solved yet
- **Sinhala font**: Nirmala UI is a stand-in; an open heavy rounded Sinhala font would match the style better.
- **Music**: none yet (Openverse CC0/CC BY possible, credit CC BY in the description).
