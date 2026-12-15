# rail01's head CSS + this video's scenes -> index.html (run: python -X utf8 build.py)
import math, re
src = open('../rail01/index.html', encoding='utf-8').read()
END, VO = '31.3', '31.23'
head = re.sub(r'<!-- Vishwalokaya.*?-->', '<!-- Vishwalokaya · video 20: Galle Fort and the 2004 tsunami. Style: Vishwa Denuma cartoon. Built by build.py -->', src[:src.index('    <div id="root"')])
T = lambda id, x, y, w, txt, bg='#FFC93C', fg='#22252C', fs=46, h=84: f'<g transform="translate({x} {y})"><g id="{id}" class="ph"><rect width="{w}" height="{h}" rx="20" fill="{bg}" class="k"/><text x="{w/2}" y="{h*.69}" text-anchor="middle" font-size="{fs}" fill="{fg}">{txt}</text></g></g>'
X = lambda id, x, y, s=1: f'<g transform="translate({x} {y}) scale({s})"><g id="{id}" class="ph"><path d="M-70 -70 L70 70 M70 -70 L-70 70" stroke="#22252C" stroke-width="38" stroke-linecap="round"/><path d="M-70 -70 L70 70 M70 -70 L-70 70" stroke="#E8453C" stroke-width="24" stroke-linecap="round"/></g></g>'
Q = lambda id, x, y, r=90, bg='#E8453C', fg='#FFFDF7': f'<g transform="translate({x} {y})"><g id="{id}" class="ph"><circle r="{r}" fill="{bg}" class="k"/><text y="{r * .48}" text-anchor="middle" class="num" font-size="{r * 1.4}" fill="{fg}">?</text></g></g>'
STONE, DARK, RED, SEA, SAND, GRASS = '#C9B48A', '#8C7A56', '#E8453C', '#4FA3D9', '#E9D7A8', '#7CC36B'
WL = ''.join(f'<path d="M{x} {y} q26 -14 52 0 t52 0" fill="none" stroke="#FFFDF7" stroke-width="6" stroke-linecap="round" opacity=".65"/>' for x, y in ((40, 1040), (180, 1100), (60, 1180), (260, 1220)))


def wall(x, base, w, h, id=''):  # side view: a thick sloping rampart with a bastion point and a lighthouse
    top = base - h
    s = f'<path class="k" fill="{STONE}" d="M{x} {base} L{x + 30} {top} H{x + w} V{base}Z"/>'
    s += ''.join(f'<path d="M{x + 40} {y} H{x + w - 10}" stroke="{DARK}" stroke-width="5" stroke-dasharray="46 22"/>' for y in range(int(top) + 34, base - 10, 40))
    s += f'<rect class="k" x="{x + 26}" y="{top - 16}" width="{w - 26}" height="18" fill="{DARK}"/>'
    return s


LIGHT = lambda x, base: f'<rect class="k" x="{x}" y="{base - 230}" width="56" height="230" fill="#FFFDF7"/><rect class="k" x="{x - 8}" y="{base - 262}" width="72" height="34" fill="#FFC93C"/><path class="k" fill="{RED}" d="M{x - 12} {base - 262} L{x + 28} {base - 300} L{x + 68} {base - 262}Z"/>'
HOUSE = lambda id, x, base, col: f'<g id="{id}"><rect class="k" x="{x}" y="{base - 90}" width="110" height="90" fill="{col}"/><path class="k" fill="#B5532E" d="M{x - 12} {base - 90} L{x + 55} {base - 140} L{x + 122} {base - 90}Z"/><rect class="k" x="{x + 40}" y="{base - 52}" width="30" height="52" fill="#6B4A2E"/></g>'
WAVE = (f'<path class="k" fill="#2E86C1" d="M-300 1000 V700 Q-160 420 120 400 Q340 390 420 520 Q330 470 250 520 Q330 560 360 640 Q380 820 520 1000Z"/>'
        f'<path d="M-200 900 Q-100 600 120 480" fill="none" stroke="#BFE3F5" stroke-width="16" stroke-linecap="round" opacity=".7"/>'
        + ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#FFFDF7" class="ks"/>' for x, y, r in ((420, 515, 22), (390, 490, 16), (440, 545, 14), (300, 420, 18), (360, 440, 14))))
SHIP = ('<path class="k" fill="#8B5A2B" d="M-130 0 H130 L100 60 H-110Z"/><path d="M-10 0 V-210 M60 0 V-160" stroke="#22252C" stroke-width="9"/>'
        '<path class="k" fill="#FFFDF7" d="M-90 -40 Q-10 -110 -10 -200 Q-60 -120 -90 -40Z"/><path class="k" fill="#FFFDF7" d="M0 -40 Q80 -100 60 -150 Q30 -90 0 -40Z"/>'
        '<circle cx="-60" cy="20" r="9" fill="#22252C"/><circle cx="0" cy="20" r="9" fill="#22252C"/><circle cx="60" cy="20" r="9" fill="#22252C"/>')
FLAG = lambda id, x, y, a, b, txt: f'<g transform="translate({x} {y})"><g id="{id}" class="ph"><path d="M0 0 V-220" stroke="#22252C" stroke-width="9"/><path class="k" fill="{a}" d="M0 -220 H130 V-170 H0Z"/><path class="k" fill="{b}" d="M0 -170 H130 V-120 H0Z"/><rect x="-60" y="10" width="250" height="80" rx="20" fill="#FFFDF7" class="k"/><text x="65" y="66" text-anchor="middle" font-size="44">{txt}</text></g></g>'
MOON = f'<circle r="52" fill="#FFF3B0" class="k"/><circle cx="26" cy="-14" r="44" fill="{SEA}"/>'
STAR = '<path class="k" fill="#FFC93C" d="' + 'M' + ' L'.join(f'{(52 if i % 2 == 0 else 22) * math.sin(i * math.pi / 5):.0f} {-(52 if i % 2 == 0 else 22) * math.cos(i * math.pi / 5):.0f}' for i in range(10)) + 'Z"/>'
# top-down fort map: 14 bastions round the walls
PTS = [(300, 560), (450, 500), (620, 520), (780, 560), (850, 680), (880, 820), (840, 960), (760, 1060), (620, 1100), (470, 1090), (340, 1030), (260, 920), (230, 790), (250, 660)]
poly = 'M' + ' L'.join(f'{x} {y}' for x, y in PTS) + 'Z'
cx, cy = 555, 810
def bas(i, x, y):
    a = math.atan2(y - cy, x - cx); bx, by = x + 46 * math.cos(a), y + 46 * math.sin(a)
    l, r = (x + 34 * math.cos(a + 1.6), y + 34 * math.sin(a + 1.6)), (x + 34 * math.cos(a - 1.6), y + 34 * math.sin(a - 1.6))
    return f'<g id="b{i}" class="ph"><path class="k" fill="{STONE}" d="M{l[0]:.0f} {l[1]:.0f} L{bx:.0f} {by:.0f} L{r[0]:.0f} {r[1]:.0f}Z"/></g>'

BLK = ''
for i in range(12):  # granite (grey) and coral (pink, holes) blocks that drop onto the wall
    bx, by, coral = 300 + (i % 6) * 120, 640 - (i // 6) * 60, (i + i // 6) % 2 == 0
    holes = ''.join(f'<circle cx="{bx + dx}" cy="{by + dy}" r="6" fill="#D9A3A0"/>' for dx, dy in ((24, 20), (60, 38), (92, 18))) if coral else ''
    BLK += f'<g id="bk{i}" class="ph"><rect class="k" x="{bx}" y="{by}" width="120" height="60" fill="{"#F4E3E0" if coral else "#9AA0A8"}"/>{holes}</g>'

sc = f'''
<g id="s1"><path class="k" fill="{SEA}" d="M-20 1000 H420 V1300 H-20Z"/>{WL}<path class="k" fill="{SAND}" d="M380 1000 H1100 V1300 H380Z"/>
  <g id="town1"><g id="ck1"><path class="k" fill="{GRASS}" d="M560 1000 Q680 960 800 1000Z"/><rect class="k" x="590" y="900" width="180" height="70" fill="#FFFDF7"/><path class="k" fill="#3D8BD9" d="M580 900 L680 860 L780 900Z"/><path d="M670 985 V950 M680 985 V950 M690 985 V950" stroke="#22252C" stroke-width="5"/></g>
    {HOUSE("h1", 820, 1000, "#FFC93C")}{HOUSE("h2", 950, 1000, "#9BD18E")}</g>
  <g id="fort1">{wall(380, 1000, 170, 150)}{LIGHT(470, 850)}</g>
  <path id="fl1" class="ph" fill="#2E86C1" opacity=".85" d="M550 1000 V880 Q700 860 820 890 T1100 880 V1000Z"/>
  <g transform="translate(0 90)"><g id="wave1">{WAVE}</g></g>
  {T("tc1", 560, 760, 280, "ක්‍රිකට් පිටිය", RED, "#FFFDF7", 44, 84)}{T("tn1", 800, 640, 200, "නගරය", RED, "#FFFDF7", 46, 84)}
  <g transform="translate(500 760)"><g id="gl1" class="ph"><ellipse rx="190" ry="160" fill="#FFC93C" opacity=".35"/></g></g>
  {Q("q1", 470, 470)}{T("en1", 120, 440, 300, "අන්තිමට!", "#22252C", "#FFC93C", 54, 96)}</g>
<g id="s2" class="ph"><path class="k" fill="{SEA}" d="M-20 1000 H300 V1300 H-20Z"/>{WL}<path class="k" fill="{SAND}" d="M280 1000 H1100 V1300H280Z"/>
  <g id="wl2">{wall(240, 1000, 820, 300)}</g>
  <g id="blk2">{BLK}</g>
  {FLAG("fp2", 160, 640, "#FFFDF7", "#3D8BD9", "පෘතුගීසි")}{FLAG("fd2", 160, 640, "#E8453C", "#FFFDF7", "ලන්දේසි")}
  {T("gf2", 540, 440, 360, "ගාලු කොටුව", fs=62, h=106)}{T("gr2", 560, 1010, 160, "ගල්", "#9AA0A8", "#FFFDF7", 46, 80)}{T("co2", 760, 1010, 200, "කොරල්", "#F4E3E0", fs=46, h=80)}</g>
<g id="s3" class="ph"><rect class="k" x="110" y="430" width="860" height="760" rx="30" fill="{SEA}"/>
  {"".join(f'<path d="M{x} {y} q18 -10 36 0 t36 0" fill="none" stroke="#FFFDF7" stroke-width="5" stroke-linecap="round" opacity=".7"/>' for x, y in ((150, 500), (860, 480), (150, 1120), (880, 1130), (140, 820)))}
  <path class="k" fill="{SAND}" d="{poly}"/><path d="{poly}" fill="none" stroke="{DARK}" stroke-width="18" stroke-linejoin="round"/>
  {"".join(bas(i, x, y) for i, (x, y) in enumerate(PTS))}
  {"".join(f'<rect x="{x}" y="{y}" width="60" height="44" rx="6" fill="#FFFDF7" class="ks"/><path d="M{x - 6} {y} L{x + 30} {y - 22} L{x + 66} {y}Z" fill="#B5532E" class="ks"/>' for x, y in ((420, 700), (560, 680), (660, 760), (460, 860), (600, 900), (520, 990)))}
  <g transform="translate(300 560)"><g id="ic0" class="ph"><circle r="40" fill="#FFC93C" class="k"/>{"".join(f'<path d="M{50 * math.cos(k * math.pi / 4):.0f} {50 * math.sin(k * math.pi / 4):.0f} L{66 * math.cos(k * math.pi / 4):.0f} {66 * math.sin(k * math.pi / 4):.0f}" stroke="#22252C" stroke-width="8" stroke-linecap="round"/>' for k in range(8))}</g></g>
  <g transform="translate(850 680)"><g id="ic1" class="ph">{MOON}</g></g><g transform="translate(260 920)"><g id="ic2" class="ph">{STAR}</g></g>
  {T("n3", 330, 440, 420, "බලකොටු 14", "#22252C", "#FFC93C", 60, 104)}{T("is3", 130, 470, 150, "ඉර", fs=50, h=86)}{T("ms3", 800, 740, 150, "හඳ", fs=50, h=86)}{T("ts3", 130, 1000, 180, "තරුව", fs=50, h=86)}</g>
<g id="s4" class="ph"><path class="k" fill="{SEA}" d="M-20 1000 H640 V1300 H-20Z"/>{WL}<path class="k" fill="{SAND}" d="M600 1000 H1100 V1300 H600Z"/>
  <g id="wl4">{wall(620, 1000, 480, 330)}</g>
  {Q("q4", 860, 520, 100)}
  <g transform="translate(330 760)"><g id="sw4" class="ph"><path class="k" fill="#2E86C1" d="M-120 60 Q-80 -60 20 -60 Q90 -60 110 -10 Q60 -30 40 10 Q80 30 90 60Z"/></g></g>{X("x4", 330, 740, .7)}
  {T("nw4", 120, 470, 420, "රළවලට නෙවෙයි", RED, "#FFFDF7", 46, 90)}
  <g id="sh4" class="ph"><g transform="translate(180 990) scale(.9)"><g id="sha">{SHIP}</g></g><g transform="translate(420 1010) scale(.7)"><g id="shb">{SHIP}</g></g></g>
  {"".join(f'<circle id="cb{i}" class="ph" cx="0" cy="0" r="14" fill="#22252C"/>' for i in range(4))}
  {"".join(f'<g transform="translate({x} {y})"><g id="pf{i}" class="ph"><circle r="34" fill="#FFFDF7" class="ks"/><circle cx="26" cy="-14" r="24" fill="#FFFDF7" class="ks"/></g></g>' for i, (x, y) in enumerate(((640, 820), (650, 900), (640, 760), (655, 870))))}
  {T("cn4", 120, 470, 420, "සතුරු නැව්!", "#22252C", "#FFC93C", 56, 96)}{T("yr4", 120, 470, 560, "අවුරුදු 350කට පස්සේ", "#2E8B4E", "#FFFDF7", 48, 96)}
  <g id="wave4" class="ph">{WAVE}</g>{T("ok4", 640, 440, 400, "නොසෙල්වී ✓", "#2E8B4E", "#FFFDF7", 56, 100)}</g>
'''
sc = sc.replace('V1300', 'V1320')
SEALINES = ''.join(f'<path d="M{x} {1340 + r * 110} q26 -14 52 0 t52 0" fill="none" stroke="#FFFDF7" stroke-width="6" stroke-linecap="round" opacity=".55"/>' for r in range(5) for x in range(30 + (r % 2) * 90, 1080, 180))
root = f'''    <div id="root" data-composition-id="main" data-start="0" data-duration="{END}" data-width="1080" data-height="1920">
      <div id="world" class="layer clip" data-start="0" data-duration="{END}" data-track-index="0" data-track-kind="graphics"><svg width="1080" height="1920" style="position:absolute;inset:0" data-layout-allow-overlap data-layout-allow-overflow>
        <defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#BFE3F5"/><stop offset="1" stop-color="#EAF6FC"/></linearGradient></defs>
        <rect width="1080" height="1920" fill="url(#sky)"/><g id="clouds"></g>
        <g id="cam">{sc}</g>
        <rect x="-5" y="1086" width="1090" height="214" fill="#D9C08C" class="k"/><rect x="-5" y="1290" width="1090" height="640" fill="{SEA}" class="k"/>{SEALINES}
      </svg></div>
      <div id="over" class="layer clip" data-start="0" data-duration="{END}" data-track-index="1" data-track-kind="graphics" style="z-index:2">
        <div id="p1" class="pill" style="font-size:88px">සුනාමිය <b>ගාල්ලට!</b></div><div id="p11" class="pill ph" style="font-size:60px">පවුර උඩ <b>ඇවිදලාද?</b></div>
        <div id="cm" class="pill ph" style="top:520px;font-size:56px;background:#2E8B4E;color:#fff">💬 ඔයාගේ මතකය</div>
        <div id="prog"><i><b></b></i><i><b></b></i><i><b></b></i></div><div id="caps"></div></div>
      <audio id="vo" src="voice.wav" data-start="0" data-duration="{VO}" data-track-index="9" data-volume="1"></audio>
      <audio id="music" src="assets/music.mp3" data-start="0" data-duration="{END}" data-track-index="8" data-volume="1"></audio>
'''
D = {'pop': (.5, .3), 'whoosh-short': (.57, .22), 'whoosh': (1.0, .3), 'error': (.4, .2), 'impact-bass-1': (1.2, .32), 'impact-bass-2': (1.0, .25), 'chime': (1.2, .22), 'sparkle': (1.2, .22), 'ping': (.8, .25), 'click-soft': (.37, .4), 'riser': (1.5, .18)}
fx = [(0, 'whoosh'), (1.75, 'impact-bass-1'), (1.95, 'error'), (2.8, 'pop'), (3.3, 'whoosh-short'), (4.75, 'riser'), (5.4, 'ping'), (6.6, 'pop'),
      (8.35, 'whoosh-short'), (8.5, 'pop'), (9.5, 'pop'), (11.1, 'whoosh-short'), (11.3, 'click-soft'), (11.5, 'click-soft'), (11.7, 'click-soft'), (11.9, 'click-soft'), (12.1, 'pop'), (12.7, 'pop'),
      (13.65, 'whoosh-short'), (13.8, 'pop'), (15.0, 'chime'), (15.5, 'pop'), (16.05, 'sparkle'), (17.3, 'whoosh-short'), (17.45, 'error'), (19.1, 'pop'), (19.5, 'error'),
      (20.3, 'whoosh-short'), (20.9, 'impact-bass-2'), (21.4, 'impact-bass-2'), (21.9, 'impact-bass-2'), (23.0, 'whoosh-short'), (23.2, 'pop'), (24.4, 'whoosh'), (25.2, 'impact-bass-1'), (25.7, 'chime'),
      (27.1, 'whoosh-short'), (27.3, 'pop'), (29.6, 'pop'), (30.6, 'whoosh')]
for i, (t, n) in enumerate(fx):
    d, v = D[n]
    ms = ' data-media-start="0.58"' if n == 'error' else ''
    root += f'      <audio id="fx{i}" src="assets/sfx/{n}.mp3" data-start="{t}"{ms} data-duration="{d}" data-track-index="{10 + i % 4}" data-volume="{v}"></audio>\n'
root += '    </div>\n'
cap = src[src.index('      const cues = []; let g = [];'):src.index('      tl.set({}, {}, END);')].replace('46.3', '31.0')
cap = cap.replace('      const box = $("#caps");', '''      // a lone last word takes the word before it along, so no one-word caption flashes by
      for (let i = 1; i < cues.length; i++) if (cues[i].length === 1 && !opens(cues[i][0]) && cues[i - 1].length > 2) cues[i].unshift(cues[i - 1].pop());
      const box = $("#caps");''')
assert 'unshift' in cap
js = open('scenes.js', encoding='utf-8').read().replace('/*CAPTIONS*/', cap)
open('index.html', 'w', encoding='utf-8').write(head + root + '    <script>\n' + js + '\n    </script>\n  </body>\n</html>\n')
