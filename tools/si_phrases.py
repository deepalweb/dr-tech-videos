"""Sinhala voice with exact caption timing: one Gemini clip per phrase, trimmed, joined, sped up.

Usage (inside the project folder): python -I -X utf8 ../tools/si_phrases.py script.txt [--tempo 1.15] [--voice Charon] [--reuse]
Splits script.txt into phrases at . , ! ? (the same pieces the captions break on), makes clips/pNN.wav per phrase
(--reuse keeps clips already made), trims their silences, joins them (0.25 s after a sentence, 0.12 s after a comma),
applies atempo and writes voice.wav + assets/words.js. Prints STARTS (phrase start times) for scenes.js.
Why: align_si.py guesses phrase starts from pauses and drifted on video 21; here every phrase start is known.
Words inside a phrase are still spread by length. The owner listens once (tone can vary a little between clips)."""
import argparse, json, os, re, subprocess, sys, wave

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gemini_tts import load_env, speak

a = argparse.ArgumentParser()
a.add_argument("script"); a.add_argument("--tempo", type=float, default=1.15); a.add_argument("--voice", default="Charon")
a.add_argument("--reuse", action="store_true")
a = a.parse_args()
text = " ".join(l.strip() for l in open(a.script, encoding="utf-8") if l.strip())
P = [p.strip() for p in re.findall(r"[^.,!?]+[.,!?]*", re.sub(r"(\d),(\d)", "\\1\u2063\\2", text)) if p.strip()]
P = [p.replace("\u2063", ",") for p in P]  # 1,897 stays one word
env = load_env(); key = env.get("GEMINI_API_KEY"); model = env.get("GEMINI_TTS_MODEL", "gemini-3.1-flash-tts-preview")
if not key: sys.exit("GEMINI_API_KEY missing in .env")
os.makedirs("clips", exist_ok=True)
trim = ("silenceremove=start_periods=1:start_threshold=-40dB:start_silence=0.03,areverse,"
        "silenceremove=start_periods=1:start_threshold=-40dB:start_silence=0.05,areverse,"
        "silenceremove=stop_periods=-1:stop_duration=0.25:stop_threshold=-35dB:stop_silence=0.18")
pcm, rate, spans = b"", 24000, []
for i, p in enumerate(P, 1):
    raw, cut = f"clips/p{i:02d}.wav", f"clips/p{i:02d}t.wav"
    if not (a.reuse and os.path.exists(raw)):
        data, rate = speak([p], model, key, a.voice)
        with wave.open(raw, "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(rate); w.writeframes(data)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", raw, "-af", trim, cut], check=True)
    w = wave.open(cut); rate = w.getframerate(); s = len(pcm) / 2 / rate
    pcm += w.readframes(w.getnframes()); spans.append((p, s, len(pcm) / 2 / rate))
    print(f"{i:02d} {spans[-1][2] - s:4.1f} s  {p}", flush=True)
    if i < len(P): pcm += b"\0\0" * int(rate * (0.12 if p.endswith(",") else 0.25))
with wave.open("voice-raw.wav", "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(rate); w.writeframes(pcm)
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", "voice-raw.wav", "-af", f"atempo={a.tempo}", "voice.wav"], check=True)
W = []
for p, s, e in spans:
    s, e = s / a.tempo, e / a.tempo
    ws = [x.strip('!?.,"') for x in p.split()]; wt = [max(2, len(re.sub(r"[\u0dca-\u0ddf\u200d]", "", x))) for x in ws]
    t, k = s, (e - s) / sum(wt)
    for x, n in zip(ws, wt): W.append([x, round(t, 3), round(t + n * k, 3)]); t += n * k
os.makedirs("assets", exist_ok=True)
open("assets/words.js", "w", encoding="utf-8").write("window.WORDS=" + json.dumps(W, ensure_ascii=False) + ";\n")
print("STARTS", ", ".join(f"{s / a.tempo:.2f}" for _, s, _ in spans[1:]))
print(f"voice.wav {len(pcm) / 2 / rate / a.tempo:.2f} s")
