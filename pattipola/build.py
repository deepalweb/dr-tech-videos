# rail01's head CSS + this video's scenes -> index.html (run: python -X utf8 build.py)
import math, re
src = open('../rail01/index.html', encoding='utf-8').read()
END, VO = '39.06', '39.0'
head = re.sub(r'<!-- Vishwalokaya.*?-->', '<!-- Vishwalokaya · video 21: Pattipola, the highest station. Style: Vishwa Denuma cartoon. Built by build.py -->', src[:src.index('    <div id="root"')])
T = lambda id, x, y, w, txt, bg='#FFC93C', fg='#22252C', fs=46, h=84: f'<g transform="translate({x} {y})"><g id="{id}" class="ph"><rect width="{w}" height="{h}" rx="20" fill="{bg}" class="k"/><text x="{w/2}" y="{h*.69}" text-anchor="middle" font-size="{fs}" fill="{fg}">{txt}</text></g></g>'
X = lambda id, x, y, s=1: f'<g transform="translate({x} {y}) scale({s})"><g id="{id}" class="ph"><path d="M-70 -70 L70 70 M70 -70 L-70 70" stroke="#22252C" stroke-width="38" stroke-linecap="round"/><path d="M-70 -70 L70 70 M70 -70 L-70 70" stroke="#E8453C" stroke-width="24" stroke-linecap="round"/></g></g>'
Q = lambda id, x, y, r=90, bg='#E8453C', fg='#FFFDF7': f'<g transform="translate({x} {y})"><g id="{id}" class="ph"><circle r="{r}" fill="{bg}" class="k"/><text y="{r * .48}" text-anchor="middle" class="num" font-size="{r * 1.4}" fill="{fg}">?</text></g></g>'
RED, HILL, HILL2, HILL3, GRASS, TEA, ROCK = '#E8453C', '#6DBA5E', '#9FD38C', '#B9DDB0', '#8CCB6E', '#3E8E4A', '#8C7A56'


def train(p):  # steam train, origin = bottom centre, about 440 wide at scale 1; smoke puffs <p>s0..2 sit on the chimney
    s = '<rect class="k" x="-220" y="-130" width="200" height="100" rx="12" fill="#3D8BD9"/>'
    s += ''.join(f'<rect x="{x}" y="-112" width="40" height="38" rx="6" fill="#FFFDF7" class="ks"/>' for x in (-200, -146, -92))
    s += '<rect x="-220" y="-62" width="200" height="12" fill="#FFC93C"/>'
    s += '<rect class="k" x="-10" y="-160" width="80" height="130" rx="8" fill="#B5323A"/><rect x="6" y="-142" width="48" height="40" rx="6" fill="#FFFDF7" class="ks"/>'
    s += '<rect class="k" x="64" y="-112" width="150" height="82" rx="30" fill="#E8453C"/><rect x="64" y="-62" width="150" height="12" fill="#FFC93C"/>'
    s += '<rect class="k" x="160" y="-160" width="30" height="52" fill="#22252C"/><path class="k" fill="#22252C" d="M150 -164 H200 V-150 H150Z"/>'
    s += '<path class="k" fill="#9AA0A8" d="M214 -30 L244 -30 L214 -70Z"/>'
    s += ''.join(f'<circle cx="{x}" cy="-18" r="{r}" fill="#22252C" class="ks"/><circle cx="{x}" cy="-18" r="7" fill="#FFC93C"/>' for x, r in ((-180, 20), (-60, 20), (30, 22), (110, 26), (180, 22)))
    s += ''.join(f'<g transform="translate(175 -175)"><circle id="{p}s{i}" r="22" fill="#FFFDF7" class="ks" opacity="0"/></g>' for i in range(3))
    return s


BOARD = lambda x, y, w, big, small: (f'<path d="M{x + 30} {y} V{y + 170} M{x + w - 30} {y} V{y + 170}" stroke="#22252C" stroke-width="12"/>'
                                     f'<rect class="k" x="{x}" y="{y}" width="{w}" height="120" rx="10" fill="#FFC93C"/>'
                                     f'<text x="{x + w / 2}" y="{y + 66}" text-anchor="middle" font-size="58">{big}</text>'
                                     f'<text x="{x + w / 2}" y="{y + 104}" text-anchor="middle" font-size="30" class="num">{small}</text>')
STATION = lambda x, base, w=360: (f'<rect class="k" x="{x}" y="{base - 170}" width="{w}" height="170" fill="#FFF3DC"/>'
                                  f'<path class="k" fill="#B5532E" d="M{x - 30} {base - 170} L{x + 40} {base - 240} H{x + w - 40} L{x + w + 30} {base - 170}Z"/>'
                                  + ''.join(f'<rect x="{x + d}" y="{base - 130}" width="56" height="60" rx="6" fill="#BFE3F5" class="ks"/>' for d in (30, w - 86))
                                  + f'<rect class="k" x="{x + w / 2 - 40}" y="{base - 110}" width="80" height="110" fill="#6B4A2E"/>')
# zig-zag track up the big hill (s1); the JS moves the train along the same points
ZZ = [(150, 1000), (860, 975), (430, 875), (880, 775), (520, 685), (820, 600), (700, 520)]
zzd = 'M' + ' L'.join(f'{x} {y}' for x, y in ZZ)
CRYST = ''.join(f'<g transform="translate({x} {y})"><g id="fr{i}" class="ph"><path d="M-16 0 H16 M0 -16 V16 M-11 -11 L11 11 M11 -11 L-11 11" stroke="#FFFDF7" stroke-width="6" stroke-linecap="round"/></g></g>'
                for i, (x, y) in enumerate(((150, 960), (260, 1000), (380, 950), (500, 1010), (620, 960), (740, 1000), (860, 950), (960, 990), (200, 900), (440, 905), (690, 905), (900, 895))))
STARS = ''.join(f'<circle cx="{x}" cy="{y}" r="5" fill="#FFF3B0"/>' for x, y in ((140, 520), (300, 470), (420, 600), (690, 470), (860, 560), (980, 460), (560, 540), (220, 650)))
# side profile for s4: station shelf, climb to the summit, then down into the tunnel
PROF = 'M-40 1100 V860 L330 800 H600 L820 640 L1120 820 V1100Z'
sc = f'''
<g id="s1"><path id="hb1" class="k" fill="{HILL3}" d="M520 1000 L860 470 L1140 760 V1000Z"/>
  <g id="hl2"><path class="k" fill="{HILL2}" d="M-60 1000 L180 560 L470 1000Z"/></g>
  <path class="k" fill="{HILL}" d="M150 1000 C300 880 520 520 720 500 C900 520 1000 640 1120 700 V1000Z"/>
  <rect class="k" x="-40" y="1000" width="1160" height="110" fill="{HILL}"/>
  {"".join(f'<path d="M{x} {y} q14 -16 28 0 q14 -16 28 0" fill="none" stroke="{TEA}" stroke-width="7" stroke-linecap="round"/>' for x, y in ((330, 940), (620, 830), (930, 880), (700, 720), (560, 930)))}
  <path d="{zzd}" fill="none" stroke="#6B4A2E" stroke-width="18" stroke-linejoin="round" stroke-dasharray="6 16" opacity=".35"/>
  <path id="trk1" d="{zzd}" fill="none" stroke="#6B4A2E" stroke-width="14" stroke-linejoin="round" stroke-linecap="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/>
  <g transform="translate(700 450)"><g id="gl1" class="ph"><circle r="120" fill="#FFC93C" opacity=".4"/></g></g>
  <g id="tr1"><g id="tr1r"><g transform="scale(.34)">{train("a")}</g></g></g>
  {Q("q1a", 420, 760, 70)}{Q("q1", 700, 370)}{T("en1", 120, 480, 270, "අන්තිමට!", "#22252C", "#FFC93C", 52, 92)}</g>
<g id="s2" class="ph"><path class="k" fill="{HILL2}" d="M-60 860 L240 560 L560 860Z"/><path class="k" fill="{HILL3}" d="M380 860 L700 600 L1140 860Z"/>
  <rect class="k" x="-20" y="900" width="1120" height="200" fill="#C9C2B4"/><path d="M-20 990 H1100" stroke="#6B4A2E" stroke-width="10"/>
  {STATION(330, 900)}
  <g id="bd2">{BOARD(80, 640, 380, "පට්ටිපොළ", "PATTIPOLA")}</g>
  <g id="tr2"><g id="tr2r"><g transform="scale(.62)">{train("b")}</g></g></g>
  {T("yr2", 120, 460, 260, "1893", "#22252C", "#FFC93C", 72, 110)}
  <g id="gg2" class="ph"><rect class="k" x="850" y="440" width="90" height="560" rx="20" fill="#FFFDF7"/>
    <rect id="gf2" x="862" y="452" width="66" height="536" rx="14" fill="#2E8B4E"/>
    <path d="M820 1000 q20 -16 40 0 t40 0 t40 0 t40 0" fill="none" stroke="#3D8BD9" stroke-width="10" stroke-linecap="round"/></g>
  {T("m2", 560, 560, 270, "මීටර් 1,897", "#2E8B4E", "#FFFDF7", 48, 90)}
  <g transform="translate(180 510) scale(.75)"><g id="md2" class="ph"><circle r="78" fill="#FFC93C" class="k"/><circle r="56" fill="none" stroke="#22252C" stroke-width="6"/><text y="24" text-anchor="middle" class="num" font-size="70">1</text>
    <path class="k" fill="{RED}" d="M-50 64 L-74 150 L-40 130 L-20 160 L0 72Z"/><path class="k" fill="{RED}" d="M50 64 L74 150 L40 130 L20 160 L0 72Z"/></g></g>
  {T("hi2", 300, 440, 420, "ලංකාවේ උසම!", RED, "#FFFDF7", 52, 92)}</g>
<g id="s3" class="ph"><rect id="nt3" class="ph" x="-120" y="-300" width="1320" height="1400" fill="#1E2A4A"/><g id="st3" class="ph">{STARS}<g transform="translate(860 520)"><circle r="56" fill="#FFF3B0" class="k"/><circle cx="26" cy="-16" r="48" fill="#1E2A4A"/></g></g>
  <path class="k" fill="{GRASS}" d="M-40 1100 V900 Q300 860 600 885 T1120 880 V1100Z"/>
  {"".join(f'<path d="M{x} 900 q8 -30 2 -50 M{x + 12} 900 q4 -26 14 -42" fill="none" stroke="{TEA}" stroke-width="6" stroke-linecap="round"/>' for x in (120, 330, 560, 790, 980))}
  {CRYST}
  <rect class="k" x="470" y="430" width="140" height="500" rx="70" fill="#FFFDF7"/><circle class="k" cx="540" cy="930" r="90" fill="#FFFDF7"/>
  <rect id="tm3" x="515" y="500" width="50" height="420" rx="25" fill="{RED}"/><circle cx="540" cy="930" r="64" fill="{RED}"/>
  {"".join(f'<path d="M612 {y} H650" stroke="#22252C" stroke-width="7"/>' for y in range(520, 900, 60))}
  {Q("q3", 820, 600, 90)}{T("hp3", 100, 450, 420, "හෝර්ටන් තැන්න", "#FFFDF7", fs=42, h=84)}
  {T("dg3", 700, 720, 240, "5°C", "#3D8BD9", "#FFFDF7", 80, 120)}{T("fe3", 120, 560, 290, "පෙබරවාරි", RED, "#FFFDF7", 48, 88)}{T("ic3", 660, 470, 330, "❄ අයිස් පිනි", "#FFFDF7", fs=48, h=88)}</g>
<g id="s4" class="ph"><path class="k" fill="{HILL}" d="{PROF}"/>
  <path d="M-40 852 L330 792 H600 L820 632 L1120 812" fill="none" stroke="#6B4A2E" stroke-width="14" stroke-linejoin="round"/>
  {STATION(360, 800, 210)}
  <path class="k" fill="#22252C" d="M960 735 V690 Q1010 640 1060 690 V770Z"/>
  <g transform="translate(200 600)"><g id="st4">{BOARD(-170, 0, 340, "පට්ටිපොළ", "STATION")}</g></g>
  {Q("q4", 440, 620, 70)}{T("no4", 140, 470, 200, "නෑ!", RED, "#FFFDF7", 72, 110)}
  {X("x4", 465, 700, .8)}{T("hs4", 120, 470, 430, "ස්ටේෂන් = උසම?", "#22252C", "#FFC93C", 46, 90)}
  <g transform="translate(820 632)"><g id="sm4" class="ph"><circle r="150" fill="#FFC93C" opacity=".35"/><path d="M0 0 V-200" stroke="#22252C" stroke-width="10"/>
    <rect class="k" x="-130" y="-330" width="260" height="140" rx="12" fill="#FFFDF7"/><text y="-270" text-anchor="middle" font-size="52">සමිට්</text><text y="-215" text-anchor="middle" class="num" font-size="40">1,898 m</text></g></g>
  <g id="tr4"><g id="tr4r"><g transform="scale(.42)">{train("c")}</g></g></g>
  <g id="mist4" class="ph">{"".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="34" fill="#FFFDF7" opacity=".75"/>' for x, y, rx in ((900, 700, 120), (1040, 660, 140), (980, 760, 160), (820, 760, 110)))}</g>
  {T("ok4", 120, 470, 470, "ඇත්තම උසම ✓", "#2E8B4E", "#FFFDF7", 54, 96)}</g>
'''
PINE = lambda x, b, s: (f'<g transform="translate({x} {b}) scale({s})"><rect x="-10" y="-40" width="20" height="40" fill="#6B4A2E" class="ks"/>'
    f'<path class="k" fill="#2F6B3A" d="M-70 -40 L0 -130 L70 -40Z M-56 -100 L0 -180 L56 -100Z M-40 -150 L0 -220 L40 -150Z"/></g>')
PINES = ''.join(PINE(x + k * 540, b, sc) for k in range(3) for x, b, sc in ((90, 1640, .9), (360, 1900, 1.1)))
TEAROWS = ''.join(f'<path d="M{x} {1350 + r * 120} q20 -26 40 0 q20 -26 40 0 q20 -26 40 0" fill="none" stroke="{TEA}" stroke-width="10" stroke-linecap="round"/>' for r in range(5) for x in range(10 + (r % 2) * 100, 1500, 200))
root = f'''    <div id="root" data-composition-id="main" data-start="0" data-duration="{END}" data-width="1080" data-height="1920">
      <div id="world" class="layer clip" data-start="0" data-duration="{END}" data-track-index="0" data-track-kind="graphics"><svg width="1080" height="1920" style="position:absolute;inset:0" data-layout-allow-overlap data-layout-allow-overflow>
        <defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#BFE3F5"/><stop offset="1" stop-color="#EAF6FC"/></linearGradient></defs>
        <rect width="1080" height="1920" fill="url(#sky)"/><g id="clouds"></g>
        <g id="cam">{sc}</g>
        <rect x="-5" y="1086" width="1090" height="214" fill="#B9DDB0" class="k"/><rect x="-5" y="1290" width="1090" height="640" fill="{HILL}" class="k"/><g id="tea">{TEAROWS}</g><g id="pines">{PINES}</g>
      </svg></div>
      <div id="over" class="layer clip" data-start="0" data-duration="{END}" data-track-index="1" data-track-kind="graphics" style="z-index:2">
        <div id="p1" class="pill" style="font-size:66px">ලංකාවේ <b>උසම රහස!</b></div><div id="p11" class="pill ph" style="font-size:52px">පට්ටිපොළ <b>ගිහින්ද?</b></div>
        <div id="abA" class="ab ph" style="left:120px;background:#2E8B4E"><b>A</b>ඔව්</div><div id="abB" class="ab ph" style="left:450px;background:#E8453C"><b>B</b>නෑ</div>
        <div id="prog"><i><b></b></i><i><b></b></i><i><b></b></i></div><div id="caps"></div></div>
      <audio id="vo" src="voice.wav" data-start="0" data-duration="{VO}" data-track-index="9" data-volume="1"></audio>
      <audio id="music" src="assets/music.mp3" data-start="0" data-duration="{END}" data-track-index="8" data-volume="1"></audio>
'''
D = {'pop': (.5, .3), 'whoosh-short': (.57, .22), 'whoosh': (1.0, .3), 'error': (.4, .2), 'impact-bass-1': (1.2, .32), 'impact-bass-2': (1.0, .25), 'chime': (1.2, .22), 'sparkle': (1.2, .22), 'ping': (.8, .25), 'click-soft': (.37, .4), 'riser': (1.5, .18)}
fx = [(0.0, 'whoosh'), (0.69, 'impact-bass-2'), (1.61, 'click-soft'), (1.94, 'click-soft'), (2.27, 'error'), (2.72, 'pop'), (3.45, 'riser'), (6.05, 'ping'), (7.63, 'pop'), (9.71, 'whoosh-short'), (9.97, 'click-soft'), (10.35, 'click-soft'), (10.6, 'pop'), (11.11, 'pop'), (13.44, 'riser'), (15.47, 'pop'), (16.88, 'chime'), (18.89, 'whoosh-short'), (19.12, 'pop'), (20.78, 'whoosh'), (21.54, 'pop'), (22.97, 'pop'), (24.03, 'sparkle'), (24.76, 'pop'), (25.11, 'pop'), (25.81, 'whoosh-short'), (26.23, 'pop'), (28.0, 'impact-bass-2'), (28.54, 'click-soft'), (28.86, 'click-soft'), (29.19, 'click-soft'), (30.85, 'pop'), (31.53, 'error'), (32.79, 'chime'), (33.65, 'sparkle'), (34.46, 'whoosh-short'), (34.7, 'whoosh'), (36.2, 'whoosh-short'), (37.25, 'pop'), (38.18, 'pop'), (38.55, 'whoosh')]
for i, (t, n) in enumerate(fx):
    d, v = D[n]
    ms = ' data-media-start="0.58"' if n == 'error' else ''
    root += f'      <audio id="fx{i}" src="assets/sfx/{n}.mp3" data-start="{t}"{ms} data-duration="{d}" data-track-index="{10 + i % 4}" data-volume="{v}"></audio>\n'
root += '    </div>\n'
cap = src[src.index('      const cues = []; let g = [];'):src.index('      tl.set({}, {}, END);')].replace('46.3', '38.3').replace('tl.', 'TL.')
cap = cap.replace('      const box = $("#caps");', '''      // a lone last word takes the word before it along, so no one-word caption flashes by
      for (let i = 1; i < cues.length; i++) if (cues[i].length === 1 && !opens(cues[i][0]) && cues[i - 1].length > 2) cues[i].unshift(cues[i - 1].pop());
      const box = $("#caps");''')
assert 'unshift' in cap
js = open('scenes.js', encoding='utf-8').read().replace('/*CAPTIONS*/', cap)
open('index.html', 'w', encoding='utf-8').write(head + root + '    <script>\n' + js + '\n    </script>\n  </body>\n</html>\n')
