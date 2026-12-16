# How to make a video (owner's guide)

This guide is for you, the owner. Claude does the building, rendering and posting. You give the idea, the Sinhala voice,
a quick check, and a "yes" before anything goes public. One video takes about **10–15 minutes of your time**.

---

## The whole process at a glance

| # | Step | Who | Time |
|---|---|---|---|
| 1 | Give the idea or topic | You | 1 min |
| 2 | Write the script | Claude | 2 min |
| 3 | Approve or change the script | You | 2 min |
| 4 | Record the Sinhala voice in AI Studio | You | 5 min |
| 5 | Build, check and render the video | Claude | 15–30 min |
| 6 | Watch it once **with sound** | You | 1 min |
| 7 | Approve the caption and say "yes" to post | You | 1 min |
| 8 | Post to Facebook and check it's live | Claude | 2 min |
| 9 | Upload to TikTok by hand (optional) | You | 2 min |

---

## Step 1: Give the idea

Open the `C:\dr-tech-videos` folder in the Claude app's Code tab and type your idea. Say **what**, **which page** and
**how long**, if you know them. Examples:

- `New History video: Ruwanwelisaya, how did they build it without machines. 40 seconds.`
- `Science video for Vishwalokaya: why the sea is salty.`
- `DR TECH tip video: 3 signs your laptop battery is dying. Add WhatsApp number at the end.`
- `Next CASE video. You choose a good Sri Lankan history topic.`

Claude picks the style automatically:

| Topic | Style | Looks like |
|---|---|---|
| History | Halftone Dossier ("CASE 477" series) | Old paper, stamps, dotted print |
| Science / how things work | Grid-Paper explainer | Hand-drawn diagrams on squared paper |
| Technology | Line-Art Cutaway | Clean technical line drawings |
| DR TECH service tips | Line-Art Cutaway + phone/WhatsApp end card | |
| Kids' "how things work" (Vishwa Denuma) | Cartoon with Denu the mascot | |
| Funny tips / light stories | Stickman (only when it fits) | |

Want a different style? Just say so.

## Step 2–3: The script

Claude writes about **100 words (35–40 seconds)**: a strong hook in the first 3 seconds, one idea per sentence, and a
follow line at the end. Read it and reply `ok` or tell Claude what to change.

## Step 4: Sinhala voice

**New (Dec 2026): Claude can make the voice itself** with the Gemini API (`tools/gemini_tts.py`; your key is in the git-ignored `.env`).
You only listen to the result and say `ok` or which word is wrong. The manual AI Studio way below still works as a fallback.

### Fallback: record it in Google AI Studio

1. Open Google AI Studio's speech generation.
2. Paste the script in **parts of up to about 6 lines**. Longer text gets cut off at about 48 seconds.
3. Use the **same voice and the same style instructions for every part**, so it sounds like one speaker.
4. Download each part (`.wav`).
5. Before sending, play the end of each file and make sure the last word isn't cut off.
6. Send the files to Claude **together with the exact text each part reads**. The easiest way:
   type `@` and pick the file, then paste its text under it:

   ```
   @"C:\Users\deepa\Downloads\part1.wav"
   ක්‍රි.ව. 477. විදුලිය නැතුවත්, වතුර උඩට ගිය මාලිගාවක්.
   මේ තමයි සිගිරිය. ...
   ```

> **The text is required.** Claude times the pictures and captions by matching the text to the pauses in the voice.
> Without the text, it can't do this. Timestamps aren't needed; Claude reads the real timing from the audio.

English videos don't need this step: Claude makes the English voice itself (free).

## Step 5: Claude builds the video

You don't need to do anything. Claude joins the voice parts, times every sentence, draws the scenes, adds captions and
sound effects, checks frames from every scene, renders, and compresses the video to Facebook's loudness.
The finished file appears in the main folder as `videoN-topic.mp4`.

## Step 6: Watch it once with sound

**Claude can't hear audio**, so this check is yours. Look for:

- [ ] Captions match what the voice is saying
- [ ] Sinhala words are spelled correctly on screen
- [ ] Pictures change when the voice changes topic
- [ ] Nothing is cut off at the edges, and no text hides behind the Facebook/TikTok buttons
- [ ] Sound effects aren't too loud over the voice

Tell Claude what's wrong in plain words, with the second if you can:
`at 0:12 the caption says X but she says Y` or `the 1500 scene is too fast`. Small fixes take a few minutes.

## Step 7–8: Post it

Say `post it` (or `post to DR TECH page`). Claude:

1. Writes the Sinhala caption and hashtags.
2. Shows you **the page, the video and the caption**, then waits.
3. Posts only after you reply **yes**, then sends you the live link.

What to know:

- **Reels (3–90 seconds)** go out immediately and can't be scheduled.
- **Longer videos (3 minutes and more)** go up as normal videos, and those **can be scheduled** (10 minutes to 29 days ahead).
  Say `schedule it for Saturday 7 pm`.
- A Reel's caption can't be edited later through the API. A mistake means deleting and re-posting, so read the caption
  before saying yes.
- Instagram `drtechservice` also works: `post this to Instagram too`.

## Step 9: TikTok (by hand)

TikTok isn't connected, so upload in the TikTok app yourself. Ask Claude for a
TikTok caption (shorter, with TikTok hashtags).

---

## Useful things to say

| You type | What happens |
|---|---|
| `next video` / `new History video about …` | Starts a new video |
| `give me 5 topic ideas for history` | Topic list to choose from |
| `make it 3 minutes` | Long video, voice in 5–7 parts |
| `post it` | Caption → your yes → posted |
| `improve video4` / `why do people stop watching?` | Measures the video (hook, pauses, slow parts) and lists the fixes |
| `commit and push` | Saves everything to GitHub (do this at the end of the day) |
| `pull` | Gets the latest work on another PC |

## Costs

Everything is free: HyperFrames, the English voice, sound effects, your own free Meta and Google apps (the private social-stats repo), GitHub releases for the public video link.
AI Studio (Sinhala voice) is free within Google's limits. Claude uses your Claude plan's usage; fewer change rounds = less usage.

## If something goes wrong

| Problem | Fix |
|---|---|
| Voice file ends mid-word | Re-generate that part in AI Studio with fewer lines |
| Captions out of time with the voice | Tell Claude the second and the words; it re-times that sentence |
| "Page not connected" or a token error when posting | Run **Check connections** in social-stats; Claude tells you which token to make again |
| Video too big or too quiet | Claude re-runs the finishing step |
| New PC | Follow "Use it on another PC" in `README.md` |
