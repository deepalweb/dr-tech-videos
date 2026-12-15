# rail01's head CSS + this video's scenes -> index.html (run: python -X utf8 build.py)
import re
src = open('../rail01/index.html', encoding='utf-8').read()
END, VO = '38.9', '38.84'
head = re.sub(r'<!-- Vishwalokaya.*?-->', '<!-- Vishwalokaya · video 19: Kotte, the fort in a swamp. Style: Vishwa Denuma cartoon. Built by build.py -->', src[:src.index('    <div id="root"')])
T = lambda id, x, y, w, txt, bg='#FFC93C', fg='#22252C', fs=46, h=84: f'<g transform="translate({x} {y})"><g id="{id}" class="ph"><rect width="{w}" height="{h}" rx="20" fill="{bg}" class="k"/><text x="{w/2}" y="{h*.69}" text-anchor="middle" font-size="{fs}" fill="{fg}">{txt}</text></g></g>'
X = lambda id, x, y, s=1: f'<g transform="translate({x} {y}) scale({s})"><g id="{id}" class="ph"><path d="M-70 -70 L70 70 M70 -70 L-70 70" stroke="#22252C" stroke-width="38" stroke-linecap="round"/><path d="M-70 -70 L70 70 M70 -70 L-70 70" stroke="#E8453C" stroke-width="24" stroke-linecap="round"/></g></g>'
STONE, DARK, RED, WATER, MUD, GRASS = '#C9A27A', '#8C6A4E', '#E8453C', '#5FA8A0', '#8B6B47', '#7CC36B'


def fort(x, base, w=360, h=220):  # side view: wall with battlements, gate, two towers, flag
    top = base - h
    s = f'<rect class="k" x="{x}" y="{top}" width="{w}" height="{h}" fill="{STONE}"/>'
    s += ''.join(f'<rect class="k" x="{x + i}" y="{top - 34}" width="34" height="36" fill="{STONE}"/>' for i in range(0, w - 20, 62))
    for tx in (x - 30, x + w - 60):
        s += f'<rect class="k" x="{tx}" y="{top - 70}" width="90" height="{h + 70}" fill="#B8916A"/>' + ''.join(f'<rect class="k" x="{tx + i}" y="{top - 98}" width="26" height="30" fill="#B8916A"/>' for i in (0, 32, 64))
    s += f'<path class="k" fill="#3A2E25" d="M{x + w / 2 - 50} {base} V{base - 90} A50 50 0 0 1 {x + w / 2 + 50} {base - 90} V{base}Z"/>'
    s += ''.join(f'<path d="M{x + 30} {y} h{w - 60}" stroke="{DARK}" stroke-width="5" stroke-dasharray="40 30"/>' for y in range(int(top) + 40, base - 100, 50))
    s += f'<path d="M{x + w / 2} {top - 34} V{top - 150}" stroke="#22252C" stroke-width="8"/><path class="k flag" d="M{x + w / 2} {top - 150} l90 26 l-90 26Z" fill="{RED}"/>'
    return s


def swamp(x0, x1, y=990, id=''):  # water + reeds from x0 to x1, reaching below the frame
    s = f'<g{f" id={chr(34)}{id}{chr(34)}" if id else ""}><path class="k" fill="{WATER}" d="M{x0} {y} H{x1} V1300 H{x0}Z"/>'
    s += ''.join(f'<path d="M{xx} {y + 40 + (i % 3) * 45} q26 -14 52 0 t52 0" fill="none" stroke="#FFFDF7" stroke-width="6" stroke-linecap="round" opacity=".6"/>' for i, xx in enumerate(range(x0 + 30, x1 - 90, 150)))
    s += ''.join(f'<path d="M{xx} {y + 6} q-8 -60 -20 -90 M{xx + 10} {y + 6} q2 -70 8 -110 M{xx + 20} {y + 6} q10 -50 26 -80" fill="none" stroke="#3E7D3A" stroke-width="7" stroke-linecap="round"/><ellipse cx="{xx + 10}" cy="{y - 100}" rx="7" ry="20" fill="{DARK}"/>' for xx in range(x0 + 60, x1 - 40, 230))
    return s + '</g>'


LAND = lambda x0, x1, y=1000: f'<path class="k" fill="{GRASS}" d="M{x0} {y} H{x1} Q{x1 + 30} {y + 20} {x1 + 10} 1300 H{x0}Z"/>'
MOUND = lambda x0, x1, y=990: f'<path class="k" fill="#D9C08C" d="M{x0} {y + 10} Q{(x0 + x1) / 2} {y - 40} {x1} {y + 10}Z"/>'
CROWN = '<path class="k" fill="#FFC93C" d="M-70 40 L-80 -30 L-40 0 L0 -50 L40 0 L80 -30 L70 40Z"/>'

# top-down map of the triangle fort: short (moat) side on top, two long marsh sides
A, B, C = (330, 560), (750, 560), (540, 1080)
tri = f'M{A[0]} {A[1]} L{B[0]} {B[1]} L{C[0]} {C[1]}Z'

sc = f'''
<g id="s1">{LAND(-20, 450)}{swamp(420, 1100)}{MOUND(620, 1070)}<g id="fort1">{fort(680, 990, 330)}</g><g id="army1"></g>
  {T("tm1", 470, 880, 260, "මඩ වගුර", MUD, "#FFFDF7", 50, 90)}</g>
<g id="s2" class="ph"><path class="k" fill="#6BB35C" d="M-20 1300 V1000 Q120 1000 260 760 Q300 700 340 760 Q480 1000 560 1000 V1300Z"/>
  <g transform="translate(225 775) scale(.4)"><g transform="translate(-180 0)">{fort(0, 0)}</g></g>{T("hl2", 120, 560, 330, "කඳු උඩ ✓", "#2E8B4E", "#FFFDF7", 52, 96)}
  <g id="sw2" class="ph">{swamp(560, 1100)}{MOUND(640, 1000)}<g transform="translate(820 990) scale(.4)"><g transform="translate(-180 0)">{fort(0, 0)}</g></g></g>
  <g transform="translate(820 640)"><g id="q2" class="ph"><circle r="90" fill="{RED}" class="k"/><text y="44" text-anchor="middle" class="num" font-size="130" fill="#FFFDF7">?</text></g></g></g>
<g id="s3" class="ph">{swamp(-20, 1100, 900)}
  <g id="rip3">{"".join(f'<ellipse id="r3{i}" cx="540" cy="1000" rx="60" ry="16" fill="none" stroke="#FFFDF7" stroke-width="7"/>' for i in range(3))}</g>
  <g transform="translate(540 700)"><g id="q3" class="ph"><circle r="150" fill="#FFC93C" opacity=".35"/><circle r="110" fill="#FFC93C" class="k"/><text y="62" text-anchor="middle" class="num" font-size="170">?</text></g></g>
  {T("rt3", 150, 460, 360, "මුළු රටම!", RED, "#FFFDF7", 56, 100)}{T("en3", 560, 460, 360, "අන්තිමට!", "#22252C", "#FFC93C", 56, 100)}</g>
<g id="s4" class="ph">{LAND(-20, 400)}{swamp(380, 1100)}{MOUND(520, 1040)}<g id="dn4"></g>
  <g id="wall4">{"".join(f'<g id="wb{i}" class="ph"><rect class="k" x="{600 + (i % 4) * 95}" y="{930 - (i // 4) * 60}" width="95" height="60" fill="{STONE}"/></g>' for i in range(8))}</g>
  <g transform="translate(790 640)"><g id="pin4" class="ph"><path class="k" fill="{RED}" d="M0 120 Q-80 20 -80 -20 A80 80 0 0 1 80 -20 Q80 20 0 120Z"/><circle r="30" fill="#FFFDF7" class="k"/></g></g>
  {T("kt4", 620, 450, 340, "කෝට්ටේ", fs=64, h=110)}{T("al4", 120, 450, 380, "අලකේශ්වර", "#22252C", "#FFC93C", 54, 100)}{T("yr4", 120, 570, 380, "අවුරුදු 600+", "#2E8B4E", "#FFFDF7", 52, 96)}</g>
<g id="s5" class="ph"><rect class="k" x="110" y="430" width="860" height="760" rx="30" fill="#9BD18E"/>
  <g id="mw5" class="ph"><path class="k" fill="{WATER}" d="M150 470 L{A[0]} {A[1]} L{C[0]} {C[1]} L{C[0] - 40} 1150 L150 1150Z"/><path class="k" fill="{WATER}" d="M930 470 L{B[0]} {B[1]} L{C[0]} {C[1]} L{C[0] + 40} 1150 L930 1150Z"/>
    {"".join(f'<path d="M{x} {y} q14 -10 28 0 t28 0" fill="none" stroke="#FFFDF7" stroke-width="5" stroke-linecap="round"/>' for x, y in ((180, 700), (230, 900), (330, 1080), (820, 700), (770, 900), (700, 1080)))}</g>
  <path class="k" fill="#E9D7A8" d="{tri}"/>
  <path id="tr5" d="{tri}" fill="none" stroke="{RED}" stroke-width="14" stroke-linejoin="round"/>
  <g id="mo5" class="ph"><path d="M{A[0] - 30} {A[1] - 46} H{B[0] + 30}" stroke="#22252C" stroke-width="44" stroke-linecap="round"/><path d="M{A[0] - 30} {A[1] - 46} H{B[0] + 30}" stroke="#4FA3D9" stroke-width="32" stroke-linecap="round"/></g>
  <g id="wl5" class="ph"><path d="{tri}" fill="none" stroke="#22252C" stroke-width="30" stroke-linejoin="round"/><path d="{tri}" fill="none" stroke="{STONE}" stroke-width="20" stroke-linejoin="round" stroke-dasharray="30 8"/></g>
  {T("tg5", 380, 700, 320, "ත්‍රිකෝණය", fs=50, h=90)}{T("sw5a", 130, 780, 180, "වගුර", "#2D6E68", "#FFFDF7", 46, 84)}{T("sw5b", 770, 780, 180, "වගුර", "#2D6E68", "#FFFDF7", 46, 84)}
  {T("mo5t", 380, 440, 320, "දිය අගල", "#4FA3D9", "#FFFDF7", 50, 90)}{T("wl5t", 380, 820, 320, "ගල් පවුරු", STONE, "#22252C", 50, 90)}
  {T("jd5", 230, 600, 620, "ජල දුර්ගය!", "#22252C", "#FFC93C", 80, 130)}</g>
<g id="s6" class="ph">{LAND(-20, 380)}{swamp(360, 1100)}<g transform="translate(840 990) scale(.45)"><g transform="translate(-180 0)">{fort(0, 0)}</g></g>
  <g id="sd6"></g><path class="k" fill="{WATER}" d="M360 1040 H1100 V1300 H360Z"/><path d="M380 1040 H1100" stroke="#FFFDF7" stroke-width="6" opacity=".6"/>
  {X("x6", 560, 760, .8)}{T("no6", 660, 700, 240, "බෑ!", RED, "#FFFDF7", 60, 100)}</g>
<g id="s7" class="ph">{LAND(-20, 450)}{swamp(420, 1100)}{MOUND(620, 1070)}<g id="fort7">{fort(680, 990, 330)}</g>
  <g id="ruin7" class="ph"><rect class="k" x="670" y="900" width="120" height="90" fill="{STONE}"/><rect class="k" x="820" y="940" width="90" height="50" fill="{STONE}"/><rect class="k" x="930" y="920" width="110" height="70" fill="{STONE}"/></g>
  <g id="army7"></g><g transform="translate(845 560)"><g id="cr7" class="ph">{CROWN}</g></g>
  {T("at7", 100, 450, 380, "ආක්‍රමණය!", RED, "#FFFDF7", 56, 100)}{X("x7", 450, 830, .7)}{T("st7", 100, 450, 380, "නැවතුණා!", "#2E8B4E", "#FFFDF7", 56, 100)}
  {T("cp7", 100, 450, 380, "අගනුවර", fs=60, h=100)}{T("td7", 380, 450, 320, "අද...?", "#22252C", "#FFC93C", 60, 100)}</g>
<g id="s9" class="ph">{swamp(-20, 1100, 960)}<path class="k" fill="{GRASS}" d="M250 1000 Q540 900 830 1000 Q540 1040 250 1000Z"/>
  <g id="pa9" class="ph"><rect class="k" x="330" y="900" width="420" height="50" fill="#FFFDF7"/>
    {"".join(f'<rect class="k" x="{x}" y="{y}" width="{w}" height="{950 - y - 50}" fill="#FFFDF7"/><path d="{" ".join(f"M{x + 14 + j * 26} {y + 8} V{900 - 6}" for j in range(int((w - 20) / 26)))}" stroke="#9AA7B5" stroke-width="5"/><path class="k" fill="#7A4E36" d="M{x - 24} {y} L{x + 20} {y - 46} H{x + w - 20} L{x + w + 24} {y}Z"/><path class="k" fill="#7A4E36" d="M{x + 14} {y - 46} L{x + 44} {y - 84} H{x + w - 44} L{x + w - 14} {y - 46}Z"/>' for x, y, w in ((350, 820, 120), (610, 820, 120), (460, 770, 160)))}</g>
  <g transform="translate(540 700)"><g id="q9" class="ph"><circle r="80" fill="{RED}" class="k"/><text y="40" text-anchor="middle" class="num" font-size="120" fill="#FFFDF7">?</text></g></g>
  {T("dy9", 120, 850, 330, "දියවන්නා", "#2D6E68", "#FFFDF7", 50, 90)}{T("pl9", 150, 450, 780, "පාර්ලිමේන්තුව!", "#22252C", "#FFC93C", 76, 124)}</g>
'''
REEDS = ''.join(f'<path d="M{x} {1310 + r * 120} q-6 -40 -16 -60 M{x + 8} {1310 + r * 120} q2 -48 6 -74 M{x + 16} {1310 + r * 120} q8 -34 20 -54" fill="none" stroke="#3E7D3A" stroke-width="6" stroke-linecap="round"/>' for r in range(5) for x in range(20 + (r % 2) * 70, 1080, 140))
root = f'''    <div id="root" data-composition-id="main" data-start="0" data-duration="{END}" data-width="1080" data-height="1920">
      <div id="world" class="layer clip" data-start="0" data-duration="{END}" data-track-index="0" data-track-kind="graphics"><svg width="1080" height="1920" style="position:absolute;inset:0" data-layout-allow-overlap data-layout-allow-overflow>
        <defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#BFE3F5"/><stop offset="1" stop-color="#EAF6FC"/></linearGradient></defs>
        <rect width="1080" height="1920" fill="url(#sky)"/><g id="clouds"></g><path d="M0 900 Q180 800 360 880 T720 860 T1080 840 V1100 H0Z" fill="#A9D9A0" stroke="#22252C" stroke-width="5" opacity=".7"/>
        <g id="cam">{sc}</g>
        <rect x="-5" y="1086" width="1090" height="214" fill="#4E8F86" class="k"/><rect x="-5" y="1290" width="1090" height="640" fill="#5E9C6A" class="k"/>{REEDS}
      </svg></div>
      <div id="over" class="layer clip" data-start="0" data-duration="{END}" data-track-index="1" data-track-kind="graphics" style="z-index:2">
        <div id="p1" class="pill" style="font-size:84px">වගුරක් <b>මැද?!</b></div><div id="p11" class="pill ph" style="font-size:58px">පරණ පවුරු <b>දැකලාද?</b></div>
        <div id="abA" class="ab ph" style="left:120px;background:#2E8B4E"><b>A</b>ඔව්</div><div id="abB" class="ab ph" style="left:450px;background:#E8453C"><b>B</b>නෑ</div>
        <div id="prog"><i><b></b></i><i><b></b></i><i><b></b></i></div><div id="caps"></div></div>
      <audio id="vo" src="voice.wav" data-start="0" data-duration="{VO}" data-track-index="9" data-volume="1"></audio>
      <audio id="music" src="assets/music.mp3" data-start="0" data-duration="{END}" data-track-index="8" data-volume="1"></audio>
'''
D = {'pop': (.5, .3), 'whoosh-short': (.57, .22), 'error': (.4, .2), 'impact-bass-1': (1.2, .3), 'impact-bass-2': (1.0, .25), 'chime': (1.2, .22), 'sparkle': (1.2, .22), 'ping': (.8, .25), 'click-soft': (.37, .4), 'riser': (1.5, .18)}
fx = [(.15, 'impact-bass-2'), (2.3, 'pop'), (3.4, 'whoosh-short'), (4.6, 'pop'), (5.35, 'whoosh-short'), (5.5, 'error'), (6.1, 'whoosh-short'), (6.3, 'riser'), (7.1, 'pop'), (8.9, 'ping'), (9.6, 'pop'),
      (10.45, 'whoosh-short'), (10.6, 'pop'), (11.6, 'pop'), (12.3, 'pop'), (12.9, 'click-soft'), (13.15, 'click-soft'), (13.4, 'click-soft'), (13.65, 'click-soft'),
      (14.15, 'whoosh-short'), (14.4, 'pop'), (15.35, 'pop'), (16.6, 'pop'), (18.3, 'impact-bass-2'), (19.2, 'impact-bass-1'), (19.3, 'sparkle'), (20.5, 'whoosh-short'), (22.3, 'error'),
      (23.2, 'whoosh-short'), (23.35, 'impact-bass-2'), (24.6, 'impact-bass-1'), (24.7, 'error'), (25.2, 'pop'), (26.8, 'chime'), (27.0, 'pop'), (29.0, 'whoosh-short'), (29.9, 'pop'),
      (30.9, 'whoosh-short'), (31.1, 'pop'), (31.9, 'ping'), (33.1, 'impact-bass-1'), (33.25, 'sparkle'), (34.8, 'whoosh-short'), (37.1, 'click-soft'), (38.0, 'click-soft')]
for i, (t, n) in enumerate(fx):
    d, v = D[n]
    ms = ' data-media-start="0.58"' if n == 'error' else ''
    root += f'      <audio id="fx{i}" src="assets/sfx/{n}.mp3" data-start="{t}"{ms} data-duration="{d}" data-track-index="{10 + i % 4}" data-volume="{v}"></audio>\n'
root += '    </div>\n'
cap = src[src.index('      const cues = []; let g = [];'):src.index('      tl.set({}, {}, END);')].replace('46.3', '38.6')
cap = cap.replace('      const box = $("#caps");', '''      // a lone last word takes the word before it along, so no one-word caption flashes by
      for (let i = 1; i < cues.length; i++) if (cues[i].length === 1 && !opens(cues[i][0]) && cues[i - 1].length > 2) cues[i].unshift(cues[i - 1].pop());
      const box = $("#caps");''')
assert 'unshift' in cap
js = open('scenes.js', encoding='utf-8').read().replace('/*CAPTIONS*/', cap)
open('index.html', 'w', encoding='utf-8').write(head + root + '    <script>\n' + js + '\n    </script>\n  </body>\n</html>\n')
