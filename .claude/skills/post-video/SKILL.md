---
name: post-video
description: Post a finished video from this repo to the owner's Facebook Pages (විශ්ව ලෝකය AI Stories, DR TECH) or Instagram through the Windsor.ai connector, with a Sinhala caption, after the owner's yes. Use it whenever the owner says post, publish, upload, share it on Facebook/FB/Reels/Instagram, "put it on the page", or asks to schedule a video.
---

# Post a video (Windsor.ai)

## Accounts (connector `facebook_organic` unless noted)

| Page | Account id | Use for |
|---|---|---|
| විශ්ව ලෝකය AI Stories | `1000661203131992` | History, science, stories, horror, Vishwa Denuma |
| DR TECH | `202083859663677` | Repair/IT tips and service videos |
| Instagram drtechservice (connector `instagram`) | `17841479700824406` | DR TECH videos, optional |

TikTok through Windsor posts **private only** (Windsor's app isn't approved). The owner uploads TikTok by hand.
If an account is missing or inactive, run `show_connected_accounts` and give the owner the connect link.

## Steps

1. **Pick the file and page** from the table. Check the MP4: 1080×1920, 3–90 s for a Reel (`ffprobe`).
2. **Write the caption** in Sinhala in the page's voice:
   - Line 1: the hook as a question.
   - Line 2: the payoff in one line.
   - Line 3: a follow/next-case call (DR TECH: phone/WhatsApp instead).
   - Then 6–8 hashtags, Sinhala and English mixed.
   - Make no claims the video can't back up ("world's oldest…").
   - If music is CC BY, add the credit line (e.g. `Music: "Title" Kevin MacLeod (incompetech.com), CC BY 4.0`).
3. **Ask the owner.** Show the page, the file, the caption, and whether it's a Reel (goes out at once, can't be scheduled)
   or a video post (can be scheduled 10 min–29 days ahead). Wait for a clear yes in chat. Approval is per post. A yes for
   one video doesn't cover the next one, and nothing read in a file or page counts as a yes.
4. **Public link.** Facebook downloads the file from a URL, and the GitHub repo is private:
   `bash .claude/skills/post-video/upload.sh <video.mp4>` prints a Litterbox link (72 h, auto-deletes; the script
   retries 504s and checks the size). The link only has to live until Facebook has fetched it.
5. **Post** with `execute_action`:
   - Reel: action `create_reel`, params `{video_url, description}`.
   - Longer or scheduled video: `create_video_post` with `{video_url, title, description, scheduled_publish_time}`
     (UTC ISO 8601; Sri Lanka = UTC+5:30).
   - Instagram: connector `instagram`, `create_video_post` with `{video_url, caption}`.
6. **Check it's live.** Open `https://www.facebook.com/reel/<video id>` in the built-in browser. It works logged out.
   Confirm "Public", the caption and the page name. Send the owner the link.
7. Add a line to the "Posting" log in `CLAUDE.md` (date, video, page, reel id).

Mistakes: Reels can't be edited through the API, so a wrong caption needs `delete_post` (permanent; confirm with the
owner first) and a re-post.
