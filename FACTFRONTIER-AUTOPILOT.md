# FactFrontier autopilot (daily cloud task)

The owner's decision on 2026-12-11: FactFrontier videos are made **and posted without asking** by a cloud scheduled task.
This replaces the "get a yes before posting" rule **for FactFrontier only**. Every other page still needs the owner's yes.

## Audience and post time (owner, 2026-12-16): the **US**
- Write for Americans: US spelling (liter, vapor, color), °F first then °C, miles first then km, US examples.
- Post at **8:00 PM US Eastern (5 PM Pacific), every day** (owner, 2026-12-25). In the queue set `post_after` (UTC) to
  **01:00 UTC on the day AFTER today's date**: the video made on 25 Dec gets `2026-12-26T01:00:00Z` = 8 PM ET on 25 Dec
  (6:30 AM on 26 Dec in Sri Lanka). From 14 Mar 2027 (US summer time) use 00:00 UTC on the day after.
  The build still starts at 7:00 PM Sri Lanka time, about 11 hours before; `ff-post.yml` waits and then starts the posting.
  Videos up to 24 Dec 2026 were planned for 12 PM ET (weekends 11 AM ET); judge "on time" by the plan that applied that day.
- Data so far (2026-12-16) was too thin to pick a time from views; re-check after 2 weeks of posts at these times.

## US content plan (owner, 2026-12-22) — this section wins over the Weekly plan below
**Niche:** *the hidden science of everyday things* for Americans — things a US viewer touches, eats, feels or sees every
day (kitchen, home, body, phone, car, weather), plus "how it works" stories of everyday objects (the 2,700-year-old lock held
83 % of viewers, our best). No pure history, no politics, nothing that needs real footage.
**One format, every day, Saturday too:** a ~40 s Short in the `sea/` cartoon look (hero with a face, warm/sky background,
thick outlines, wobble lines), on the Script formula: question hook in line 1 → lock-in (2-3 lines) → block 1 → re-hook 1 →
block 2 → re-hook 2 → payoff → spoken A/B quiz → loop, with the progress bar. No teasers, no 16:9 deep dives, no "best bit" repeats.
**Titles:** a question ("Why Does…?", "How Does…?", "What Happens When…?"). **Thumbnail:** hero + 2 big words, black + red.
**Captions (Facebook/Instagram/YouTube):** line 1 = the quiz question, then "A: … / B: …", then 1-2 lines, then 3-5 hashtags.
**Never** write "comment", "comment A or B", "like", "share" or "follow" in a caption (Meta demotes posts that ask for
engagement); the ask is spoken in the video. **US angle:** a US example in the hook or the steps (Thanksgiving, movie
theaters, snow days, road salt, the 4th of July…), °F first, US spelling. Never repost a video; every day is new.
**Three pillars (owner, 2026-12-23, from YouTube Studio ideas; replaces the earlier 22 Dec topic list):** rotate them, never the same
"What if" or "Myth check" two days in a row. **How it works** = a small mystery in an everyday object. **What if** = one big change, then the
real numbers. **Myth check** = the thing mom told you; give the true answer in the payoff, kindly. Titles for these two start "What If…?"
and "Can / Does … Really…?". The look, length, quiz and captions stay exactly the same for all three.
**Plan (facts to use and limits; write the script yourself on the formula):**
| Date | Pillar | Title | US hook idea | Facts to use (and limits) |
|---|---|---|---|---|
| Tue 22 Dec | (done) | Why Does Heat Kill Your Phone Battery? | a phone left on a hot car dashboard | as in the Week 3 table |
| Wed 23 Dec | **How it works** | Why Do Plane Windows Have a Tiny Hole? | the little hole you notice on every flight | A cabin window has layers (panes). The tiny "breather hole" is in the middle pane: it lets cabin air into the gap, so the pressure on both sides of that pane is equal and the strong outer pane carries the load. It also lets moisture out, so the window fogs less. If the outer pane fails, the middle one is the backup. No numbers. Do not mix in the round-window story. |
| Thu 24 Dec | **Myth check** | Can Wet Hair Really Give You a Cold? | mom's warning before the school bus | No: colds come from viruses, not from wet hair or cold air by themselves. You catch one from an infected person (droplets, hands, surfaces). Colds are more common in winter partly because people spend more time indoors, close together. Wet hair does make you feel colder. Say "by itself"; no medical advice, no claims about immunity. |
| Fri 25 Dec | **What if** | What If All the Rain Fell at Once? | every cloud over America emptying together | USGS: if all the water in the atmosphere fell at once, it would cover the whole Earth with only about 1 inch (2.5 cm). The surprise is how LITTLE it is. Why it keeps raining: water evaporates and falls again, over and over (water cycle). Say "about 1 inch, spread evenly over the globe". |
| Sat 26 Dec | **How it works** | Why Can You See Your Breath When It's Cold? | a snowy morning at the bus stop | Your breath is warm and holds water vapor (invisible gas). Cold air cools it fast, the vapor condenses into tiny water droplets = a little cloud. On warm days it stays vapor. |
| Sun 27 Dec | **Myth check** | Does Swallowed Gum Really Stay in You for 7 Years? | what every kid on the playground was told | No (Mayo Clinic: "simply not true"). The body cannot fully break down the gum base, but it does not get stuck: it moves along with your food and leaves, usually within days. Swallowing a lot, often, can rarely cause a blockage, so gum is for chewing. No other medical claims. |
| Mon 28 Dec | **How it works** | Why Do Your Ears Pop on a Plane? | holiday flights home | Air pressure drops as the plane climbs; air trapped behind the eardrum pushes out; the Eustachian tube (ear to throat) opens and lets air through = the pop. Swallowing or yawning helps open it. No medical advice beyond that. |
| Tue 29 Dec | **What if** | What If the Moon Disappeared Tonight? | walking the dog under a full moon | Nights get much darker. Ocean tides shrink to less than half, but do not stop, because the Sun pulls on the sea too. Over a very long time Earth's tilt could wobble more, which would change the seasons; nobody would notice that in a lifetime. No exact tilt numbers, no "all life dies". |
| Wed 30 Dec | **Myth check** | Does Sugar Really Make Kids Hyper? | cookies and candy at a holiday party | A 1995 review of blinded studies (JAMA) found sugar did not change children's behavior. In a 1994 study, moms who were told their sons had sugar rated them more hyper, though none had any. Say "studies found no effect"; a small effect in some kids can't be ruled out. Exciting parties are a likely reason. Never say sugar is healthy. |
| Thu 31 Dec | **How it works** | How Do Fireworks Get Their Colors? | New Year's Eve fireworks | Metal salts glow in colors when heated: strontium red, sodium yellow/orange, barium green, copper blue. Gunpowder lifts and bursts the shell. Safety line: leave fireworks to professionals. |
| Fri 1 Jan | **What if** | What If Earth Suddenly Stopped Spinning? | you are moving right now, even on the couch | The ground at the equator moves about 1,000 mph (1,600 km/h). If it stopped at once, air, oceans and loose things would keep going: giant winds and waves. Less at higher latitudes, almost nothing at the poles. We don't feel it because everything moves together at a steady speed. End calm: nothing natural can stop Earth suddenly. Cartoon tone, no people hurt. |
| Sat 2 Jan | **How it works** | Why Does Salt Melt Ice on the Road? | salt trucks before a snowstorm | Salt dissolves in the thin layer of water on ice; salty water freezes at a lower temperature than plain water (32 °F / 0 °C), so the ice melts. Very cold days: salt works less well. No exact low-limit numbers. |
| Sun 3 Jan | **Myth check** | Does Lightning Never Strike the Same Place Twice? | the Empire State Building in a storm | It does, often: NASA calls the saying a myth. Tall, pointy, isolated things get hit most. The Empire State Building is hit about 25 times a year; its lightning rod carries the charge safely to the ground. Safety line: when you hear thunder, go indoors. |
| Mon 4 Jan | **How it works** | How Does Your Phone Know Which Way Is Up? | turning your phone sideways for a video | An accelerometer chip: a tiny mass on springs; when the phone tilts, gravity moves the mass a little; the chip measures that change and the screen rotates. Keep it simple, no maker names. |
| Tue 5 Jan | **How it works** | Why Does Your Microwave Heat Food Unevenly? | the cold middle of a microwave burrito | Microwaves heat the outer few centimeters (about an inch) of food; the middle heats more slowly by conduction; that's why you stir or wait. Turntables help even it out. |
After 5 Jan, keep the same niche, format and three pillars: take the next unused Idea bank topic that fits the niche (skip history-only ones),
give it a US hook, and never repeat a topic in LOG.md. The Saturday deep-dive rule below no longer applies.

## Weekly plan (old, before 22 Dec)

| Day | Series (same every week) | Format |
|---|---|---|
| Mon | **Where does it go?** (toilet water, rubbish, a flushed tissue, rain on a road…) | Short, 35–45 s |
| Tue | **Your phone, explained** (GPS, touchscreen, Wi-Fi, battery, camera…) | Short |
| Wed | **Kitchen science** (microwave, fridge, pressure cooker, why onions sting…) | Short |
| Thu | **Your body** (sleep, hiccups, goosebumps, why we yawn…) | Short |
| Fri | **Teaser for Saturday**: one striking fact from Saturday's topic, ends "Full video tomorrow" | Short |
| Sat | **Deep dive**: Saturday's topic in full, 16:9 (1920×1080), **4–6 min** for now | YouTube video + FB video |
| Sun | **Best bit**: the best fact from Saturday re-made as a vertical short, ends "Full video on our channel" | Short |

Shorts go to YouTube Shorts (Facebook and Instagram by hand since 2026-12-28, see step 5).
**Saturday's deep dive is posted by the owner by hand (owner's rule 2026-12-15):** make it, commit the MP4 and a
`ffNN-slug.txt` with the title, description, tags and thumbnail file name, but do NOT write post-queue.json that day.
Log it as "made, owner posts manually".
Week 1 (11-13 Dec) is done: octopus, water teaser, tap-water deep dive, water pump. Its other planned topics were dropped.
Week 2 topics (owner approved 2026-12-14), facts checked:
| Date | Topic | Facts to use (and limits) |
|---|---|---|
| Mon 14 Dec | Where does the toilet waste on a plane go? | Vacuum toilet: a valve opens, lower pressure on the tank side pulls everything down fast; in flight the cabin-to-outside pressure difference does the work, on the ground a vacuum pump. Waste goes to a sealed tank at the back; planes do not dump it in flight; after landing a service truck ("honey truck") sucks it out. Do not mention "blue ice". |
| Tue 15 Dec | Why your touchscreen ignores gloves | Capacitive screen: a grid of electrodes holds a tiny electric field; a bare fingertip conducts and changes it at that spot; an ordinary glove does not conduct, so nothing changes. Touchscreen gloves have conductive thread in the fingertips. |
| Wed 16 Dec | Why popcorn pops | Each kernel holds a little water inside a hard, sealed shell. Heat turns it to steam, pressure builds, the shell bursts and the soft starch puffs into foam that sets. No exact temperatures or pressures. |
| Thu 17 Dec | Why we hiccup | The diaphragm (breathing muscle under the lungs) twitches suddenly, air rushes in, and the vocal cords snap shut, making the "hic". Say the exact cause is often unknown; no cures promised. |
| Fri 18 Dec | Teaser: "Your house key has a secret code cut into it" | Ends "Full video tomorrow". |
| Sat 19 Dec | Deep dive: how a lock and key really work (16:9, 4-6 min) | Pin tumbler: pairs of pins of different lengths, springs push them down, the right key lifts every gap to the shear line, the plug turns. Linus Yale Jr. made the modern flat-key pin tumbler lock in the 1860s (no single year). A wooden pin lock was found in the ruins of Sargon II's palace at Khorsabad (about 2,700 years old). Do not say 4,000 or 6,000 years. |
| Sun 20 Dec | Best bit: the ancient wooden lock from Khorsabad | Same facts as Saturday. Ends "Full video on our channel". |
**This week (17-20 Dec) follows `factfrontier/briefs/` (owner, 2026-12-16): every day is a Short posted automatically,
including Saturday. Thu hiccups, Fri house-key code, Sat the 2,700-year-old wooden lock, Sun the fridge moves heat.**
Week 3 topics (owner approved 2026-12-15, from viral research: hidden danger or surprise in something ordinary, question titles), facts checked:
| Date | Topic | Title idea | Facts to use (and limits) |
|---|---|---|---|
| Mon 21 Dec | Where does a lost party balloon go? | Where Does a Lost Balloon Actually Go? | Helium balloon rises; air pressure drops so it expands; most burst high up into pieces (do not give a height); some drift far and slowly come down when the helium leaks. Pieces fall as litter; animals (turtles, seabirds) can mistake them for food, and strings can tangle them. |
| Tue 22 Dec | Why heat is your phone battery's worst enemy | Why Does Heat Kill Your Phone Battery? | Apple: using or charging above 35 C (95 F) air temperature can permanently reduce battery capacity. Heat speeds up the chemical wear inside a lithium-ion battery. Tips: no charging in hot cars or in direct sun. |
| ~~Wed 23 Dec~~ (moved to the Idea bank) | Why you must never throw water on a grease fire | Why Water Makes a Grease Fire Explode | Water is denser, sinks under the hot oil, turns to steam instantly, the steam bursts up and throws burning oil out. Safe way: turn off the heat, cover with a lid; a kitchen fire extinguisher. Never carry the pan. |
| ~~Thu 24 Dec~~ (moved to the Idea bank) | Why ice cream gives you brain freeze | Why Does Ice Cream Hurt Your Brain? | The brain is not frozen. Cold hits the roof of the mouth; blood vessels there tighten then widen quickly; a nerve carries the signal and the pain is felt in the forehead ("referred pain"). Say "scientists think". Harmless; pressing the tongue to the roof of the mouth warms it. |
| ~~Fri 25 Dec~~ (replaced by the US content plan) | Teaser: "3 things every fire needs" | 3 Things Every Fire Needs | Fire triangle: heat, fuel, oxygen. Ends "Full video tomorrow". |
| ~~Sat 26 Dec~~ (replaced) | Deep dive: how fire works and how an extinguisher stops it (16:9, 4-6 min) | How a Fire Extinguisher Stops a Fire | Remove any one side of the triangle and the fire dies. Water cools (heat); a lid, sand or foam smothers (oxygen); CO2 pushes oxygen away and is for electrical and liquid fires; never water on grease or electrical fires. No brand or class tables beyond this. |
| ~~Sun 27 Dec~~ (replaced) | Best bit: the grease-fire steam burst | Never Do This to a Kitchen Fire | Same facts as Wednesday. Ends "Full video on our channel". |
Titles: prefer the question form (27 of the top outliers in the 2026-12-15 research used it).

After week 3, take the next unused topic from the **Idea bank** below; when it runs out, pick topics yourself with the same hook types. Never repeat one in `factfrontier/LOG.md`.
Shorts: 35-45 s. YouTube data (2026-12-14): the 41 s octopus kept 58 % of viewers, the 71 s water short 33 %.

## Script formula (from the top viral science Shorts, 2026-12-15)
Studied: SciShow (neutron stars, 4.4x), MinuteEarth (rabies, 4.2x), Life Noggin (space dark, 5x; amoeba, 4.5x), Veritasium
(escalator, 5.8x), Branch Education (GPU, 5.6x), Kurzgesagt (kitchen, 5.1x). Copy the **structure**, never their words or topics.
1. **Hook, first sentence, 0-3 s.** Use one of these four types:
   - Impossible number + you: "One teaspoon of this weighs a billion tons, and it might be in your jewelry."
   - Contradiction question: "Why is X if Y?" ("Why is space dark if the sun is so bright?")
   - Reversal: "X isn't trying to A. It's trying to B."
   - Start mid-action: "As the crowd stepped on, the motor began to speed up..."
   No intro, no "Did you know", no channel name. The hook is also the on-screen title card for 2 s.
2. **Lock-in, 3-9 s: 2-3 short sentences** (owner, 2026-12-27, from a scriptwriting reel). They make the hook bigger and give a
   reason to stay: what is odd about it, what is at stake, or what most people get wrong. Put the US angle here.
   **Never answer the hook here**, and no background facts yet.
3. **Block 1, 9-17 s:** the first real step. **Block 2, 20-28 s:** the next step. Chain sentences with "but", "so", "which means".
   Each step has one concrete number or one picture change. Never two facts in one sentence.
4. **Two re-hooks, one short line each:** re-hook 1 after block 1 (about 17 s), re-hook 2 after block 2 (about 28 s, the bigger one).
   Each opens a **new question** and the very next lines must answer it with something **new**. Write it for this topic
   ("Landing is where it gets tricky."). **Do not use "here's the strange part"** (it was in all 12 scripts from popcorn to gum), and
   never use the same re-hook line as any of the last 7 scripts. New picture and a sound on each re-hook.
5. **Payoff last, tied back to the hook's word** (neutron stars → "the gold in your ring"). The last spoken line is the
   payoff, short, so the video loops into the hook.
6. **Spoken A/B quiz last (owner's rule 2026-12-15, model `sea/`):** after the payoff the voice says
   "Quick quiz! <question>? Comment A, for <answer>. Or B, for <wrong answer>." The commas make Kokoro say "A" and "B"
   clearly (without them Parakeet heard "Common"). A is a fact from this video; B is a short, plainly wrong option.
   On screen: a speech-bubble card with the question, the blue "A …" pill pops as "A" is spoken, the orange "B …" pill as
   "B" is spoken, then "COMMENT A OR B" pulses, a small "Follow FactFrontier" chip stays on the card. End by bringing back
   the hook's title banner so the video loops. Put the same question as the first line of the description.
**Script check before the voice (fix the script until all are yes):** lock-in has 2-3 sentences? The hook's answer is not
given before the payoff (for a Myth check: no "it's not true" early; gum on 27 Dec gave it away in line 4)? Two re-hooks, both new
wording? Something new after each re-hook? Payoff answers the hook?
This order wins over older wording in the skills and in old scripts. Model script: `factfrontier/briefs/2026-12-28.md`.
Length 38-45 s with the quiz, about 100-120 words. Sentences under 15 words. Run the draft through `improve-video`'s script check.

## Idea bank (use after week 3, in this order; skip any already in LOG.md)
Each was picked for one of the four hook types and checked against textbook facts. Keep to the facts given.
| Series | Title idea | Hook type | Facts to use |
|---|---|---|---|
| Kitchen science | Why Water Makes a Grease Fire Explode | Hidden danger | Water is denser, sinks under the hot oil, turns to steam instantly, the steam bursts up and throws burning oil out. Safe way: turn off the heat, cover with a lid; a kitchen fire extinguisher. Never carry the pan. |
| Your body | Why Does Ice Cream Hurt Your Brain? | Contradiction | The brain is not frozen. Cold hits the roof of the mouth; blood vessels there tighten then widen quickly; a nerve carries the signal and the pain is felt in the forehead ("referred pain"). Say "scientists think". Harmless; pressing the tongue to the roof of the mouth warms it. |
| Kitchen science | How Does a Fire Extinguisher Stop a Fire? | Question | Fire triangle: heat, fuel, oxygen; remove one and the fire dies. Water cools; a lid, sand or foam smothers; CO2 pushes oxygen away. Never water on grease or electrical fires. |
| Science (December only) | Why Do Christmas Trees Stay Green in Winter? | Question | Pines and firs are evergreens: needles are thin with a waxy coating, so they lose little water when the ground is frozen, and they keep making food whenever there is light. Leafy trees drop leaves to save water. No other numbers. |
| Your body | Why Do We Shiver When We're Cold? | Question | When the body gets cold, the brain makes muscles tighten and relax very fast; moving muscles make heat; that warms you. Goosebumps are a separate reflex. No numbers. |
| Where does it go? | ~~Why Is the Sea Salty if Rivers Are Fresh?~~ Made as the model `sea/` (not posted yet, owner decides): skip. | Contradiction | Rivers carry tiny amounts of dissolved minerals from rocks to the sea; the sun evaporates water but salt stays behind; over very long times it builds up to about 3.5 % salt. |
| Your phone / Tech | Your Fridge Doesn't Make Cold. It Moves Heat. | Reversal | Refrigerant evaporates in pipes inside, taking heat in; the compressor squeezes it; coils at the back release that heat, which is why the back feels warm. |
| Kitchen science | Your Microwave Doesn't Cook From the Inside | Reversal | Microwaves heat the outer few centimetres; the middle heats by conduction, which is why food needs stirring or standing time. |
| Your body | Why Doesn't Your Stomach Digest Itself? | Contradiction | Stomach acid is strong; a thick mucus layer and bicarbonate protect the lining; lining cells are replaced every few days. |
| Your body | Your Body Makes 2 Million Blood Cells Every Second | Impossible number | About 2 million red blood cells a second, made in bone marrow; each lives about 120 days. Say "about". |
| Science | Lightning Is 5 Times Hotter Than the Sun's Surface | Impossible number | Lightning channel about 30,000 °C; Sun's surface about 5,500 °C; the sudden heat makes air expand fast = thunder. |
| Your body | Mosquitoes Don't Bite You for Food | Reversal | Only females bite; they need protein from blood to make eggs; both males and females feed on plant sugar/nectar. |
| Kitchen science | Never Mix These Two Cleaners | Hidden danger | Bleach + vinegar (or other acids) releases chlorine gas, which harms the lungs. No dose numbers. |
| Your body | Why Do We Get Fevers if Heat Hurts Us? | Contradiction | The brain raises the body's set point; scientists think the extra heat slows some germs and speeds up immune cells. Say "scientists think". |
| History (Halftone) | Why Plane Windows Are Round | Start mid-action | 1954: de Havilland Comet jets broke up in flight; investigators found metal fatigue cracks starting at a corner of a square opening; rounded corners spread stress. |
| History (Halftone) | The Bridge That Twisted Itself Apart in 1940 | Start mid-action | Tacoma Narrows Bridge, Washington, 7 Nov 1940; steady wind of about 64 km/h made the deck twist more and more until it fell; no person died. Don't say "resonance". |
| Your body | Why You Blink 15 Times a Minute | Impossible number | About 15-20 blinks a minute; each spreads tears to keep the eye wet and clean. |

## Rules for every video
- English voice, Kokoro `am_michael`, speed 1.12. Captions ≤ 3 words, spoken word in red.
- Style by category (Science → Grid-Paper, History → Halftone Dossier, Tech → Line-Art Cutaway). **Copy `sea/` for shorts** (the official
  template since 2026-12-15: its index.html has the hero, faces, wobble filter, whip-slides, progress bar and quiz card).
  Before drawing, read the full guide for that style: Science `GRID-EXPLAINER-STYLE.md`, History `opuscar-styles/halftone-dossier/STYLE.md`,
  Tech `opuscar-styles/hardcore-info/STYLE.md` + `CHANNEL-STYLE.md` (2D, vertical). Keep its palette, type and motion; topics stay ours.
- **Kid-friendly polish (official look, from `sea/`):** the audience includes kids, so every short must grab the eye at once:
  - A **hero character** for the topic (e.g. a salt grain) with a face: breathes, blinks, waves, jumps in key scenes.
  - **Faces on the big objects** (sun, cloud, rock…), simple dot eyes and a smile.
  - Bright backgrounds: sky gradient, or a warm paper tone for close-ups. Thick `#22252C` outlines, 6 px.
  - `#wob` hand-drawn wobble filter on the scene svgs; soft ground-shadow ellipses under objects.
  - Scenes enter with a whip-slide + whoosh; something always moves (waves, flow dashes, drifting clouds, the hero).
  - Big rounded label tags that pop with a sound; a step progress bar at the top.
  The category style (Grid-Paper/Halftone/Cutaway) still sets the palette and type; the polish goes on top.
- **Accuracy lesson (sea/ review):** no overclaims in the payoff. "So even fresh rivers carry a little salt. That's the
  main reason…" is right; "rivers were never really fresh" was wrong. The last line must be true word for word.
- **Basic 2D only**: every beat must be one simple drawing (object, cutaway, arrows, labels). If a beat needs faces, crowds,
  real footage or 3D, change it.
- **Facts must be textbook-safe.** Only well-known, checkable facts. No shaky numbers, no "scientists say" claims you
  can't name. If unsure, leave it out. A wrong fact under the owner's name is worse than a missed day.
- Retention plan from `.claude/skills/improve-video/SKILL.md` (hook in 2 s, lock-in, two re-hooks, best point last,
  one ask, loop ending), written on the **Script formula** above. The ask is the spoken A/B quiz.
- Shorts 38–45 s (hard limit 90 s for Reels).
- **Layout (lessons from #03):** no empty scenes: from frame 1, every scene has its main drawing on screen within 0.5 s of its
  start. The main drawing fills the frame (about 70 % of the safe area's width); no small objects on a blank page. Nothing
  touches or sits behind the step bar or progress bar: keep labels at least 40 px below it. Snapshot the start and the
  middle of every scene, plus one frame per second for the first 10 s.
- Before rendering: `check` with no errors, then `snapshot` and look at every frame (overlaps, cut-off text, empty scenes).
  If it still looks broken after two fixes, do not post: log the failure instead.

## Titles, descriptions, thumbnails (from the youtube-agent audit, 2026-12-15)
- **Title:** write 10, keep the best. Each must have a **number, a name or a date** ("3 Hearts", "600 People",
  "7 Steps"); no hype words (amazing, insane, crazy, ultimate, secret); at most 2 all-caps words. Keep the subject inside
  the first 40 characters (mobile feed) and the whole title under 60 (desktop), not counting " #shorts".
  Only numbers from the checked facts.
- **Description, first two lines:** say what the viewer learns, in the words they would search for. Before posting,
  write the 3 search queries this video should win (e.g. "why does popcorn pop") and check that the title and first
  two lines contain their words. Then 3-5 hashtags. Same text on Facebook and Instagram.
- **Tags:** 5-10 plain search terms and spellings. No unrelated tags.
- **Saturday long video thumbnail:** make a 1280x720 PNG (snapshot a strong frame, add at most 3 big words that do NOT
  repeat the title), host it on the branch like the video, then call YouTube `update_video_thumbnail` {video_id,
  image_url} after the upload. If YouTube refuses (channel not verified), note it in the log and go on.
- The channel's voice profile: short plain sentences, surprising fact first, no "hey guys", no spoken title.

## Steps for one day
1. Read `factfrontier/LOG.md` and this file. If the log already has a row for today (Sri Lanka date), stop: today is done. Otherwise work out today's series and topic.
   **If `factfrontier/briefs/YYYY-MM-DD.md` exists for today, follow it**: its topic, script and style win over your own choice.
2. Write the script into `ff/NN-slug/script.txt` (NN = next number in the log).
3. Voice, transcribe, build, check, snapshot, render, compress (`make-video` skill, English path).
   Compress: `ffmpeg -i renders/x.mp4 -c:v libx264 -preset slow -crf 22 -pix_fmt yuv420p -movflags +faststart -af loudnorm=I=-11:TP=-1:LRA=6 -c:a aac -b:a 192k ffNN-slug.mp4`
4. Host: see "Hosting" below. Check the link returns 200 and the right size.
5. **Queue it for posting. Only YouTube posts by itself (owner, 2026-12-28).** Facebook and Instagram are off; the owner uploads
   there by hand if they want to. This wins over any older line here or in the task prompt that says all 3 platforms. Still write
   the full queue file, caption too (the owner can copy it), and do not log a missing Facebook or Instagram post as an error. Windsor is removed; the owner's own apps
   post from the private repo `deepalweb/social-stats` (workflow "Post FactFrontier queue", started at
   `post_after`; backup checks 00:05-06:55 UTC). Overwrite `factfrontier/post-queue.json` with:
   ```
   {"id": "ffNN-slug", "video_url": "<the raw.githubusercontent.com link>",
    "caption": "<FB + IG text: quiz question first line, then 1-2 lines, then 3-5 hashtags>",
    "quiz_answer": "A",
    "post_after": "<time from 'Audience and post time': 01:00 UTC tomorrow, e.g. 2026-12-26T01:00:00Z for the 25 Dec video>",
    "thumbnail_url": "<raw link to ffNN-slug-thumb.jpg>",
    "youtube": {"title": "<title rules above, ≤100, ends with #shorts>", "description": "<description rules above>",
                "tags": ["5-10 plain search terms"]}}
   ```
   **Thumbnail (since 2026-12-16):** take the hook frame where the title banner and hero are on screen
   (about 2.4 s; never a frame with a half caption), crop off the caption area and add 2-3 big words that make the
   question sharper without repeating the title, black line + red line, e.g. "BUT RIVERS / ARE FRESH!":
   ```
   F=$(fc-match -f '%{file}' 'DejaVu Sans:bold')
   ffmpeg -y -ss 2.4 -i ffNN-slug.mp4 -frames:v 1 -vf "crop=1080:1300:0:0,pad=1080:1920:0:0:0xF7F7F5,drawtext=fontfile=$F:text='LINE ONE':fontsize=140:fontcolor=0x22252C:x=(w-tw)/2:y=1390,drawtext=fontfile=$F:text='LINE TWO':fontsize=150:fontcolor=0xD7263D:x=(w-tw)/2:y=1580" -q:v 3 ffNN-slug-thumb.jpg
   ```
   Look at it (Read the JPG): words inside the frame (≤ 12 characters a line, smaller fontsize if longer), under 2 MB.
   Model: `ff-test-sea-thumb.jpg`. Facebook gets it as the reel cover, Instagram as the cover, YouTube as the custom thumbnail.
   Commit and push the queue with the MP4 and the thumbnail. Each platform posts each video_url once. Never queue a video that failed its check.
   You can't see the result; the owner reads it in social-stats `data/posting/log.jsonl`.
5b. **Reply to comments (owner's rule 2026-12-15: reply to as many FactFrontier comments as you can, no approval).**
   The private repo `deepalweb/social-stats` is checked out next to this one (if not: `git clone` it read-only). Read
   `data/comments/factfrontier/pending.json` (Facebook + Instagram, page "FACTFRONTIER") and
   `data/comments/english/pending.json` (YouTube, page "ENGLISH"). Overwrite `factfrontier/replies.json` here with
   `[{"page", "platform", "comment_id", "message"}]`, one per comment, copying page/platform/comment_id exactly.
   - Skip comments that are only a quiz letter (A/B/C/D): the quiz bot answers those. Skip spam, links, abuse, sales.
   - Message: English, 1-2 short sentences, friendly, in the channel voice; answer a question only with a checked fact,
     else thank them and say you'll look into it. An emoji is fine. Never promise anything, never ask for personal info.
   - Never touch social-stats itself: social-stats picks up replies.json every 2 hours and sends only to comments that
     are still unanswered.
6. Add a row to `factfrontier/LOG.md`: date, series, topic, file, "queued". Commit the project
   folder (not `renders/`, never `.env` or fonts) and the log to `claude/factfrontier`, and push.
7. End with a short report: what was posted where (ids), or what failed.

## Cloud setup (tested 2026-12-11: render of a 41 s short took 1.5 min)
```
python3 -m venv ~/.hfvenv && ~/.hfvenv/bin/pip install -q kokoro-onnx soundfile
export HYPERFRAMES_PYTHON=~/.hfvenv/bin/python
HF="npx -y hyperframes@latest"      # $HF tts --text-file …, $HF check, $HF snapshot --at …, $HF render --output …
git fetch origin claude/factfrontier && git checkout claude/factfrontier || git checkout -b claude/factfrontier
```
- Work on the branch `claude/factfrontier` (the log and all FactFrontier projects live there; cloud runs can't push to main).
- **No Parakeet in the cloud** (huggingface.co is blocked). Word timings: `python3 tools/align_si.py script.txt voice.wav`
  (no speech recognition; works for English, ~0.2 s off on average, sentence starts exact). Check the sentence starts it prints.
- No Nirmala font needed for English; never add one.

## Hosting
Commit the compressed MP4 (`git add -f ffNN-slug.mp4`) to `claude/factfrontier`, push, and use
`https://raw.githubusercontent.com/deepalweb/dr-tech-videos/claude/factfrontier/ffNN-slug.mp4`.
Check it with `curl -sIL <url>`: 200 and content-length = file size. If the push is refused, stop: post nothing and report it.
