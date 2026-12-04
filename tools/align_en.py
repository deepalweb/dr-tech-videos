"""Line up a script's words with Parakeet word timings, and map an old video's timings onto the new voice.
Usage: python align_en.py script.txt transcript.json line_wavs_dir gap_seconds
Writes assets/words.js (captions: script spelling, Parakeet timing) and assets/timemap.js (old time -> new time)."""
import difflib, json, re, sys, wave

script, trans, ldir, gap = sys.argv[1], sys.argv[2], sys.argv[3], float(sys.argv[4])
lines = [l.split() for l in open(script, encoding="utf-8").read().splitlines() if l.strip()]
sw = [(w, n) for n, l in enumerate(lines) for w in l]
tw = json.load(open(trans, encoding="utf-8"))
norm = lambda s: re.sub(r"[^a-z0-9]", "", s.lower())
times = [None] * len(sw)
sm = difflib.SequenceMatcher(a=[norm(w) for w, _ in sw], b=[norm(t["text"]) for t in tw], autojunk=False)
for blk in sm.get_matching_blocks():
    for k in range(blk.size):
        t = tw[blk.b + k]; times[blk.a + k] = [t["start"], t["end"]]
# exact line starts from the clip lengths
starts, t = [], 0.0
for n in range(len(lines)):
    w = wave.open(f"{ldir}/l{n}.wav"); d = w.getnframes() / w.getframerate()
    starts.append(t); t += d + gap
end_voice = t - gap
# fill words Parakeet missed by interpolating between neighbours
for i in range(len(sw)):
    if times[i] is None:
        p = next((times[j][1] for j in range(i - 1, -1, -1) if times[j]), 0)
        q = next((times[j][0] for j in range(i + 1, len(sw)) if times[j]), end_voice)
        times[i] = [p, max(p + 0.05, (p + q) / 2)]
words = [[w, round(a, 3), round(b, 3)] for (w, _), (a, b) in zip(sw, times)]
open("assets/words.js", "w", encoding="utf-8").write("window.WORDS=" + json.dumps(words, ensure_ascii=False) + ";")

def at(line, word, nth=0):
    hits = [i for i, (w, n) in enumerate(sw) if n == line and norm(w) == norm(word)]
    return times[hits[nth]][0]

# anchors: [time in the Sinhala cut, the same moment in this voice]
old_starts = [0.198, 6.151, 12.693, 16.273, 22.898, 28.466, 34.023, 40.5, 49.091, 53.114, 58.557, 63.761]
A = [[0, 0]] + [[o, times[[i for i, (_, n) in enumerate(sw) if n == k][0]][0]] for k, o in enumerate(old_starts)]
A += [[4.148, at(0, "Mud")], [9.047, at(1, "Nope.")], [19.761, at(3, "Metal")], [23.557, at(4, "alum")], [25.239, at(4, "Tiny")],
      [29.659, at(5, "hours.")], [31.659, at(5, "heavy")], [35.0, at(6, "sand")], [37.33, at(6, "Even")],
      [42.33, at(7, "germs.")], [44.125, at(7, "1854,")], [47.068, at(7, "cholera")], [49.784, at(8, "chlorine")],
      [51.136, at(8, "germs")], [53.977, at(9, "towers,")], [54.898, at(9, "kilometres")], [55.818, at(9, "under")],
      [57.08, at(9, "home.")], [61.068, at(10, "drop")], [66.74, end_voice], [68.0, end_voice + 1.3]]
A.sort()
open("assets/timemap.js", "w").write("window.TMAP=" + json.dumps([[round(a, 3), round(b, 3)] for a, b in A]) + ";")
print(f"{len(words)} words, {sum(1 for x in times if x)} timed, voice {end_voice:.2f}s, end {end_voice + 1.3:.2f}s")
print("anchors:", [[round(a, 2), round(b, 2)] for a, b in A])
