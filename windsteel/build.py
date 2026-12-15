# rail01's head CSS + this video's scenes -> index.html (run: python -X utf8 build.py)
import re
src = open('../rail01/index.html', encoding='utf-8').read()
END, VO = '39.3', '38.51'
head = re.sub(r'<!-- Vishwalokaya.*?-->', '<!-- Vishwalokaya · video 17: wind-powered steel at Samanalawewa. Style: Vishwa Denuma cartoon. Built by build.py -->', src[:src.index('    <div id="root"')])
T = lambda id, x, y, w, txt, bg='#FFC93C', fg='#22252C', fs=46, h=84: f'<g transform="translate({x} {y})"><g id="{id}" class="ph"><rect width="{w}" height="{h}" rx="20" fill="{bg}" class="k"/><text x="{w/2}" y="{h*.69}" text-anchor="middle" font-size="{fs}" fill="{fg}">{txt}</text></g></g>'
X = lambda id, x, y, s=1: f'<g transform="translate({x} {y}) scale({s})"><g id="{id}" class="ph"><path d="M-70 -70 L70 70 M70 -70 L-70 70" stroke="#22252C" stroke-width="38" stroke-linecap="round"/><path d="M-70 -70 L70 70 M70 -70 L-70 70" stroke="#E8453C" stroke-width="24" stroke-linecap="round"/></g></g>'
NUM = lambda id, x, y, fs, txt: f'<text id="{id}" class="num ph" x="{x}" y="{y}" font-size="{fs}" fill="#FFC93C" stroke="#22252C" stroke-width="10" paint-order="stroke">{txt}</text>'
BULB = '<circle r="62" fill="#FFC93C" class="k"/><rect x="-26" y="54" width="52" height="40" rx="8" fill="#9AA0A8" class="k"/><path d="M0 -84 V-112 M-74 -40 L-100 -52 M74 -40 L100 -52 M-60 -68 L-80 -88 M60 -68 L80 -88" stroke="#22252C" stroke-width="8" stroke-linecap="round"/>'
FL = lambda x, y, s: f'<g transform="translate({x} {y}) scale({s})"><g class="fl"><path class="ks" fill="#F2792B" d="M0 0 C-44 -4 -50 -50 -20 -82 C-16 -60 0 -66 4 -118 C44 -78 56 -10 0 0Z"/><path fill="#FFC93C" d="M0 -6 C-22 -10 -22 -34 -6 -50 C-2 -38 8 -44 10 -66 C28 -42 26 -10 0 -6Z"/></g></g>'
STEEL = '<ellipse rx="190" ry="96" fill="#FFC93C" opacity=".55"/><path class="k" fill="#C9D3DE" d="M-140 14 L-104 -46 H140 L108 14Z"/><path class="k" fill="#9AA7B5" d="M-140 14 H108 V56 H-140Z"/><path class="k" fill="#7F8C9A" d="M108 14 L140 -46 V-4 L108 56Z"/><path d="M-84 -26 H40 M-96 -8 H-40" stroke="#FFFDF7" stroke-width="10" stroke-linecap="round"/>'


def mini(id, x, y, s, fire=True, cls='ph'):  # one furnace seen from the front: clay box, row of pipes, open top
    f = f'<g id="{id}f">{FL(-38, -112, .75)}{FL(38, -112, .75)}{FL(0, -108, 1)}</g>' if fire else ''
    pipes = ''.join(f'<circle cx="{px}" cy="-30" r="13" fill="#22252C"/><circle cx="{px}" cy="-30" r="7" fill="#F2792B"/>' for px in (-54, -18, 18, 54))
    return f'<g transform="translate({x} {y}) scale({s})"><g id="{id}" class="{cls}">{f}<path class="k" fill="#C9774A" d="M-92 4 L-82 -120 H82 L92 4Z"/><path d="M-84 -92 H84 M-60 -70 h34 M14 -66 h40" stroke="#8A4B2B" stroke-width="7" stroke-linecap="round"/>{pipes}</g></g>'


def wind(id, ds, w=13, col='#3D8BD9', cls=''):
    return f'<g class="{cls}" id="{id}">' + ''.join(f'<path class="{id}" d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-dasharray="120 70"/>' for d in ds) + '</g>'


COALS = ''.join(FL(x, 1640, .95 + (x // 90 % 3) * .16) for x in range(20, 1080, 90)) + ''.join(f'<circle cx="{x}" cy="1640" r="30" fill="{"#B5532E" if i % 3 == 0 else "#3A3F4A"}" class="ks"/>' for i, x in enumerate(range(-10, 1100, 54)))
ROCKS = [(x + (26 if r % 2 else 0), 985 - r * 44) for r in range(5) for x in range(478, 700 - (26 if r % 2 else 0), 52)]


def cut(p, loaded):  # big cutaway: front wall on the left with a pipe through it, the hill behind, open top
    cls = '' if loaded else ' class="ph"'
    rocks = ''.join(f'<g id="{p}r{i}"{cls}><circle cx="{x}" cy="{y}" r="27" fill="{"#B5532E" if i % 3 == 0 else "#3A3F4A"}" stroke="#22252C" stroke-width="5"/><path d="M{x-12} {y-8} q8 -10 18 -6" stroke="#FFFDF7" stroke-width="4" opacity=".45" fill="none"/></g>' for i, (x, y) in enumerate(ROCKS))
    fires = ''.join(FL(x, y, s) for x, y, s in ((500, 830, 1.1), (660, 830, 1.15), (580, 836, 1.55)))
    return f'''<path class="k" fill="#B58A52" d="M724 1090 V600 Q860 560 1100 470 V1090Z"/><path class="k" fill="#7CC36B" d="M724 634 V598 Q860 556 1100 466 V512 Q880 600 724 634Z"/>
      <rect x="420" y="600" width="310" height="420" fill="#5A3A2A"/><g id="{p}hot" class="ph"><rect x="420" y="640" width="310" height="380" fill="#F2792B" opacity=".75"/></g>
      <g id="{p}fire" class="ph">{fires}</g>{rocks}
      <path class="k" fill="#C9774A" d="M716 1020 V604 H762 V1020Z"/><path class="k" fill="#C9774A" d="M360 1020 L372 600 H438 V1020Z"/><path class="k" fill="#C9774A" d="M350 1014 H770 V1056 H350Z"/><path d="M382 660 h40 M378 730 h30 M392 790 h36" stroke="#8A4B2B" stroke-width="7" stroke-linecap="round"/>
      <path class="k" fill="#E8B07A" d="M236 846 L486 894 V944 L236 936Z"/><path class="ks" fill="#3A3F4A" d="M236 864 L486 906 V930 L236 918Z"/>
      <path class="k" fill="#7CC36B" d="M-20 1090 V1060 Q300 1044 1100 1056 V1090Z"/>'''


def icon(n):
    return [f'<path class="ks" fill="#7CC36B" d="M-84 60 Q-10 40 30 -30 Q50 -50 84 -50 V60Z"/><g transform="translate(6 24) scale(.5)"><path class="k" fill="#C9774A" d="M-70 0 V-100 H70 V0Z"/></g>{FL(6, -26, .5)}',
            '<circle cx="-40" cy="6" r="32" fill="#B5532E" class="ks"/><circle cx="34" cy="12" r="30" fill="#3A3F4A" class="ks"/><circle cx="-4" cy="-34" r="26" fill="#3A3F4A" class="ks"/>',
            '<path d="M-84 -34 H34 q34 0 30 -30 q-8 -22 -30 -10 M-84 2 H62 M-84 38 H14 q30 2 26 26 q-10 18 -26 6" fill="none" stroke="#3D8BD9" stroke-width="13" stroke-linecap="round"/>'][n - 1]


bad = lambda n, x: f'<g transform="translate({x} 590)"><g id="bd{n}" class="ph"><rect x="-112" y="-110" width="224" height="250" rx="28" fill="#FFFDF7" class="k"/><g transform="translate(0 34)">{icon(n)}</g><circle cx="-84" cy="-92" r="46" fill="#FFC93C" class="k"/><text x="-84" y="-72" text-anchor="middle" class="num" font-size="54">{n}</text></g></g>'
HILL = 'M-20 1090 V1030 Q240 1010 400 900 Q560 790 700 690 Q850 600 1100 640 V1090Z'
sc = f'''
<g id="s1"><g id="zoom1"><path class="k" fill="#7CC36B" d="M-20 1090 V960 Q260 930 520 850 T1100 740 V1090Z"/><path d="M80 1030 h70 M420 1010 h70 M700 1030 h80 M240 1060 h60" stroke="#5E9C6A" stroke-width="8" stroke-linecap="round"/><g id="tr1"></g>
  {mini("fa", 160, 990, 1.35, cls="")}{mini("fb", 420, 960, 1.35, cls="")}{mini("fc", 680, 930, 1.35, cls="")}
  {wind("w1", ["M-40 620 Q200 560 420 610 T1120 540", "M-40 700 Q220 640 440 690 T1120 600", "M-40 530 Q260 480 520 520 T1120 450"])}<g id="sm1"></g></g>
  <g transform="translate(470 560) scale(1.25)"><g id="st1" class="ph">{STEEL}</g></g>{T("ts1", 350, 660, 250, "වානේ!", "#E8453C", "#FFFDF7", 64, 108)}</g>
<g id="s2" class="ph"><path class="k" fill="#7CC36B" d="M-20 1090 V1040 Q540 1010 1100 1040 V1090Z"/><rect class="k" x="420" y="430" width="520" height="470" rx="20" fill="#FFFDF7"/><path d="M520 900 L490 1050 M840 900 L870 1050" stroke="#22252C" stroke-width="14" stroke-linecap="round"/>
  {mini("f2", 740, 850, 1.35, cls="")}{wind("w2", ["M450 560 H640", "M450 640 H620", "M450 720 H610"])}{X("x2", 690, 660, 1.5)}{T("no2", 470, 470, 220, "බෑ!", "#E8453C", "#FFFDF7", 64, 110)}<g id="sci2"></g></g>
<g id="s3" class="ph">{bad(1, 235)}{bad(2, 500)}{bad(3, 765)}<g transform="translate(130 800)"><g id="mys" class="ph"><rect width="430" height="240" rx="28" fill="#3D8BD9" class="k"/><g transform="translate(130 124) scale(.95)">{BULB}</g><text x="310" y="178" text-anchor="middle" class="num" font-size="170" fill="#FFC93C" stroke="#22252C" stroke-width="9" paint-order="stroke">?</text></g></g><g id="dn3"></g></g>
<g id="s4" class="ph"><g id="zoom4"><path class="k" fill="#7CC36B" d="{HILL}"/><path d="M820 760 h80 M620 930 h90 M860 900 h70 M440 1020 h80" stroke="#5E9C6A" stroke-width="8" stroke-linecap="round"/><g id="tr4"></g>
  <g id="ter4" class="ph"><path class="k" fill="#B58A52" d="M236 1010 H420 V900 Q330 960 236 990Z"/><path class="k" fill="#B58A52" d="M424 884 H610 V760 Q520 820 424 872Z"/><path class="k" fill="#B58A52" d="M620 746 H806 V640 Q700 690 620 736Z"/></g>
  {mini("f4a", 328, 1006, .92)}{mini("f4b", 516, 880, .92)}{mini("f4c", 712, 742, .92)}
  {wind("w4", ["M-40 560 Q300 540 560 520 T1120 420", "M-40 660 Q240 650 420 620 T700 520", "M-40 760 Q180 750 320 730 T520 640", "M-40 860 Q100 850 220 840"], 14, cls="ph")}</g>{T("tg4", 500, 380, 420, "සමනලවැව", fs=58, h=100)}{T("wd4", 110, 420, 270, "හුළඟ →", "#3D8BD9", "#FFFDF7", 54, 92)}</g>
<g id="s5" class="ph">{cut("a", False)}<g id="sm5"></g>{T("or5", 130, 420, 200, "යපස්", "#B5532E", "#FFFDF7", 54, 92)}{T("ch5", 130, 540, 230, "අඟුරු", "#3A3F4A", "#FFFDF7", 54, 92)}</g>
<g id="s6" class="ph"><g id="zoom6">{cut("b", True)}{wind("w6", ["M-40 640 Q220 620 400 540 T760 500 T1120 360", "M-40 550 Q220 530 400 460 T760 420 T1120 280", "M-40 730 Q160 720 320 620 Q420 560 560 556 T1120 420"], 15, cls="ph")}
  <g id="in6" class="ph"><path class="in6" d="M60 890 H240 L486 916 Q560 920 590 860" fill="none" stroke="#FFFDF7" stroke-width="26" stroke-linecap="round" stroke-dasharray="46 40"/><path class="in6" d="M60 890 H240 L486 916 Q560 920 590 860" fill="none" stroke="#3D8BD9" stroke-width="15" stroke-linecap="round" stroke-dasharray="46 40"/></g></g>
  {T("wd6", 110, 400, 350, "මෝසම් →", "#3D8BD9", "#FFFDF7", 54, 92)}{T("pi6", 90, 880, 190, "නළය", fs=52, h=88)}{NUM("c6", 124, 470, 100, "1400°C")}</g>
<g id="s7" class="ph"><path class="k" fill="#7CC36B" d="M-20 1090 V1040 Q540 1010 1100 1040 V1090Z"/><g id="en7"></g><text id="q7" class="num ph" x="640" y="880" text-anchor="middle" font-size="430" fill="#FFC93C" stroke="#22252C" stroke-width="14" paint-order="stroke">?</text></g>
<g id="s8" class="ph"><g id="zoom8"><path class="k" fill="#7CC36B" d="M-20 1090 V960 Q300 900 560 900 T1100 840 V1090Z"/><g id="tr8"></g>{mini("f8a", 470, 990, 1.45, fire=True)}{mini("f8b", 780, 970, 1.45, fire=True)}
  {wind("w8", ["M-40 620 Q200 560 420 610 T1120 540", "M-40 700 Q220 640 440 690 T1120 620", "M-40 530 Q260 480 520 520 T1120 450"], cls="ph")}<g id="arch8"></g></g>{T("tg8", 340, 400, 540, "පුරාවිද්‍යාඥයෝ", fs=52, h=96)}<g transform="translate(590 560) scale(1.3)"><g id="st8" class="ph">{STEEL}</g></g>{T("ok8", 445, 670, 290, "වානේ! ✓", "#2E8B4E", "#FFFDF7", 60, 104)}</g>
<g id="s9" class="ph"><rect x="-20" y="900" width="1120" height="190" fill="#C58B55" class="k"/><g transform="translate(480 660)"><g id="mag"><path class="k" fill="#FFFDF7" d="M0 -230 Q-170 -270 -350 -230 V250 Q-170 210 0 250 Q170 210 350 250 V-230 Q170 -270 0 -230Z"/><path d="M0 -230 V250" stroke="#22252C" stroke-width="6"/>
  <text x="-175" y="-140" text-anchor="middle" font-size="76" class="num" fill="#E8453C">Nature</text><text x="-175" y="-64" text-anchor="middle" font-size="60" class="num">1996</text><path id="ln9" d="M-310 0 H-50 M-310 50 H-50 M-310 100 H-50 M-310 150 H-130" stroke="#9AA0A8" stroke-width="14" stroke-linecap="round"/>
  {mini("f9", 176, 130, 1.25, cls="")}{wind("w9", ["M40 -130 Q160 -170 320 -120", "M40 -180 Q160 -220 320 -170"], 10)}<path d="M50 190 H300" stroke="#9AA0A8" stroke-width="14" stroke-linecap="round"/></g></g></g>
<g id="s10" class="ph"><path class="k" fill="#7CC36B" d="M-20 1090 V1060 Q540 1030 1100 1060 V1090Z"/>{mini("f10", 330, 1050, 1.3, cls="")}{wind("w10", ["M-40 760 Q200 720 420 750 T1120 700", "M-40 690 Q200 650 420 680 T1120 620"])}<g id="dn"></g></g>
'''
sc = sc.replace('V1090Z', 'V1300Z')  # ground reaches below the caption band when the camera zooms
root = f'''    <div id="root" data-composition-id="main" data-start="0" data-duration="{END}" data-width="1080" data-height="1920">
      <div id="world" class="layer clip" data-start="0" data-duration="{END}" data-track-index="0" data-track-kind="graphics"><svg width="1080" height="1920" style="position:absolute;inset:0" data-layout-allow-overlap data-layout-allow-overflow>
        <defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#BFE3F5"/><stop offset="1" stop-color="#EAF6FC"/></linearGradient></defs>
        <rect width="1080" height="1920" fill="url(#sky)"/><g id="clouds"></g><path d="M0 860 Q180 760 360 840 T720 820 T1080 800 V1100 H0Z" fill="#A9D9A0" stroke="#22252C" stroke-width="5" opacity=".7"/>
        <g id="cam">{sc}</g>
        <rect x="-5" y="1086" width="1090" height="214" fill="#6BB35C" class="k"/><rect x="-5" y="1290" width="1090" height="640" fill="#B58A52" class="k"/>
        <g fill="#D9B98A" stroke="#22252C" stroke-width="5"><ellipse cx="160" cy="1360" rx="34" ry="20"/><ellipse cx="820" cy="1350" rx="26" ry="16"/><ellipse cx="460" cy="1750" rx="40" ry="24"/><ellipse cx="930" cy="1780" rx="34" ry="20"/></g>
        <path d="M-20 1440 H1100 V1660 H-20Z" fill="#5A3A2A" class="k"/>{COALS}
      </svg></div>
      <div id="over" class="layer clip" data-start="0" data-duration="{END}" data-track-index="1" data-track-kind="graphics" style="z-index:2">
        <div id="p1" class="pill" style="font-size:66px">හුළඟෙන් <b>වානේ?</b></div><div id="p11" class="pill ph" style="font-size:56px">ඔයා <b>දැනගෙන හිටියද?</b></div>
        <div id="abA" class="ab ph" style="left:120px;background:#2E8B4E"><b>A</b>ඔව්</div><div id="abB" class="ab ph" style="left:450px;background:#E8453C"><b>B</b>නෑ</div>
        <div id="prog"><i><b></b></i><i><b></b></i><i><b></b></i><i><b></b></i></div><div id="caps"></div></div>
      <audio id="vo" src="voice.wav" data-start="0" data-duration="{VO}" data-track-index="9" data-volume="1"></audio>
      <audio id="music" src="assets/music.mp3" data-start="0" data-duration="{END}" data-track-index="8" data-volume="1"></audio>
'''
D = {'pop': (.5, .3), 'whoosh-short': (.57, .22), 'error': (.4, .2), 'impact-bass-1': (1.2, .3), 'impact-bass-2': (1.0, .25), 'chime': (1.2, .22), 'sparkle': (1.2, .22), 'ping': (.8, .25), 'click-soft': (.37, .4)}
fx = [(.2, 'whoosh-short'), (2.7, 'impact-bass-2'), (2.95, 'sparkle'), (3.8, 'whoosh-short'), (4.8, 'error'), (6.55, 'whoosh-short'), (6.8, 'pop'), (7.05, 'pop'), (7.3, 'pop'), (8.0, 'impact-bass-2'), (10.2, 'whoosh-short'), (11.0, 'pop'), (12.35, 'whoosh-short'), (13.36, 'pop'), (13.56, 'pop'), (13.76, 'pop'), (14.45, 'whoosh-short'), (15.35, 'pop'), (15.95, 'pop'), (16.9, 'impact-bass-2'), (17.95, 'whoosh-short'), (18.7, 'whoosh-short'), (20.8, 'whoosh-short'), (21.3, 'ping'), (22.75, 'impact-bass-1'), (24.27, 'whoosh-short'), (26.4, 'whoosh-short'), (27.45, 'pop'), (27.85, 'pop'), (29.5, 'whoosh-short'), (30.55, 'impact-bass-2'), (30.75, 'chime'), (31.66, 'whoosh-short'), (32.6, 'ping'), (34.58, 'whoosh-short'), (36.45, 'click-soft'), (37.52, 'click-soft'), (38.2, 'whoosh-short')]
for i, (t, n) in enumerate(fx):
    d, v = D[n]
    ms = ' data-media-start="0.58"' if n == 'error' else ''
    root += f'      <audio id="fx{i}" src="assets/sfx/{n}.mp3" data-start="{t}"{ms} data-duration="{d}" data-track-index="{10 + i % 4}" data-volume="{v}"></audio>\n'
root += '    </div>\n'
cap = src[src.index('      const cues = []; let g = [];'):src.index('      tl.set({}, {}, END);')].replace('46.3', '38.3')
cap = cap.replace('      const box = $("#caps");', '''      // a lone last word takes the word before it along, so no one-word caption flashes by
      for (let i = 1; i < cues.length; i++) if (cues[i].length === 1 && !opens(cues[i][0]) && cues[i - 1].length > 2) cues[i].unshift(cues[i - 1].pop());
      const box = $("#caps");''')
assert 'unshift' in cap
js = open('scenes.js', encoding='utf-8').read().replace('/*CAPTIONS*/', cap)
open('index.html', 'w', encoding='utf-8').write(head + root + '    <script>\n' + js + '\n    </script>\n  </body>\n</html>\n')
