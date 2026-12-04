"""Sinhala (or any language) voice-over with Gemini TTS, one clip per script line.
Gemini gives no word timings, so each line is generated separately (exact line timings),
and the words inside a line share its speech span in proportion to their letter count.

Key: GEMINI_API_KEY in the repo's .env (git-ignored).
Free tier: only 10 requests a day (one per line). With --keep-lines, a rerun skips lines already in lines/,
so a script longer than 10 lines finishes on a second day (or enable billing: ~1 US cent per video).

Samples (first line in several voices):
  python gemini_tts.py sample script.txt samples/ --voices Charon,Sulafat,Achird,Gacrux
Full voice-over:
  python gemini_tts.py full script.txt voice.wav words.json --voice Charon
"""
import argparse, base64, io, json, os, struct, sys, time, unicodedata, urllib.request, urllib.error, wave

MODEL = "gemini-3.8-flash-lite-tts"
URL = "https://generativelanguage.googleapis.com/v1beta/interactions"
STYLE = "warm, curious storyteller explaining a surprising fact to a friend; natural, lively pace"
RATE = 24000
GAP = 0.30  # seconds of silence between lines


def api_key():
    env = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), ".env")
    for line in open(env, encoding="utf-8-sig"):
        k, _, v = line.strip().partition("=")
        if k == "GEMINI_API_KEY":
            return v.strip().strip('"')
    sys.exit("GEMINI_API_KEY not found in .env")


def tts(text, voice, style=STYLE, tries=4):
    body = {
        "model": MODEL,
        "input": [{"type": "user_input", "content": [{"type": "text", "text": text,
                   "annotations": [{"type": "speech_metadata", "style": style}]}]}],
        "response_format": {"type": "audio"},
        "generation_config": {"speech_config": [{"voice": voice}]},
    }
    req = urllib.request.Request(URL, json.dumps(body).encode(), {"x-goog-api-key": api_key(), "Content-Type": "application/json"})
    for i in range(tries):
        try:
            res = json.load(urllib.request.urlopen(req, timeout=180))
            audio = [c for s in res.get("steps", []) if s.get("type") == "model_output" for c in s.get("content", []) if c.get("type") == "audio"]
            if not audio:
                raise RuntimeError("no audio in response: " + json.dumps(res)[:300])
            return pcm_of(base64.b64decode(audio[-1]["data"]))
        except urllib.error.HTTPError as e:
            msg = e.read().decode(errors="replace")[:300]
            if e.code in (429, 500, 503) and i < tries - 1:
                time.sleep(15 * (i + 1)); continue
            sys.exit(f"HTTP {e.code}: {msg}")


def pcm_of(data):
    """WAV bytes (or raw 24 kHz mono 16-bit PCM) -> list of samples."""
    if data[:4] == b"RIFF":
        w = wave.open(io.BytesIO(data))
        assert w.getframerate() == RATE and w.getnchannels() == 1 and w.getsampwidth() == 2, "unexpected wav format"
        data = w.readframes(w.getnframes())
    return list(struct.unpack("<%dh" % (len(data) // 2), data))


def trim(s, thr=600, pad=0.04):
    """Cut leading/trailing silence, keep a short pad."""
    loud = [i for i, v in enumerate(s) if abs(v) > thr]
    if not loud:
        return s
    p = int(pad * RATE)
    return s[max(0, loud[0] - p): loud[-1] + p]


def save(path, s):
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(RATE)
        w.writeframes(struct.pack("<%dh" % len(s), *s))


def weight(word):
    # letters + digits, ignoring vowel signs/virama (combining marks), so roughly syllables
    return max(1, sum(1 for ch in word if unicodedata.category(ch) in ("Lo", "Ll", "Lu", "Nd")))


def main():
    p = argparse.ArgumentParser()
    sub = p.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("sample"); a.add_argument("script"); a.add_argument("outdir"); a.add_argument("--voices", default="Charon,Sulafat,Achird,Gacrux")
    b = sub.add_parser("full"); b.add_argument("script"); b.add_argument("audio"); b.add_argument("words"); b.add_argument("--voice", default="Charon")
    b.add_argument("--keep-lines", action="store_true", help="also save each line as lines/NN.wav")
    o = p.parse_args()
    lines = [l.strip() for l in open(o.script, encoding="utf-8") if l.strip()]

    if o.cmd == "sample":
        os.makedirs(o.outdir, exist_ok=True)
        for v in o.voices.split(","):
            s = trim(tts(lines[0], v.strip()))
            save(os.path.join(o.outdir, f"{v.strip()}.wav"), s)
            print(f"{v.strip()}: {len(s) / RATE:.2f}s")
        return

    out, words, t = [], [], 0.0
    if o.keep_lines:
        os.makedirs("lines", exist_ok=True)
    for n, line in enumerate(lines):
        done = f"lines/{n:02d}.wav"
        if o.keep_lines and os.path.exists(done):  # resume: the free tier allows only 10 requests a day
            s = pcm_of(open(done, "rb").read())
        else:
            s = trim(tts(line, o.voice))
            if o.keep_lines:
                save(done, s)
        dur = len(s) / RATE
        ws = [w.strip(".,!?;:") for w in line.split()]
        ws = [w for w in ws if w]
        total, acc, pad = sum(weight(w) for w in ws), 0, 0.04
        span = dur - 2 * pad
        for w in ws:
            st = t + pad + span * acc / total
            acc += weight(w)
            words.append({"text": w, "start": round(st, 3), "end": round(t + pad + span * acc / total, 3)})
        out += s + [0] * int(GAP * RATE)
        t += dur + GAP
        print(f"line {n + 1}/{len(lines)}: {dur:.2f}s")
    save(o.audio, out)
    json.dump(words, open(o.words, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"{len(words)} words, total {t:.2f}s")


if __name__ == "__main__":
    main()
