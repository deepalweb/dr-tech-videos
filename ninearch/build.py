# rail01's head CSS + this video's scenes -> index.html (run: python -X utf8 build.py)
import math, re
src = open('../rail01/index.html', encoding='utf-8').read()
END, VO = '37.4', '37.35'
head = re.sub(r'<!-- Vishwalokaya.*?-->', '<!-- Vishwalokaya · video 18: Nine Arch Bridge, Ella (why arches hold). Style: Vishwa Denuma cartoon. Built by build.py -->', src[:src.index('    <div id="root"')])
T = lambda id, x, y, w, txt, bg='#FFC93C', fg='#22252C', fs=46, h=84: f'<g transform="translate({x} {y})"><g id="{id}" class="ph"><rect width="{w}" height="{h}" rx="20" fill="{bg}" class="k"/><text x="{w/2}" y="{h*.69}" text-anchor="middle" font-size="{fs}" fill="{fg}">{txt}</text></g></g>'
X = lambda id, x, y, s=1: f'<g transform="translate({x} {y}) scale({s})"><g id="{id}" class="ph"><path d="M-70 -70 L70 70 M70 -70 L-70 70" stroke="#22252C" stroke-width="38" stroke-linecap="round"/><path d="M-70 -70 L70 70 M70 -70 L-70 70" stroke="#E8453C" stroke-width="24" stroke-linecap="round"/></g></g>'
STONE, DARK, RING = '#C9A27A', '#8C6A4E', '#E6C79C'
RED = '#E8453C'


def arr(id, x1, y1, x2, y2, col=RED, w=16, cls='ph'):  # straight arrow with a head at (x2, y2)
    a = math.atan2(y2 - y1, x2 - x1); L = 34
    p = lambda d: (x2 - L * math.cos(a + d), y2 - L * math.sin(a + d))
    (ax, ay), (bx, by) = p(.5), p(-.5)
    return f'<g id="{id}" class="{cls}"><path d="M{x1} {y1} L{x2} {y2}" stroke="#22252C" stroke-width="{w + 10}" stroke-linecap="round"/><path d="M{x1} {y1} L{x2} {y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/><path d="M{x2 + 8 * math.cos(a)} {y2 + 8 * math.sin(a)} L{ax} {ay} L{bx} {by}Z" fill="{col}" class="k"/></g>'


def bridge(p, x0, deck, n, a, pc, spring, gy=1090, col=STONE):  # side view: piers + n round arches + parapet
    x1 = x0 + n * (a + pc) + pc
    d = f'M{x0} {deck} H{x1} V{gy} H{x0}Z'
    rings, tex = '', ''
    for i in range(n):
        ox = x0 + pc + i * (a + pc)
        d += f' M{ox} {gy} V{spring} A{a / 2} {a / 2} 0 0 1 {ox + a} {spring} V{gy}Z'
        rings += f'<path id="{p}ring{i}" d="M{ox} {spring} A{a / 2} {a / 2} 0 0 1 {ox + a} {spring}" fill="none" stroke="{RING}" stroke-width="{max(8, a // 9)}" stroke-dasharray="{max(10, a // 7)} 5"/>'
    for i in range(n + 1):
        cx = x0 + i * (a + pc) + pc / 2
        tex += ''.join(f'<path d="M{cx - pc * .3} {y} h{pc * .6}" stroke="{DARK}" stroke-width="5" stroke-linecap="round"/>' for y in range(int(spring) + 40, gy - 20, 70))
    return f'<path class="k" fill="{col}" fill-rule="evenodd" d="{d}"/>{rings}{tex}<rect class="k" x="{x0}" y="{deck - 26}" width="{x1 - x0}" height="30" fill="{DARK}"/>'


def wedges(cx, cy, r0, r1, n=11):  # the stones of one big arch
    s = ''
    for i in range(n):
        t0, t1 = math.pi + i * math.pi / n + .012, math.pi + (i + 1) * math.pi / n - .012
        pt = lambda r, t: f'{cx + r * math.cos(t):.1f} {cy + r * math.sin(t):.1f}'
        s += f'<path id="wg{i}" class="k" fill="{STONE}" d="M{pt(r0, t0)} L{pt(r1, t0)} A{r1} {r1} 0 0 1 {pt(r1, t1)} L{pt(r0, t1)} A{r0} {r0} 0 0 0 {pt(r0, t0)}Z"/>'
    return s


TREES = lambda id: f'<g id="{id}"></g>'
SHIP = (f'<path class="k" fill="{RED}" d="M-190 0 H190 L150 70 H-160Z"/><rect class="k" x="-150" y="-30" width="300" height="34" fill="#FFFDF7"/>'
        + ''.join(f'<rect class="k" x="{x}" y="{y}" width="120" height="26" fill="#9AA7B5"/>' for x, y in ((-140, -60), (-10, -60), (-80, -90)))
        + '<rect class="k" x="70" y="-150" width="90" height="120" rx="8" fill="#FFFDF7"/><rect x="86" y="-130" width="24" height="24" fill="#BFE3F5" class="ks"/><rect class="k" x="120" y="-210" width="34" height="64" fill="#22252C"/>')
WAVES = ''.join(f'<path d="M{x} {y} q30 -18 60 0 t60 0" fill="none" stroke="#FFFDF7" stroke-width="7" stroke-linecap="round" opacity=".7"/>' for x, y in ((420, 900), (700, 960), (520, 1030), (860, 870), (300, 1010)))
AX, AY, R0, R1 = 540, 900, 210, 290  # the close-up arch

sc = f'''
<g id="s1"><path class="k" fill="#7CC36B" d="M-20 1090 V1040 Q540 1010 1100 1040 V1090Z"/>{TREES("tr1b")}
  {bridge("a", -60, 820, 5, 170, 50, 960)}
  <g id="cr1"><path d="M295 842 l-12 12 l16 9 l-12 15" fill="none" stroke="#22252C" stroke-width="7" stroke-linejoin="round"/><path d="M515 842 l-12 12 l16 9 l-12 15" fill="none" stroke="#22252C" stroke-width="7" stroke-linejoin="round"/><path d="M735 842 l-12 12 l16 9 l-12 15" fill="none" stroke="#22252C" stroke-width="7" stroke-linejoin="round"/></g><g id="sn1"><path d="M237 846 q-16 22 0 44 M353 846 q16 22 0 44" fill="none" stroke="#E8453C" stroke-width="9" stroke-linecap="round"/><path d="M457 846 q-16 22 0 44 M573 846 q16 22 0 44" fill="none" stroke="#E8453C" stroke-width="9" stroke-linecap="round"/><path d="M677 846 q-16 22 0 44 M793 846 q16 22 0 44" fill="none" stroke="#E8453C" stroke-width="9" stroke-linecap="round"/></g><g transform="translate(500 794) scale(.8)"><g id="trA"><g id="trAin"></g><g id="wt1"><rect x="-270" y="-330" width="560" height="128" rx="26" fill="{RED}" class="k"/><text x="10" y="-244" text-anchor="middle" font-size="76" fill="#FFFDF7">ටොන් 100+ ↓</text></g></g></g>{TREES("tr1")}
  {T("m1", 110, 975, 200, "ගල්", "#9AA0A8", "#FFFDF7", 52, 92)}{T("m2", 340, 975, 240, "ගඩොල්", "#B5532E", "#FFFDF7", 52, 92)}{T("m3", 610, 975, 270, "සිමෙන්ති", "#FFFDF7", fs=52, h=92)}</g>
<g id="s2" class="ph"><path class="k" fill="#7CC36B" d="M-20 1090 V1040 Q540 1010 1100 1040 V1090Z"/>
  <rect class="k" x="150" y="770" width="100" height="320" fill="{STONE}"/><rect class="k" x="830" y="770" width="100" height="320" fill="{STONE}"/>
  <g id="bL"><rect class="k" x="120" y="690" width="420" height="80" fill="#B9BEC6"/><path d="M220 690 V770 M330 690 V770 M440 690 V770" stroke="#8A9099" stroke-width="6"/></g>
  <g id="bR"><rect class="k" x="540" y="690" width="420" height="80" fill="#B9BEC6"/><path d="M640 690 V770 M750 690 V770 M860 690 V770" stroke="#8A9099" stroke-width="6"/></g>
  <g id="ck2" class="ph"><path d="M560 660 L520 700 L566 730 L524 790" fill="none" stroke="#22252C" stroke-width="16" stroke-linejoin="round"/><path d="M560 660 L520 700 L566 730 L524 790" fill="none" stroke="#FFC93C" stroke-width="7" stroke-linejoin="round"/></g>
  <g id="wt2" class="ph"><rect x="360" y="560" width="360" height="130" rx="20" fill="{RED}" class="k"/><text x="540" y="645" text-anchor="middle" font-size="58" fill="#FFFDF7">ටොන් 100+</text></g>
  {X("x2", 540, 500, 1.1)}{T("no2", 600, 420, 290, "කැඩෙනවා!", RED, "#FFFDF7", 54, 96)}</g>
<g id="s3" class="ph"><g id="zoom3"><path class="k" fill="#7CC36B" d="M-20 1090 V1040 Q540 1010 1100 1040 V1090Z"/>{TREES("tr3b")}
  {bridge("c", 42, 640, 9, 84, 24, 724)}
  <g transform="translate(0 614) scale(.4)"><g id="trC"><g id="trCin"></g></g></g>{TREES("tr3")}
  {"".join(f'<g transform="translate({42 + 24 + i * 108 + 42} 960)"><g id="n{i}" class="ph"><circle r="30" fill="#FFC93C" class="k"/><text y="16" text-anchor="middle" class="num" font-size="44">{i + 1}</text></g></g>' for i in range(9))}</g>
  {T("tg3", 120, 430, 220, "ඇල්ල", fs=58, h=100)}{T("yr3", 470, 430, 400, "අවුරුදු 100+", "#2E8B4E", "#FFFDF7", 54, 100)}{T("sh3", 560, 430, 300, "හැඩය!", fs=60, h=100)}</g>
<g id="s4" class="ph"><path class="k" fill="#7CC36B" d="M-20 1090 V1040 Q540 1010 1100 1040 V1090Z"/>
  <g id="pL"><rect class="k" x="200" y="{AY}" width="130" height="190" fill="{STONE}"/></g><g id="pR"><rect class="k" x="750" y="{AY}" width="130" height="190" fill="{STONE}"/></g>
  <g id="arc4"><path class="k" fill="#D8B58C" d="M200 {AY - R1 - 50} H880 V{AY} H{AX + R1} A{R1} {R1} 0 0 0 {AX - R1} {AY} H200Z"/><rect class="k" x="170" y="{AY - R1 - 76}" width="740" height="30" fill="{DARK}"/>{wedges(AX, AY, R0, R1)}</g>
  <g id="wt4" class="ph"><rect x="400" y="440" width="280" height="110" rx="20" fill="{RED}" class="k"/><text x="540" y="514" text-anchor="middle" font-size="54" fill="#FFFDF7">ටොන් ↓</text></g>
  <g id="cv4" class="ph"><path id="cvL" d="M{AX} {AY - 250} A250 250 0 0 0 {AX - 250} {AY}" fill="none" stroke="{RED}" stroke-width="18" stroke-linecap="round"/><path id="cvR" d="M{AX} {AY - 250} A250 250 0 0 1 {AX + 250} {AY}" fill="none" stroke="{RED}" stroke-width="18" stroke-linecap="round"/></g>
  {arr("hL", AX - 250, AY - 60, AX - 250, AY + 4)}{arr("hR", AX + 250, AY - 60, AX + 250, AY + 4)}
  {arr("dL", 265, 930, 265, 1070)}{arr("dR", 815, 930, 815, 1070)}
  {arr("oL", 190, 990, 80, 990)}{arr("oR", 890, 990, 1000, 990)}
  {T("tq4", 700, 440, 180, "තද!", fs=58, h=100)}{T("md4", 690, 440, 200, "මදි!", RED, "#FFFDF7", 58, 100)}</g>
<g id="s6" class="ph"><path class="k" fill="#7CC36B" d="M-20 1090 V1040 Q540 1010 1100 1040 V1090Z"/>
  {bridge("f", -15, 700, 4, 190, 70, 900)}<g transform="translate(0 674) scale(.55)"><g id="trF"><g id="trFin"></g></g></g>
  {"".join(arr(f"pp{i}a", cx - 100, 880, cx - 14, 880) + arr(f"pp{i}b", cx + 100, 880, cx + 14, 880) for i, cx in enumerate((280, 540, 800)))}
  {T("ok6", 200, 430, 560, "ඇලවෙන්නේ නෑ ✓", "#2E8B4E", "#FFFDF7", 56, 100)}</g>
<g id="s7" class="ph"><rect class="k" x="130" y="430" width="820" height="620" rx="30" fill="#9BD18E"/>
  {"".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#4E9A48" class="ks"/>' for x, y, r in ((220, 520, 34), (860, 540, 40), (300, 980, 30), (800, 990, 36), (540, 960, 28), (190, 760, 26), (900, 760, 30)))}
  <path d="M{540 - 450 * math.cos(math.radians(50)):.0f} {1150 - 450 * math.sin(math.radians(50)):.0f} A450 450 0 0 1 {540 + 450 * math.cos(math.radians(50)):.0f} {1150 - 450 * math.sin(math.radians(50)):.0f}" fill="none" stroke="#22252C" stroke-width="84"/>
  <path d="M{540 - 450 * math.cos(math.radians(50)):.0f} {1150 - 450 * math.sin(math.radians(50)):.0f} A450 450 0 0 1 {540 + 450 * math.cos(math.radians(50)):.0f} {1150 - 450 * math.sin(math.radians(50)):.0f}" fill="none" stroke="{STONE}" stroke-width="72"/>
  <path d="M{540 - 450 * math.cos(math.radians(50)):.0f} {1150 - 450 * math.sin(math.radians(50)):.0f} A450 450 0 0 1 {540 + 450 * math.cos(math.radians(50)):.0f} {1150 - 450 * math.sin(math.radians(50)):.0f}" fill="none" stroke="{DARK}" stroke-width="36" stroke-dasharray="8 18"/>
  <g id="t7">{"".join(f'<g transform="rotate({-k * 9} 540 1150)"><rect x="512" y="666" width="56" height="64" rx="10" fill="{"#2E7D5B" if k == 0 else "#F2C98A"}" class="k"/></g>' for k in range(3))}</g>
  {T("tg7", 390, 470, 300, "වංගුව", fs=60, h=100)}</g>
<g id="s8" class="ph"><rect class="k" x="-20" y="800" width="1120" height="500" fill="#4FA3D9"/>{WAVES}
  <path class="k" fill="#7CC36B" d="M-20 1090 V700 Q120 600 340 720 Q380 760 400 1090Z"/>
  <g id="bk8">{"".join(f'<g id="bk{i}" class="ph"><rect class="k" x="{x}" y="{y}" width="90" height="56" fill="#B9BEC6"/></g>' for i, (x, y) in enumerate(((90, 630), (190, 640), (140, 576))))}</g>
  <g transform="translate(-10 0)"><g id="mb8" class="ph">{bridge("m", 40, 600, 3, 64, 24, 650, 720)}</g></g>
  <g transform="translate(800 820)"><g id="ship8">{SHIP}</g></g>
  {T("lk8", 60, 800, 230, "ලංකාව", fs=50, h=88)}{T("fk8", 120, 420, 400, "ජනප්‍රවාදය", "#22252C", "#FFC93C", 58, 100)}{T("wr8", 580, 560, 260, "යුද්ධය!", RED, "#FFFDF7", 56, 100)}{T("ir8", 560, 560, 300, "යකඩ ✗", RED, "#FFFDF7", 56, 100)}</g>
<g id="s9" class="ph"><path class="k" fill="#7CC36B" d="M-20 1090 V1040 Q540 1010 1100 1040 V1090Z"/>{bridge("k", 40, 820, 5, 84, 24, 900)}<g id="dn"></g></g>
'''
sc = sc.replace('V1090Z', 'V1300Z')  # ground reaches below the caption band when the camera zooms
TEA = ''.join(f'<ellipse cx="{x + (30 if r % 2 else 0)}" cy="{1340 + r * 100}" rx="62" ry="34" fill="#4E9A48" stroke="#22252C" stroke-width="5"/>' for r in range(6) for x in range(-20, 1140, 120))
root = f'''    <div id="root" data-composition-id="main" data-start="0" data-duration="{END}" data-width="1080" data-height="1920">
      <div id="world" class="layer clip" data-start="0" data-duration="{END}" data-track-index="0" data-track-kind="graphics"><svg width="1080" height="1920" style="position:absolute;inset:0" data-layout-allow-overlap data-layout-allow-overflow>
        <defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#BFE3F5"/><stop offset="1" stop-color="#EAF6FC"/></linearGradient></defs>
        <rect width="1080" height="1920" fill="url(#sky)"/><g id="clouds"></g><path d="M0 860 Q180 760 360 840 T720 820 T1080 800 V1100 H0Z" fill="#A9D9A0" stroke="#22252C" stroke-width="5" opacity=".7"/>
        <g id="cam">{sc}</g>
        <rect x="-5" y="1086" width="1090" height="214" fill="#6BB35C" class="k"/><rect x="-5" y="1290" width="1090" height="640" fill="#7CC36B" class="k"/>{TEA}
      </svg></div>
      <div id="over" class="layer clip" data-start="0" data-duration="{END}" data-track-index="1" data-track-kind="graphics" style="z-index:2">
        <div id="p1" class="pill" style="font-size:88px">ගල් <b>විතරයි?</b></div><div id="p11" class="pill ph" style="font-size:58px">ඔයා මෙතන <b>ගිහින්ද?</b></div>
        <div id="abA" class="ab ph" style="left:120px;background:#2E8B4E"><b>A</b>ඔව්</div><div id="abB" class="ab ph" style="left:450px;background:#E8453C"><b>B</b>නෑ</div>
        <div id="prog"><i><b></b></i><i><b></b></i><i><b></b></i><i><b></b></i></div><div id="caps"></div></div>
      <audio id="vo" src="voice.wav" data-start="0" data-duration="{VO}" data-track-index="9" data-volume="1"></audio>
      <audio id="music" src="assets/music.mp3" data-start="0" data-duration="{END}" data-track-index="8" data-volume="1"></audio>
'''
D = {'pop': (.5, .3), 'whoosh-short': (.57, .22), 'error': (.4, .2), 'impact-bass-1': (1.2, .3), 'impact-bass-2': (1.0, .25), 'chime': (1.2, .22), 'sparkle': (1.2, .22), 'ping': (.8, .25), 'click-soft': (.37, .4)}
fx = [(.2, 'whoosh-short'), (.95, 'pop'), (2.71, 'pop'), (2.96, 'pop'), (3.33, 'pop'), (3.85, 'impact-bass-2'), (4.7, 'whoosh-short'), (5.25, 'whoosh-short'), (5.55, 'impact-bass-1'), (6.09, 'error'),
      (6.25, 'impact-bass-2'), (6.75, 'pop'), (7.5, 'whoosh-short'), (7.8, 'pop'), (8.2, 'pop'), (8.5, 'pop'), (8.8, 'pop'), (10.02, 'pop'), (11.7, 'whoosh-short'), (12.56, 'sparkle'),
      (13.25, 'whoosh-short'), (13.4, 'pop'), (14.69, 'pop'), (15.63, 'whoosh-short'), (17.02, 'whoosh-short'), (17.6, 'impact-bass-2'), (18.85, 'error'), (19.49, 'pop'), (20.0, 'whoosh-short'),
      (21.16, 'pop'), (21.4, 'pop'), (21.65, 'pop'), (21.85, 'impact-bass-2'), (23.68, 'chime'), (24.78, 'whoosh-short'), (25.15, 'pop'), (27.0, 'whoosh-short'), (27.15, 'impact-bass-2'),
      (28.43, 'impact-bass-1'), (28.9, 'whoosh-short'), (29.2, 'error'), (30.02, 'pop'), (30.15, 'pop'), (30.3, 'pop'), (30.45, 'chime'), (31.5, 'whoosh-short'), (33.45, 'click-soft'),
      (34.38, 'click-soft'), (35.2, 'whoosh-short')]
for i, (t, n) in enumerate(fx):
    d, v = D[n]
    ms = ' data-media-start="0.58"' if n == 'error' else ''
    root += f'      <audio id="fx{i}" src="assets/sfx/{n}.mp3" data-start="{t}"{ms} data-duration="{d}" data-track-index="{10 + i % 4}" data-volume="{v}"></audio>\n'
root += '    </div>\n'
cap = src[src.index('      const cues = []; let g = [];'):src.index('      tl.set({}, {}, END);')].replace('46.3', '37.1')
cap = cap.replace('      const box = $("#caps");', '''      // a lone last word takes the word before it along, so no one-word caption flashes by
      for (let i = 1; i < cues.length; i++) if (cues[i].length === 1 && !opens(cues[i][0]) && cues[i - 1].length > 2) cues[i].unshift(cues[i - 1].pop());
      const box = $("#caps");''')
assert 'unshift' in cap
js = open('scenes.js', encoding='utf-8').read().replace('/*CAPTIONS*/', cap)
open('index.html', 'w', encoding='utf-8').write(head + root + '    <script>\n' + js + '\n    </script>\n  </body>\n</html>\n')
