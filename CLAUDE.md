# DR-Tech-Videos — faceless short-video factory

Vertical (1080×1920) faceless Shorts/Reels made with **HyperFrames** (HTML → MP4) and Claude Code, all free tools.
New PC? Run `setup.ps1` once (see README.md).

## Channels (owner: DR TECH, Pita Kotte, Sri Lanka; audience speaks Sinhala)
| Channel | What | Style to use |
|---|---|---|
| FB `drtechserviceslk` + TikTok `@drtechservices` + YouTube `@drtechlk` Shorts | Home/on-site IT repair, laptops, printers, Azure for SMEs. Goal: calls/WhatsApp leads | **Line-Art Cutaway** (`CHANNEL-STYLE.md`); end card with phone/WhatsApp |
| TikTok `@drtechai` | AI & digital-growth tips (best post: TikTok-ads tip, ~10× others) | **Dark Tech Keynote** or the dark Myth-or-Fact look |
| FB `vishwalokayai` "විශ්ව ලෝකය AI Stories" | Sinhala horror / facts / strange stories | Horror: Liminal Found Footage or Woodcut; facts: Halftone Dossier; folk tales: Shadow Puppetry or Red Paper-cut. No copyrighted characters (Marvel etc.) |
| same page, **Vishwa Denuma** series | "How things work" + local-angle knowledge, 30–40 s | **Cartoon style drawn in code** (`vishwa-denuma/CARTOON-STYLE.md`, mascot Denu); template `vishwa-denuma/01-ship-cartoon/`. Reference page: `vishwa-denuma/REFERENCE-onnaithin.md` |
Tips/how-to posts beat plain promos. Opuscar style guides: `opuscar-styles/` (index in its README).

## Folder map
- `CHANNEL-STYLE.md` — the Line-Art Cutaway rules for vertical video (palette, type, layout, motion, sound).
- `charge-cutaway/` — **template to copy for new DR TECH videos** (video 1 in Cutaway style).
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

## Not solved yet
- **Sinhala voice**: Kokoro has none. Options: the owner's own recording (best for DR TECH) or Microsoft Sinhala voices via edge-tts (online; commercial terms unclear).
- **Sinhala captions**: Parakeet can't; time captions from the known script + voice file instead.
- **Sinhala font**: add Noto Sans Sinhala to `assets/fonts/` with `@font-face`.
- **Music**: none yet (Openverse CC0/CC BY possible, credit CC BY in the description).
