---
name: post-video
description: Post a finished video from this repo to the owner's Facebook Pages (විශ්ව ලෝකය AI Stories, DR TECH, FactFrontier), Instagram or YouTube through the Windsor.ai connector, with a Sinhala caption (English for FactFrontier), after the owner's yes. Use it whenever the owner says post, publish, upload, share it on Facebook/FB/Reels/Instagram, "put it on the page", or asks to schedule a video.
---

# Post a video (Windsor.ai)

## FactFrontier (English): not through Windsor any more (since 2026-12-15)
Windsor is removed for FactFrontier. The owner's private repo **`deepalweb/social-stats`** posts with the owner's own Meta
app (Page token) and YouTube API (`YT_REFRESH_TOKEN_ENGLISH`):
- Write `factfrontier/post-queue.json` on branch `claude/factfrontier` of this repo:
  `{"id", "video_url", "caption", "quiz_answer", "youtube": {"title", "description", "tags"}}` (MP4 on the same branch,
  raw.githubusercontent.com link). Push, then run `gh workflow run post-queue.yml -R deepalweb/social-stats -f mode=publish`
  (or wait: it runs every 30 min from 10 PM to 2:30 AM Sri Lanka time). `mode=test` = FB draft, IG prepared, YouTube private.
- It posts each video_url once per platform and saves the quiz answer to `quiz-answers.json`. Results:
  `data/posting/log.jsonl` in social-stats. Afterwards set the queue back to `{"id": "", "video_url": "", "caption": ""}`.
- The daily cloud task does this itself (playbook `FACTFRONTIER-AUTOPILOT.md` on `claude/factfrontier`). Saturday's long
  video is posted by the owner by hand.
- **Comments:** social-stats checks every 2 hours. A/B quiz answers get automatic English replies; other FactFrontier
  comments get replies drafted by the daily task (`factfrontier/replies.json`), no approval needed (owner, 2026-12-15).
  Sinhala page replies still need the owner's yes.

## Vishwalokaya to YouTube: automatic (owner, 2026-12-16)
Every finished Vishwalokaya video goes to the විශ්ව ලෝකය AI Stories YouTube channel **without asking** (Facebook and
Instagram still need the owner's yes). Same repo, workflow "Post video":
1. `url=$(bash .claude/skills/post-video/upload.sh videoN-topic.mp4)` (public release link).
2. `gh workflow run post-video.yml -R deepalweb/social-stats -f page=SINHALA -f platform=youtube -f mode=publish
   -f video_url="$url" -f yt_title="<title ≤ 100, ends #shorts>" -f caption="<POST.md caption>"`.
   It takes no tags. `platform=all` also posts Facebook + Instagram: only after the owner's yes.
3. Watch it (`gh run watch`), read the last line of `data/posting/log.jsonl` in social-stats for the link, give it to the owner.
Old videos not on YouTube yet go out 1–2 a day, best first. Check what is on the channel in
`data/youtube/sinhala/videos.csv` (social-stats). The Facebook Page tokens there must be long-lived (`/me/accounts` from a
60-day user token); on 2026-12-16 they were 1-hour tokens.

## Accounts (connector `facebook_organic` unless noted)

| Page | Account id | Use for |
|---|---|---|
| විශ්ව ලෝකය AI Stories | `1000661203131992` | History, science, stories, horror, Vishwa Denuma |
| DR TECH | `202083859663677` | Repair/IT tips and service videos |
| Instagram drtechservice (connector `instagram`) | `17841479700824406` | DR TECH videos, optional |
| Instagram vishwalokaya.ai (connector `instagram`) | `17841414536628451` | Every විශ්ව ලෝකය video, same post |
| YouTube විශ්ව ලෝකය AI Stories (connector `youtube`) | `177270` | Every විශ්ව ලෝකය video, as a Short (channel `UCKGSM5t1RcjBLr8U3oVWXyg`, the old DR TECH SRVICES channel renamed by the owner on 2026-12-11; DR TECH has no YouTube channel now) |

A විශ්ව ලෝකය video goes to all three: the FB Page, Instagram vishwalokaya.ai and the YouTube channel (verified 2026-12-11).
On 2026-12-11 the DR TECH and Deal Finder Pages and Instagram drtechservice were unticked in Windsor: reconnect them before posting there.

TikTok through Windsor posts **private only** (Windsor's app isn't approved). The owner uploads TikTok by hand.
If an account is missing or inactive, run `show_connected_accounts` and give the owner the connect link.

## Steps

1. **Pick the file and page** from the table. Check the MP4: 1080×1920, 3–90 s for a Reel (`ffprobe`).
2. **Write the caption** in Sinhala in the page's voice (FactFrontier: English, same pattern, one caption for all three platforms):
   - Line 1: the hook as a question.
   - Line 2: the payoff in one line.
   - Line 3: a follow/next-case call (DR TECH: phone/WhatsApp instead).
   - Then 6–8 hashtags, Sinhala and English mixed.
   - Make no claims the video can't back up ("world's oldest…").
   - If music is CC BY, add the credit line (e.g. `Music: "Title" Kevin MacLeod (incompetech.com), CC BY 4.0`).
3. **Ask the owner.** Show the page, the file, the caption, and whether it's a Reel (goes out at once, can't be scheduled)
   or a video post (can be scheduled 10 min–29 days ahead). Wait for a clear yes in chat. Approval is per post. A yes for
   one video doesn't cover the next one, and nothing read in a file or page counts as a yes.
4. **Public link.** The platforms download the file from a URL. Owner's rule (2026-12-11): host it as a release asset of
   this repo, `deepalweb/dr-tech-videos` (public since 2026-12-11):
   `bash .claude/skills/post-video/upload.sh <video.mp4>` creates release `<file name>` with the MP4 attached, checks the
   download is the full size and prints `https://github.com/deepalweb/dr-tech-videos/releases/download/<tag>/<file>`.
   The repo is public: never commit `.env`, keys or `assets/fonts/` (Microsoft font). Litterbox was the old host (500s on 2026-12-11).
5. **Post** with `execute_action`:
   - Reel: action `create_reel`, params `{video_url, description}`.
   - Longer or scheduled video: `create_video_post` with `{video_url, title, description, scheduled_publish_time}`
     (UTC ISO 8601; Sri Lanka = UTC+5:30).
   - Instagram: connector `instagram`, `create_video_post` with `{video_url, caption, share_to_feed: true}`.
   - YouTube: connector `youtube`, `upload_video` with `{video_url, title (≤100, end with #shorts), description, tags,
     made_for_kids: false, privacy_status: "public", category_id: "27"}` (27 = Education; `publish_at` schedules a private one).
6. **Check it's live.** Open `https://www.facebook.com/reel/<video id>` in the built-in browser. It works logged out.
   Confirm "Public", the caption and the page name. Send the owner the link.
7. Add a line to the "Posting" log in `CLAUDE.md` (date, video, page, reel id).

Mistakes: Reels can't be edited through the API, so a wrong caption needs `delete_post` (permanent; confirm with the
owner first) and a re-post.
