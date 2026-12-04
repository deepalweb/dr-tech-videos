# One-time setup for a new Windows PC. Run in PowerShell from this folder:
#   powershell -ExecutionPolicy Bypass -File .\setup.ps1
# Installs: Git, Node.js LTS, Python 3.13, ffmpeg (winget); Kokoro voice venv; HyperFrames skills; Parakeet captions.
$ErrorActionPreference = "Stop"
$HF = "hyperframes@0.10.13"   # same version the projects pin

function Install-App($id) {
  winget list --id $id -e --accept-source-agreements *> $null
  if ($LASTEXITCODE -ne 0) { winget install --id $id -e --accept-source-agreements --accept-package-agreements --disable-interactivity }
  else { Write-Host "ok: $id already installed" }
}
Install-App Git.Git
Install-App OpenJS.NodeJS.LTS
Install-App Python.Python.3.13
Install-App Gyan.FFmpeg

# make freshly installed tools visible in this window
$env:PATH = [Environment]::GetEnvironmentVariable("PATH", "Machine") + ";" + [Environment]::GetEnvironmentVariable("PATH", "User") + ";$env:LOCALAPPDATA\Microsoft\WinGet\Links"

# Kokoro (free English voice) in a private Python env
$venv = "$env:USERPROFILE\.hfvenv"
if (-not (Test-Path "$venv\Scripts\python.exe")) { py -3.13 -m venv $venv }
& "$venv\Scripts\python.exe" -m pip install -q --upgrade pip
& "$venv\Scripts\python.exe" -m pip install -q kokoro-onnx soundfile
[Environment]::SetEnvironmentVariable("HYPERFRAMES_PYTHON", "$venv\Scripts\python.exe", "User")
$env:HYPERFRAMES_PYTHON = "$venv\Scripts\python.exe"

# HyperFrames skills for Claude Code + Parakeet caption model
npx --yes $HF skills update
npx --yes $HF models install parakeet

# warm-up: downloads the Kokoro model once
$tmp = Join-Path $env:TEMP "hf-voice-test.wav"
npx --yes $HF tts "Setup complete." --voice am_michael --output $tmp
Write-Host "`nAll set. Restart Claude Code so it loads the HyperFrames skills, then open this folder."
