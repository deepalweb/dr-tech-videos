"""Caption timings for a ready-made voice file (any language, no speech recognition):
the words of the known script are spread over the speech parts of the audio by letter count,
and every sentence start is snapped to the pause just before it.
Optionally maps an earlier cut's scene times onto this voice (shared words become anchors).

Usage: python align_si.py script.txt voice.wav [old_words.json]
Writes assets/words.js, and assets/timemap.js when old_words.json is given. Prints a pause report."""
import difflib, json, re, sys, unicodedata, wave, struct

args = sys.argv[1:]
starts_arg = None
if "--starts" in args:  # hand-checked start time of every text piece (split at . , ! ? —), "-" = let the tool decide
    k = args.index("--starts"); starts_arg = args[k + 1].split(","); del args[k:k + 2]
script, audio = args[0], args[1]
old = json.load(open(args[2], encoding="utf-8")) if len(args) > 2 else None

# ---- words, weights, sentence starts
text = open(script, encoding="utf-8").read().replace("—", "— ")
toks = text.split()
clean = lambda w: re.sub(r"[.,!?'\"‘’“”—:;]", "", w)
words, brk = [], []  # brk[i]: break strength before word i (2 = sentence end, 1 = comma, 0 = none)
for i, t in enumerate(toks):
    if not clean(t):
        continue
    prev = toks[i - 1] if words else ""
    brk.append(2 if re.search(r"[.!?—]['\"]?$", prev) else 1 if prev.endswith(",") else 0)
    words.append(clean(t))
def weight(w):
    if w.isdigit():
        return 3 * len(w)  # numbers are read out long (1854 -> four number words)
    return max(1, sum(1 for ch in w if unicodedata.category(ch) in ("Lo", "Ll", "Lu", "Nd")))
wts = [weight(w) for w in words]

# ---- speech / pause intervals from the audio (20 ms frames, -38 dBFS, pauses >= 0.18 s)
wv = wave.open(audio)
sr, n, ch, sw = wv.getframerate(), wv.getnframes(), wv.getnchannels(), wv.getsampwidth()
assert sw == 2, "16-bit wav expected"
raw = struct.unpack("<%dh" % (n * ch), wv.readframes(n))
step = int(0.02 * sr)
thr = 32768 * 10 ** (-38 / 20)
loud = []
for f in range(0, n, step):
    seg = raw[f * ch:(f + step) * ch:ch]
    loud.append((sum(x * x for x in seg) / max(1, len(seg))) ** 0.5 > thr)
dur = n / sr
speech, start = [], None
for k, l in enumerate(loud + [False]):
    t = k * 0.02
    if l and start is None:
        start = t
    if not l and start is not None:
        speech.append([start, t]); start = None
merged = []  # pauses shorter than 0.18 s are not pauses
for s in speech:
    if merged and s[0] - merged[-1][1] < 0.18:
        merged[-1][1] = s[1]
    else:
        merged.append(s)
speech = merged
pauses = [(a[1], b[0]) for a, b in zip(speech, speech[1:])]

# syllable clock: loudness peaks (10 ms envelope, smoothed); undercounts syllables by a steady ratio,
# which is fine because only positions relative to the total matter
import math
hop = int(0.01 * sr)
db = []
for f in range(0, n - hop, hop):
    seg = raw[f * ch:(f + hop) * ch:ch]
    db.append(20 * math.log10((sum(v * v for v in seg) / len(seg)) ** 0.5 + 1))
sm = [sum(db[max(0, i - 4):i + 5]) / len(db[max(0, i - 4):i + 5]) for i in range(len(db))]
floor = max(sm) - 30
peaks = []
for i in range(1, len(sm) - 1):
    if sm[i] >= sm[i - 1] and sm[i] > sm[i + 1] and sm[i] > floor:
        if sm[i] - max(min(sm[max(0, i - 12):i + 1]), min(sm[i:i + 13])) > 2.5 and (not peaks or i - peaks[-1] > 7):
            peaks.append(i / 100)
syl_before = lambda t: sum(1 for p in peaks if p < t)

def spread(i0, i1, t0, t1):
    """Place words i0..i1-1 over the speech inside [t0, t1] by weight."""
    parts = [(max(a, t0), min(b, t1)) for a, b in speech if b > t0 and a < t1]
    total = sum(b - a for a, b in parts) or (t1 - t0)
    def real(x):  # speech-seconds from t0 -> real time
        for a, b in parts:
            if x <= b - a:
                return a + x
            x -= b - a
        return t1
    W, acc, out = sum(wts[i0:i1]), 0, []
    for i in range(i0, i1):
        s = real(total * acc / W); acc += wts[i]; e = real(total * acc / W)
        out.append([words[i], round(s, 3), round(e, 3)])
    return out

# Match text breaks to audio pauses in order (like DTW): compare where each break "should" be in
# speech-time (by letter count) with where each pause really is. Sentence ends want a pause;
# long pauses want a break.
S_tot = sum(b - a for a, b in speech)
W = sum(wts)
cw = [0]
for x in wts:
    cw.append(cw[-1] + x)
B = [i for i in range(1, len(words)) if brk[i]]               # breaks (word index that follows)
NP = len(peaks)
E = [NP * cw[i] / W for i in B]                                # expected syllable-clock position of each break
P = [syl_before(c) for c, d in pauses]                         # syllable-clock position of each pause
plen = [d - c for c, d in pauses]
INF = float("inf")
tol = max(2.0, 0.025 * NP)                                     # allowed drift, in peaks
skip_b = lambda k: 2.5 if brk[B[k]] == 2 else 0.4
skip_p = lambda j: 6.0 * plen[j]
match = lambda k, j: ((E[k] - P[j]) / tol) ** 2 - (0.5 if brk[B[k]] == 2 else 0) * min(plen[j], 1.0)
nb, npz = len(B), len(P)
D = [[INF] * (npz + 1) for _ in range(nb + 1)]
how = [[None] * (npz + 1) for _ in range(nb + 1)]
D[0][0] = 0
for k in range(nb + 1):
    for j in range(npz + 1):
        if D[k][j] == INF:
            continue
        for nk, nj, c, h in ((k + 1, j + 1, match(k, j) if k < nb and j < npz else INF, "m"),
                             (k + 1, j, skip_b(k) if k < nb else INF, "b"),
                             (k, j + 1, skip_p(j) if j < npz else INF, "p")):
            if c < INF and D[k][j] + c < D[nk][nj]:
                D[nk][nj], how[nk][nj] = D[k][j] + c, h
k, j, pairs = nb, npz, []
while k or j:
    h = how[k][j]
    if h == "m":
        pairs.append((B[k - 1], pauses[j - 1][1])); k, j = k - 1, j - 1
    elif h == "b":
        k -= 1
    else:
        j -= 1
if starts_arg:
    piece_first = [0] + B
    assert len(starts_arg) == len(piece_first), f"--starts needs {len(piece_first)} values, got {len(starts_arg)}"
    pairs = [(i, float(t)) for i, t in zip(piece_first, starts_arg) if t.strip() not in ("-", "") and i > 0]
anchors = [(0, speech[0][0])] + sorted(pairs) + [(len(words), speech[-1][1])]
out = []
for (i0, t0), (i1, t1) in zip(anchors, anchors[1:]):
    out += spread(i0, i1, t0, t1)
open("assets/words.js", "w", encoding="utf-8").write("window.WORDS=" + json.dumps(out, ensure_ascii=False) + ";")
n_sent = sum(1 for x in brk if x == 2) + 1
print(f"{len(words)} words, {n_sent} sentences, {len(B)} breaks, {len(pauses)} pauses, {len(pairs)} breaks matched to a pause; speech ends {speech[-1][1]:.2f}s of {dur:.2f}s")
print("matched:", " ".join(f"{words[i]}@{t:.2f}" for i, t in sorted(pairs)))

if old:
    a = [clean(w["text"]) for w in old]
    sm = difflib.SequenceMatcher(a=a, b=words, autojunk=False)
    A = [[0, 0]]
    for blk in sm.get_matching_blocks():
        for k in range(blk.size):
            o, nw = old[blk.a + k]["start"], out[blk.b + k][1]
            if o > A[-1][0] and nw > A[-1][1]:
                A.append([o, nw])
    o_end = old[-1]["end"]
    A += [[o_end, speech[-1][1]], [o_end + 1.26, speech[-1][1] + 1.3]]
    open("assets/timemap.js", "w").write("window.TMAP=" + json.dumps([[round(x, 3), round(y, 3)] for x, y in A]) + ";")
    print(f"timemap: {len(A)} anchors from {sum(b.size for b in sm.get_matching_blocks())} shared words; new end {A[-1][1]:.2f}s")
