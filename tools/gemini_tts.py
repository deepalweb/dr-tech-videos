"""Script -> Sinhala voice.wav with the Gemini API (key in ../.env, never printed).

Usage: python gemini_tts.py script.txt voice.wav [--voice Charon] [--part-lines 6] [--gap 0.35] [--model M] [--dry-run]
One script line = one spoken line. Lines are sent in parts of <= --part-lines (long audio gets cut off), every part with the
same voice + style prompt, then joined with a short gap. Prints each part's length so a cut-off part is obvious.
Reads GEMINI_API_KEY and GEMINI_TTS_MODEL from the repo's .env. Standard library only."""
import argparse, base64, json, os, re, sys, time, urllib.error, urllib.request, wave

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STYLE = "Read this in Sinhala as a calm, clear documentary narrator for a short video, at a brisk steady pace, with short pauses between sentences:\n\n"


def load_env():
    env = dict(os.environ)
    try:
        for ln in open(os.path.join(ROOT, ".env"), encoding="utf-8-sig"):
            ln = ln.strip()
            if ln and not ln.startswith("#") and "=" in ln:
                k, v = ln.split("=", 1)
                env.setdefault(k.strip(), v.strip().strip('"').strip("'"))
    except FileNotFoundError:
        pass
    return env


def split_parts(text, n):
    lines = [l.strip() for l in text.splitlines() if l.strip()]
    return [lines[i:i + n] for i in range(0, len(lines), n)]


def speak(part, model, key, voice):
    body = {"contents": [{"parts": [{"text": STYLE + "\n".join(part)}]}],
            "generationConfig": {"responseModalities": ["AUDIO"],
                                 "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": voice}}}}}
    req = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",
                                 json.dumps(body).encode(), {"Content-Type": "application/json", "x-goog-api-key": key})
    for attempt in range(4):
        try:
            with urllib.request.urlopen(req, timeout=180) as r:
                data = json.load(r)
            p = data["candidates"][0]["content"]["parts"][0]["inlineData"]
            m = re.search(r"rate=(\d+)", p["mimeType"]); rate = int(m.group(1)) if m else 24000
            return base64.b64decode(p["data"]), rate
        except urllib.error.HTTPError as e:
            msg = e.read().decode("utf-8", "replace")[:400]
            if e.code in (429, 500, 503) and attempt < 3:
                time.sleep(5 * (attempt + 1)); continue
            sys.exit(f"API error {e.code}: {msg}")
        except (KeyError, IndexError):
            if attempt < 3: time.sleep(3); continue  # sometimes returns text instead of audio; retry
            sys.exit("The model returned no audio: " + json.dumps(data)[:400])
    sys.exit("failed after retries")


def main():
    a = argparse.ArgumentParser()
    a.add_argument("script"); a.add_argument("out")
    a.add_argument("--voice", default="Charon"); a.add_argument("--part-lines", type=int, default=6)
    a.add_argument("--gap", type=float, default=0.35); a.add_argument("--model"); a.add_argument("--dry-run", action="store_true")
    a = a.parse_args()
    parts = split_parts(open(a.script, encoding="utf-8").read(), a.part_lines)
    if a.dry_run:
        for i, p in enumerate(parts, 1): print(f"part {i}: {len(p)} lines, {sum(len(x.split()) for x in p)} words")
        return
    env = load_env(); key = env.get("GEMINI_API_KEY")
    model = a.model or env.get("GEMINI_TTS_MODEL", "gemini-3.1-flash-tts-preview")
    if not key: sys.exit("GEMINI_API_KEY missing in .env")
    pcm, rate = b"", 24000
    for i, p in enumerate(parts, 1):
        raw, rate = speak(p, model, key, a.voice)
        words = sum(len(x.split()) for x in p); secs = len(raw) / 2 / rate
        print(f"part {i}: {len(p)} lines, {words} words -> {secs:.1f} s ({secs / words:.2f} s/word)", flush=True)
        pcm += raw + b"\0\0" * int(rate * a.gap) * (i < len(parts))
    with wave.open(a.out, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(rate); w.writeframes(pcm)
    print(f"saved {a.out}: {len(pcm) / 2 / rate:.1f} s with {model}, voice {a.voice}")


if __name__ == "__main__":
    main()
