# DR-Tech-Videos

Faceless vertical videos for DR TECH's channels, made with Claude Code + HyperFrames. Project notes for Claude: `CLAUDE.md`.

**Making a video? Read [HOW-TO-MAKE-VIDEOS.md](HOW-TO-MAKE-VIDEOS.md)**: the step-by-step owner's guide (idea → Sinhala voice → check → post).

## Use it on another PC
1. Install the Claude desktop app and sign in.
2. Clone this repo to a **short path** (long Windows paths break things):
   `git clone https://github.com/deepalweb/dr-tech-videos.git C:\dr-tech-videos`
   (or GitHub Desktop → File → Clone repository)
3. In that folder, run once: `powershell -ExecutionPolicy Bypass -File .\setup.ps1` (about 2 GB of downloads).
4. Restart Claude, open the folder in the Code tab, and ask for a video.

## Keep both PCs in step
- Before you start: `git pull`
- When you're done: `git add -A`, `git commit -m "what changed"`, `git push`
  (or just ask Claude to "pull" / "commit and push")
- Don't work on the same video on both PCs at once.

Rendered working files (`renders/`, `.hyperframes/`) are not synced; finished MP4s at the top level are.
