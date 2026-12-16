---
name: improve-video
description: Make a DR TECH or Vishwalokaya short hold viewers longer - check a script or a finished video against the retention rules (payoff hook in 2 s, 30-45 s, a visual change every 3-4 s, an 8-beat plan with a promise, two open loops and the best point last, a progress bar, one ask, a loop ending), measure it, and fix it. Use it whenever the owner says improve, better, more views, people stop watching, retention, hook, too slow, boring, "why no views", or before rendering any new video (make-video calls it at the script and before the final render).
---

# Improve a video (retention)

People decide in the first 2 seconds and leave at any slow stretch. The owner's numbers agree: the 30–33 s Reels
were the right length but lost viewers at a slow opening, posts asking for comments got more engagement, and the best
Reel opened with a question ("මිනිත්තු 3කින්..."). Each rule below has a reason; apply it with judgment, not as a form.

Use it in two places:
- **On a script** (before the owner records the voice): fixes cost nothing here. This is where most of the gain is.
- **On a finished video** (`videoN-*.mp4` + its project folder): measure, report, fix what doesn't need a new voice,
  and say clearly what does.

## What the page's own numbers say (Facebook Reels, last 30 days, read 2026-12-10)
Average watch time per reel was only 2–13 s, on about 200 plays each:
- Best: "why did 3 empires fight for this island?" (12.8 s) and "what if the British came before Mahinda?" (10.9 s).
  Both open with a big question about Sri Lanka itself, with stakes and something to argue about.
- Worst: scam tips (2.1 s) and the English water video (2.4 s).

Lessons, now hard rules for Vishwalokaya:
- **Never speak a title.** No "ගොනුව 07: … බලමු" in the voice. That 5–6 s of ceremony is where people left.
  Show the series name as a small chip on screen instead.
- **Real value by 5 s.**
- **30–34 s target (40 s at most).** Videos 9–11 ran 71–75 s; the share watched is what Facebook rewards.
- **Our Gemini voice is slow** (about 2.1 words/s after the speed-up). Write 75–80 words and use `atempo` 1.12–1.2.
  Squeeze pauses to ≤ 0.3 s (`stop_silence=0.2`).
- **Curiosity-gap hook.** Line 1 asks something whose answer is the last beat, so leaving early means never finding out.
- **Visuals change every 2–3 s in the first 10 s, every ~2 s from 10 to 25 s** (where viewers leave), then every 3–4 s.
- **Don't answer the hook before the end; re-hook every 7–8 s** (see the Script gate in `make-video`).

## The rules

| # | Rule | Pass when | Why |
|---|---|---|---|
| 1 | **Payoff hook** | The first line says the result or asks the question, in ≤ 2 s of speech, with big on-screen text from frame 1 | "This river water becomes your tap water in 6 steps" beats a slow setup. Keep the owner's question format ("මිනිත්තු 3කින්...?") |
| 2 | **Speech from frame 1** | First speech ≤ 0.3 s; no logo, title card or silent intro first | Any silent opening is a swipe |
| 3 | **Length** | 30–45 s | Long enough to explain, short enough to finish |
| 4 | **No dead air** | No pause in the voice over ~0.45 s | Pauses read as "the video is over" |
| 5 | **Visual change every 3–4 s** | Longest stretch without a new picture ≤ 4 s | Our "jump cut": a new scene, a punch-in, a camera move, a new element entering, a cutaway card |
| 6 | **Promise + two open loops** | A promise by ~5 s ("පියවර 3කින් තේරුම් ගන්න"), then two hints that something better is coming, around 35 % and 65 % of the way (see the beat plan) | One tease at the start is forgotten by 15 s; a loop in the middle restarts the reason to stay |
| 7 | **Give before you ask** | Real value by ~10 s; the best point saved for last; no follow/comment ask before the end | "Most reels break: they ask before they give" |
| 8 | **Progress** | Step videos show a segmented progress bar at the top (one segment per step, inside the safe zone, y ≈ 300) or a "පියවර 3/6" chip. **Never in horror** | People finish what they can see the end of; in horror it kills the mood |
| 9 | **One ask** | The last line asks for one thing only (see the beat plan for which, per page) | Comments push reach; the owner's comment posts did better |
| 10 | **Loop** | The last frame matches or leads into the first (same picture, or the last sentence runs into the first); the ask itself sits on a new payoff picture, and only the last ~0.5 s returns to the opening | A smooth replay counts as more watch time; reusing the opening drawing for the whole ending looks lazy (owner's review, video 21) |

## The 8-beat plan (from a viral-format reel, 1.3K comments; the formula is generic, its look is not ours to copy)

Lay every script on these beats. Times are for a ~35 s video; scale them for longer ones.

| Beat | ~Time | What it does |
|---|---|---|
| 1 Hook | 0–2 s | The result or the question |
| 2 Promise | 2–5 s | What they get if they stay |
| 3 Value | 5–12 s | Pay part of it off right away |
| 4 Open loop 1 | ~12 s | "ඒත් 3 වෙනි එක තමයි කවුරුත් දන්නේ නැති එක" |
| 5 Value | 12–22 s | Deliver again |
| 6 Open loop 2 | ~22 s | Raise the stakes |
| 7 Best value | 22–32 s | The strongest point, kept for last |
| 8 One ask | 32–35 s | One thing only, then loop to the start |

How the beats change by type:

| Type | Value = | Loops = | Progress bar | The ask |
|---|---|---|---|---|
| Science / how things work (Vishwalokaya) | each step | "the real magic is in step 3" | yes | "ඊළඟට මොකක් ගැනද දැනගන්න ඕනේ? Comment කරන්න" |
| History "CASE" (Vishwalokaya) | each fact, told as a **clue** | the mystery ("ඒත් වතුර උඩට ගියේ කොහොමද?") | optional | "ඊළඟ CASE එක මොකක්ද වෙන්න ඕනේ?" |
| Horror / strange stories | clues and creepy details | suspense ("ඒත් ඒ රාත්‍රියේ...") | **never** | "Comment 'PART 2' කරන්න" (part-2 series) |
| Folk tales | the story | one loop before the ending | no | the moral is beat 7; ask which tale next |
| DR TECH tips | each tip | "tip 3 saves the most money" | yes | a comment keyword: "Comment LAPTOP, we'll send the checklist on WhatsApp" (answer by hand; it brings leads) |

A loop must be paid off later in the same video, or with a "PART 2" that really gets made. A loop that goes nowhere
costs trust.

**Facts in a hook must be true.** A tease is a promise. Check any history or science claim before using it.
Example: the 1854 London (Broad Street) cholera outbreak ended when John Snow had the pump handle removed, not because
of water-treatment steps, so "Step 6 is why the 1854 outbreak stopped" would be false. A true version: "1854 London:
one water pump killed 600 people. Step 6 is why that can't happen today."

**Captions in two languages: only if the owner asks.** The owner's briefs have said "no English subtitles". If they want
both, keep Sinhala as the main line and add one small English key word under it (not a second full line). Never
let captions cover the safe zone's bottom or right edges.

## On a script

Score the draft against rules 1, 3, 6, 7, 8, 9 and 10 (the rest are build rules). Rewrite it onto the 8-beat plan,
using the row for its type, before the owner records:
1. Line 1 = the payoff or the question. Move the setup later or drop it.
2. Line 2 = why it's hard; by ~5 s a **teaser line** promising a surprise at the end (open loop 1). Video 18 lacked it
   and its promise came at 11 s, past where viewers leave (13–15 s).
3. First real fact by ~10 s; loop 2 at ~55–65 %; the best point last, paying off the teaser. Steps numbered, if it has steps.
   (Full checklist: the "Script gate" in `make-video` step 2; a script must pass all of it.)
4. Last line = the one ask, written so it can lead back into line 1 for the loop.
5. Count: about 100 Sinhala words ≈ 35–40 s at the owner's AI Studio speed (×1.15).
Show the owner the before/after first lines side by side, so the change is easy to approve.

## On a finished video

1. Measure (from the repo root):
   ```
   bash .claude/skills/improve-video/audit.sh videoN-topic.mp4 topic/voice.wav
   ```
   It prints length, first speech, pauses ≥ 0.4 s, visual-change times and the longest stretch without a change.
   The change detector samples at 2 fps with a low threshold, because drawn scenes change softly. Trust it to find
   the slow parts, and check a snapshot before acting on one number.
2. Read the script and the opening frames (`snapshot --at 0,0.5,1,2`), and score all the rules.
3. Report in this format, with no extra text before the table:

   | # | Rule | Now | Fix | Needs new voice? |
   |---|---|---|---|---|

   Then a one-line verdict and the 2–3 fixes that matter most, in order.
4. Fix what needs no new voice, after the owner says which ones:
   - **Pauses (rule 4):** shorten the gaps in `voice.wav`, not the words. Cap each pause at ~0.3 s by cutting audio at
     the measured silence spans (ffmpeg `atrim` + `concat`, or `silenceremove=stop_periods=-1:stop_duration=0.3:stop_threshold=-35dB`),
     keep a copy as `voice-orig.wav`, then re-run `align_si.py` and shift `S` times. Listen-check is the owner's.
   - **Slow stretches (rule 5):** add a change every 3–4 s inside the stretch: punch-in (scale 1→1.12 over 0.4 s),
     a new label or arrow drawing in, a cutaway card, a camera pan to the next part of the drawing. Time each to a word.
   - **Hook text (rule 1):** big on-screen headline visible from frame 0 (no fade-in from 0 opacity at t=0; use a
     punch-in from scale 1.15 instead).
   - **Progress (rule 8):** a segmented bar at the top inside the safe zone (y ≈ 300, x 120–888), one segment filling at
     each step start; or a small "පියවර 3/6" chip. Skip for horror.
   - **Ask card + loop (rules 9, 10):** an end card with the question on screen; the last 0.5 s returns to the first
     scene's picture so the replay is seamless.
5. Changes to the words (hook, tease, question) need new voice lines. Ask the owner to record **only those lines**
   in AI Studio, same voice and style, and send them with their text. Splice them in (`ffmpeg concat`), re-align.
6. Render, finish (make-video step 6), re-run `audit.sh`, and show the before/after numbers.

## Keep it cheap

One report, one round of fixes. Don't re-run the full audit after each small edit; run it once at the end.
