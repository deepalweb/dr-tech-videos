# rail01's head CSS + this video's scenes -> index.html (run: python -X utf8 build.py)
import re
src = open('../rail01/index.html', encoding='utf-8').read()
END = '42.2'
head = re.sub(r'<!-- Vishwalokaya.*?-->', '<!-- Vishwalokaya · video 16: the Demodara loop. Style: Vishwa Denuma cartoon. Built by build.py -->', src[:src.index('    <div id="root"')])
T = lambda id, x, y, w, txt, bg='#FFC93C', fg='#22252C', fs=46, h=84: f'<g transform="translate({x} {y})"><g id="{id}" class="ph"><rect width="{w}" height="{h}" rx="20" fill="{bg}" class="k"/><text x="{w/2}" y="{h*.69}" text-anchor="middle" font-size="{fs}" fill="{fg}">{txt}</text></g></g>'
X = lambda id, x, y, s=1: f'<g transform="translate({x} {y}) scale({s})"><g id="{id}" class="ph"><path d="M-70 -70 L70 70 M70 -70 L-70 70" stroke="#22252C" stroke-width="38" stroke-linecap="round"/><path d="M-70 -70 L70 70 M70 -70 L-70 70" stroke="#E8453C" stroke-width="24" stroke-linecap="round"/></g></g>'
NUM = lambda id, x, y, fs, txt: f'<text id="{id}" class="num ph" x="{x}" y="{y}" font-size="{fs}" fill="#FFC93C" stroke="#22252C" stroke-width="10" paint-order="stroke">{txt}</text>'
BULB = '<circle r="62" fill="#FFC93C" class="k"/><rect x="-26" y="54" width="52" height="40" rx="8" fill="#9AA0A8" class="k"/><path d="M0 -84 V-112 M-74 -40 L-100 -52 M74 -40 L100 -52 M-60 -68 L-80 -88 M60 -68 L80 -88" stroke="#22252C" stroke-width="8" stroke-linecap="round"/>'


def rail(y, x0, x1):
    return ''.join(f'<rect x="{x}" y="{y-3}" width="16" height="20" fill="#8A5A34" stroke="#22252C" stroke-width="3"/>' for x in range(x0, x1, 36)) + f'<path d="M{x0} {y} H{x1}" stroke="#22252C" stroke-width="10"/>'


# the loop as the train sees it: over the top, round the bend, back through the tunnel
PATH = 'M-900 650 H860 C1060 650 1060 985 860 985 H-1100'


def land(p):  # side view: station on top, tunnel right under it, the bend hidden behind the front hill
    return f'''<path class="k" fill="#7CC36B" d="M-20 1090 V662 H1100 V1090Z"/><path d="M-20 690 H1100 M60 740 h60 M300 770 h70 M600 750 h60" stroke="#5E9C6A" stroke-width="8" stroke-linecap="round"/>
      <path class="k" fill="#D9B98A" d="M-20 1000 V830 H200 V1000Z"/><path class="k" fill="#3A3F4A" d="M200 1000 V880 Q200 840 250 840 H720 Q770 840 770 880 V1000Z"/><path d="M290 846 V872 M380 846 V872 M470 846 V872 M560 846 V872 M650 846 V872" stroke="#5B616C" stroke-width="8"/>
      {rail(985, -20, 1100)}<rect x="-20" y="1002" width="1120" height="90" fill="#7CC36B" class="k"/>
      <g id="{p}st"><rect class="k" x="262" y="524" width="290" height="124" fill="#FFFDF7"/><path class="k" fill="#E8453C" d="M232 528 L276 466 H538 L582 528Z"/><rect class="ks" x="284" y="574" width="44" height="74" fill="#3D8BD9"/><rect class="ks" x="486" y="578" width="46" height="40" fill="#BFE3F5"/><rect class="ks" x="336" y="540" width="142" height="48" rx="6" fill="#FFC93C"/><text x="407" y="574" text-anchor="middle" font-size="26">දෙමෝදර</text></g>
      <g id="{p}tr0"></g>{rail(650, -20, 1100)}
      <g id="{p}train"></g>
      <path class="k" fill="#9AA0A8" d="M170 1002 V880 Q170 812 250 812 V842 Q204 842 204 884 V1002Z"/>
      <path class="k" fill="#5E9C6A" d="M752 1092 Q770 720 900 590 Q1010 500 1100 560 V1092Z"/><g id="{p}tr1"></g>
      <path id="{p}route" d="M800 700 C950 700 960 940 815 940" fill="none" stroke="#FFFDF7" stroke-width="12" stroke-dasharray="26 20" stroke-linecap="round"/><path d="M838 908 L804 940 L840 968" fill="none" stroke="#FFFDF7" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>'''


LOOP = 'M-30 560 H330 C640 560 800 640 790 800 C780 950 560 1010 420 930 C330 880 330 760 330 560 V440'
COIL = 'M150 70 L147 77 L137 84 L123 89 L103 94 L80 98 L53 100 L25 101 L-4 100 L-33 97 L-60 92 L-85 86 L-106 78 L-123 69 L-135 60 L-141 49 L-142 39 L-137 28 L-126 18 L-111 9 L-92 1 L-68 -6 L-43 -11 L-16 -15 L12 -17 L39 -17 L64 -16 L87 -13 L105 -8 L120 -3 L130 4 L134 11 L133 18 L127 24 L116 31 L100 36 L80 40 L58 43 L33 44 L7 44 L-19 42 L-44 38 L-67 32 L-87 25 L-104 17 L-116 7 L-124 -3 L-126 -14 L-124 -24 L-117 -34 L-105 -44 L-89 -53 L-70 -60 L-48 -66 L-24 -70 L1 -73 L25 -74 L48 -73 L69 -71 L87 -67 L101 -62 L112 -56 L117 -49 L118 -42 L115 -35 L107 -29 L94 -23 L78 -18 L59 -15 L38 -13 L16 -12 L-7 -14 L-30 -17 L-51 -22 L-70 -29 L-85 -36 L-98 -45 L-106 -55 L-110 -66 L-110 -76'


def icon(n):
    return ['<path class="ks" fill="#7CC36B" d="M-74 50 L-34 -46 L0 50Z"/><path class="ks" fill="#5E9C6A" d="M0 50 L34 6 L74 50Z"/>',
            '<path class="ks" fill="#F2C98A" d="M-74 44 L74 44 L74 14Z"/><text x="0" y="0" text-anchor="middle" class="num" font-size="42">1:44</text>',
            '<circle r="44" cx="10" cy="4" fill="none" stroke="#22252C" stroke-width="24"/><circle r="44" cx="10" cy="4" fill="none" stroke="#FFC93C" stroke-width="12"/><path d="M-78 -40 H10" stroke="#22252C" stroke-width="24" stroke-linecap="round"/><path d="M-78 -40 H10" stroke="#FFC93C" stroke-width="12" stroke-linecap="round"/>'][n - 1]


bad = lambda n, x: f'<g transform="translate({x} 590)"><g id="bd{n}" class="ph"><rect x="-112" y="-110" width="224" height="250" rx="28" fill="#FFFDF7" class="k"/><g transform="translate(0 34)">{icon(n)}</g><circle cx="-84" cy="-92" r="46" fill="#FFC93C" class="k"/><text x="-84" y="-72" text-anchor="middle" class="num" font-size="54">{n}</text></g></g>'
tea = ''.join(f'<ellipse cx="{x}" cy="{y}" rx="46" ry="24" fill="#4CB86A" stroke="#22252C" stroke-width="4"/>' for y, xs in ((830, range(-10, 1100, 104)), (880, range(40, 1100, 104))) for x in xs)
sc = f'''
<g id="s1"><g id="zoom1">{land("a")}</g></g>
<g id="s2" class="ph">{bad(1, 235)}{bad(2, 500)}{bad(3, 765)}<g transform="translate(130 800)"><g id="mys" class="ph"><rect width="430" height="240" rx="28" fill="#3D8BD9" class="k"/><g transform="translate(130 124) scale(.95)">{BULB}</g><text x="310" y="178" text-anchor="middle" class="num" font-size="170" fill="#FFC93C" stroke="#22252C" stroke-width="9" paint-order="stroke">?</text></g></g><g id="dn2"></g></g>
<g id="s3" class="ph"><path class="k" fill="#7CC36B" d="M-20 1090 V600 H380 Q440 620 450 760 Q470 1000 560 1010 H640 Q690 1000 720 940 Q740 900 800 900 H1100 V1090Z"/>{rail(590, -20, 390)}{rail(890, 790, 1100)}<g id="tre3"></g><g id="t3"></g>
  <path d="M400 590 H700" stroke="#22252C" stroke-width="6" stroke-dasharray="16 14"/><g id="gap" class="ph"><path d="M640 612 V868" stroke="#E8453C" stroke-width="18"/><path d="M606 652 L640 606 L674 652 M606 828 L640 874 L674 828" fill="none" stroke="#E8453C" stroke-width="18" stroke-linecap="round" stroke-linejoin="round"/></g>{T("tg3", 500, 450, 380, "උස වෙනස!", "#E8453C", "#FFFDF7", 56, 96)}</g>
<g id="s4" class="ph"><g id="gentle"><path class="k" fill="#F2C98A" d="M120 1000 H860 V900Z"/><g transform="translate(120 1000) rotate(-7.7)">{rail(-6, 0, 740)}<g id="t4"></g></g>{T("m44", 330, 1014, 290, "මීටර් 44 →", "#FFFDF7", fs=40, h=64)}{T("m1", 600, 700, 250, "මීටර් 1 ↑", "#E8453C", "#FFFDF7", 42, 76)}<g id="m1l" class="ph"><path d="M860 900 V1000" stroke="#E8453C" stroke-width="16" stroke-linecap="round"/><path d="M780 784 Q850 810 856 880" fill="none" stroke="#22252C" stroke-width="8" stroke-linecap="round"/></g>{NUM("rt", 120, 560, 170, "1 : 44")}</g>
  <g id="steep" class="ph"><path class="k" fill="#F2C98A" d="M120 1060 H860 V560Z"/><g transform="translate(120 1060) rotate(-34)">{rail(-6, 0, 880)}<g id="t4b"></g></g>{X("x4", 260, 610, 1.1)}{T("no4", 400, 470, 240, "බෑ!", "#E8453C", "#FFFDF7", 64, 110)}</g></g>
<g id="s5" class="ph"><rect x="-20" y="360" width="1120" height="740" fill="#A9D9A0"/><ellipse class="ks" cx="560" cy="770" rx="150" ry="110" fill="#7CC36B"/><ellipse class="ks" cx="560" cy="765" rx="84" ry="58" fill="#5E9C6A"/><g id="tre5"></g>
  <path id="lp0" d="{LOOP}" fill="none" stroke="#22252C" stroke-width="44" stroke-linejoin="round"/><path id="lp1" d="{LOOP}" fill="none" stroke="#FFC93C" stroke-width="28" stroke-linejoin="round"/><g id="over5" class="ph"><path d="M230 560 H430" stroke="#22252C" stroke-width="44"/><path d="M220 560 H440" stroke="#FFC93C" stroke-width="28"/></g>
  <g id="dot5" opacity="0"><rect class="k" x="-46" y="-21" width="92" height="42" rx="12" fill="#2E7D5B"/><circle cx="26" r="10" fill="#FFC93C" class="ks"/></g><g id="st5" class="ph"><rect class="k" x="240" y="476" width="180" height="56" rx="8" fill="#E8453C"/><path d="M240 504 H420" stroke="#22252C" stroke-width="5"/></g>{T("tl5", 500, 400, 360, "රවුමක්!", fs=64, h=108)}</g>
<g id="s6" class="ph"><g id="zoom6">{land("b")}{T("un6", 570, 700, 290, "යටින්ම!", "#E8453C", "#FFFDF7", 56, 96)}<g id="ar6" class="ph"><path d="M407 690 V820 M362 780 L407 830 L452 780" fill="none" stroke="#22252C" stroke-width="36" stroke-linecap="round" stroke-linejoin="round"/><path d="M407 690 V820 M362 780 L407 830 L452 780" fill="none" stroke="#FFC93C" stroke-width="20" stroke-linecap="round" stroke-linejoin="round"/></g></g></g>
<g id="s7" class="ph"><path class="k" fill="#7CC36B" d="M-20 1090 V1040 Q540 1010 1100 1040 V1090Z"/><g id="en7"></g><text id="q7" class="num ph" x="610" y="880" text-anchor="middle" font-size="430" fill="#FFC93C" stroke="#22252C" stroke-width="14" paint-order="stroke">?</text></g>
<g id="s8" class="ph"><g id="zoom8"><path class="k" fill="#5E9C6A" d="M-20 1090 V760 Q300 690 560 750 T1100 730 V1090Z"/>{tea}<path class="k" fill="#7CC36B" d="M-20 1090 V1010 H1100 V1090Z"/><g id="en8"></g><g id="kk8"></g><g id="cloth" class="ph"><path id="clo0" fill="none" stroke="#22252C" stroke-width="48" stroke-linecap="round"/><path id="clo1" fill="none" stroke="#E8453C" stroke-width="36" stroke-linecap="round"/><path id="clo2" fill="none" stroke="#FFFDF7" stroke-width="5" stroke-linecap="round" stroke-dasharray="20 18"/></g></g>{T("fk", 120, 380, 360, "ජනප්‍රවාදය", fs=52, h=92)}</g>
<g id="s9" class="ph"><g transform="translate(270 730) scale(1.05)"><path d="{COIL}" fill="none" stroke="#22252C" stroke-width="50" stroke-linecap="round" stroke-linejoin="round"/><path d="{COIL}" fill="none" stroke="#E8453C" stroke-width="38" stroke-linecap="round" stroke-linejoin="round"/></g>
  <g id="eq9" class="ph"><path class="k" fill="#FFC93C" d="M448 716 H508 V684 L568 738 L508 792 V760 H448Z"/></g><g transform="translate(740 730) scale(1.05)"><g id="lo9" class="ph"><path d="{COIL}" fill="none" stroke="#22252C" stroke-width="40" stroke-linecap="round"/><path d="{COIL}" fill="none" stroke="#FFFDF7" stroke-width="26" stroke-linecap="round"/><path d="{COIL}" fill="none" stroke="#22252C" stroke-width="22" stroke-dasharray="7 17"/></g></g><g transform="translate(508 530)"><g id="bu9" class="ph">{BULB}</g></g>{T("ta9", 140, 900, 270, "තලප්පාව", fs=48)}{T("tb9", 600, 900, 230, "පීල්ල", fs=48)}</g>
<g id="s10" class="ph">{land("c")}{T("h100", 560, 380, 320, "අවුරුදු 100+", fs=48, h=92)}</g>
<g id="s11" class="ph"><path class="k" fill="#7CC36B" d="M-20 1090 V1060 Q540 1030 1100 1060 V1090Z"/><g transform="translate(330 890)"><ellipse rx="180" ry="92" fill="#A9D9A0" stroke="#22252C" stroke-width="40"/><ellipse rx="180" ry="92" fill="none" stroke="#FFC93C" stroke-width="24"/><g id="dot11"><rect class="k" x="-40" y="-19" width="80" height="38" rx="11" fill="#3D8BD9"/></g></g><g id="dn"></g></g>
'''
root = f'''    <div id="root" data-composition-id="main" data-start="0" data-duration="{END}" data-width="1080" data-height="1920">
      <div id="world" class="layer clip" data-start="0" data-duration="{END}" data-track-index="0" data-track-kind="graphics"><svg width="1080" height="1920" style="position:absolute;inset:0" data-layout-allow-overlap data-layout-allow-overflow>
        <defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#BFE3F5"/><stop offset="1" stop-color="#EAF6FC"/></linearGradient></defs>
        <path id="tpath" d="{PATH}" fill="none"/>
        <rect width="1080" height="1920" fill="url(#sky)"/><g id="clouds"></g><path d="M0 860 Q180 760 360 840 T720 820 T1080 800 V1100 H0Z" fill="#A9D9A0" stroke="#22252C" stroke-width="5" opacity=".7"/>
        <g id="cam">{sc}</g>
        <rect x="-5" y="1086" width="1090" height="214" fill="#6BB35C" class="k"/><rect x="-5" y="1290" width="1090" height="640" fill="#B58A52" class="k"/>
        <g fill="#D9B98A" stroke="#22252C" stroke-width="5"><ellipse cx="160" cy="1360" rx="34" ry="20"/><ellipse cx="820" cy="1350" rx="26" ry="16"/><ellipse cx="460" cy="1750" rx="40" ry="24"/><ellipse cx="930" cy="1780" rx="34" ry="20"/></g>
        <path d="M-20 1420 H1100 V1640 H-20Z" fill="#3A3F4A" class="k"/>{rail(1612, -20, 1100)}<g id="deeptrain"></g>
      </svg></div>
      <div id="over" class="layer clip" data-start="0" data-duration="{END}" data-track-index="1" data-track-kind="graphics" style="z-index:2">
        <div id="p1" class="pill" style="font-size:60px">ස්ටේෂන් එකට <b>යටින්?</b></div><div id="p11" class="pill ph" style="font-size:56px">දෙමෝදර රවුමේ <b>ගිහින්ද?</b></div>
        <div id="abA" class="ab ph" style="left:120px;background:#2E8B4E"><b>A</b>ඔව්</div><div id="abB" class="ab ph" style="left:450px;background:#E8453C"><b>B</b>නෑ</div>
        <div id="prog"><i><b></b></i><i><b></b></i><i><b></b></i><i><b></b></i></div><div id="caps"></div></div>
      <audio id="vo" src="voice.wav" data-start="0" data-duration="41.18" data-track-index="9" data-volume="1"></audio>
      <audio id="music" src="assets/music.mp3" data-start="0" data-duration="{END}" data-track-index="8" data-volume="1"></audio>
'''
D = {'pop': (.5, .3), 'whoosh-short': (.57, .22), 'error': (.4, .2), 'impact-bass-1': (1.2, .3), 'impact-bass-2': (1.0, .25), 'chime': (1.2, .22), 'sparkle': (1.2, .22), 'ping': (.8, .25), 'click-soft': (.37, .4)}
fx = [(.3, 'whoosh-short'), (2.5, 'whoosh-short'), (3.5, 'impact-bass-2'), (4.5, 'pop'), (5.5, 'whoosh-short'), (5.8, 'pop'), (6.05, 'pop'), (6.3, 'pop'), (6.9, 'impact-bass-2'), (9.05, 'whoosh-short'), (10.7, 'pop'), (12.2, 'whoosh-short'), (13.0, 'pop'), (15.9, 'ping'), (16.9, 'error'), (17.7, 'whoosh-short'), (18.9, 'chime'), (20.45, 'whoosh-short'), (22.9, 'impact-bass-1'), (24.2, 'whoosh-short'), (26.0, 'whoosh-short'), (28.8, 'whoosh-short'), (30.1, 'whoosh-short'), (31.8, 'whoosh-short'), (32.2, 'sparkle'), (33.8, 'whoosh-short'), (34.1, 'ping'), (37.25, 'whoosh-short'), (39.42, 'click-soft'), (40.38, 'click-soft'), (41.15, 'whoosh-short')]
for i, (t, n) in enumerate(fx):
    d, v = D[n]
    ms = ' data-media-start="0.58"' if n == 'error' else ''
    root += f'      <audio id="fx{i}" src="assets/sfx/{n}.mp3" data-start="{t}"{ms} data-duration="{d}" data-track-index="{10 + i % 4}" data-volume="{v}"></audio>\n'
root += '    </div>\n'
cap = src[src.index('      const cues = []; let g = [];'):src.index('      tl.set({}, {}, END);')].replace('46.3', '41.2')
cap = cap.replace('      const box = $("#caps");', '''      // a lone last word takes the word before it along, so no one-word caption flashes by
      for (let i = 1; i < cues.length; i++) if (cues[i].length === 1 && !opens(cues[i][0]) && cues[i - 1].length > 2) cues[i].unshift(cues[i - 1].pop());
      const box = $("#caps");''')
assert 'unshift' in cap
js = open('scenes.js', encoding='utf-8').read().replace('/*CAPTIONS*/', cap)
open('index.html', 'w', encoding='utf-8').write(head + root + '    <script>\n' + js + '\n    </script>\n  </body>\n</html>\n')
