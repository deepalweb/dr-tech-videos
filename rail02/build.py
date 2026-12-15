# rail01's head CSS + this video's scenes -> index.html (run: python -X utf8 build.py)
import math, re
src = open('../rail01/index.html', encoding='utf-8').read()
STARTS = re.search(r'const STARTS = \[(.*?)\]', open('starts.js', encoding='utf-8').read()).group(1)
ST = [0] + [float(x) for x in STARTS.split(',')]
VO = '40.23'; END = '40.3'
head = re.sub(r'<!-- Vishwalokaya.*?-->', '<!-- Vishwalokaya · video 22: Kadugannawa part 2, the Lion Mouth tunnel. Style: Vishwa Denuma cartoon. Built by build.py -->', src[:src.index('    <div id="root"')])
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
ROCK2 = '#6E5E40'
WORKER = lambda id, pk, x, y, flip: (f'<g transform="translate({x} {y}) scale({-1 if flip else 1} 1)"><g id="{id}" class="ph">'
    f'<circle class="k" cx="0" cy="-120" r="26" fill="#F2C9A0"/><path class="k" d="M-28 -136 Q0 -170 28 -136Z" fill="#FFC93C"/>'
    f'<rect class="k" x="-22" y="-92" width="44" height="62" rx="12" fill="#3D8BD9"/><path d="M-12 -30 V0 M12 -30 V0" stroke="#22252C" stroke-width="12" stroke-linecap="round"/>'
    f'<g transform="translate(18 -76)"><g id="{pk}"><path d="M0 0 L50 -50" stroke="#6B4A2E" stroke-width="10" stroke-linecap="round"/><path class="k" d="M28 -78 Q60 -60 74 -22 Q56 -52 28 -78Z" fill="#9AA0A8"/></g></g></g></g>')
TUN = 'M150 760 C330 760 380 620 540 700 C700 780 750 680 930 680'
TL_, TR_ = 'M150 760 C330 760 380 620 540 700', 'M930 680 C750 680 700 780 540 700'
MANE = 'M' + ' L'.join(f'{540 + (390 if i % 2 == 0 else 320) * math.cos(math.pi * (.95 + i / 16)):.0f} {760 + (390 if i % 2 == 0 else 320) * math.sin(math.pi * (.95 + i / 16)):.0f}' for i in range(19)) + 'Z'
YEARS = ''.join(T(f"yy{i}", 400, 450, 250, str(1863 + i), "#22252C", "#FFC93C", 72, 110) for i in range(4))
sc = f'''
<g id="s1"><path class="k" fill="{HILL3}" d="M-60 1000 L200 640 L470 1000Z"/>
  <rect class="k" x="-40" y="1000" width="1160" height="110" fill="{HILL}"/>
  <g id="rk1"><path class="k" fill="{ROCK}" d="M520 1000 C540 760 660 560 830 540 C990 530 1100 640 1140 700 V1000Z"/>
    <path d="M700 640 Q800 610 900 650 M640 760 Q760 730 880 770 M980 700 Q1040 720 1100 760" fill="none" stroke="{ROCK2}" stroke-width="8" stroke-linecap="round"/>
    <path class="k" fill="{ROCK2}" d="M600 870 Q700 760 820 860 L830 820 Q700 700 590 830Z"/>
    <path class="k" fill="#22252C" d="M620 1000 V920 Q700 830 790 920 V1000Z"/>
    <g transform="translate(705 935)"><g id="gl1" class="ph"><circle r="110" fill="#FFC93C" opacity=".35"/></g></g></g>
  <path d="M-40 990 H700" stroke="#6B4A2E" stroke-width="12"/>
  <g id="tr1"><g id="tr1r"><g transform="scale(.5)">{train("a")}</g></g></g>
  {Q("q1", 705, 740, 80)}{Q("q1b", 705, 700, 90)}
  <g id="bd1" class="ph">{BOARD(100, 600, 380, "කඩුගන්නාව", "KADUGANNAWA")}</g>
  {T("gk1", 480, 560, 420, "ගල් කන්දක්!", RED, "#FFFDF7", 54, 96)}{T("en1", 120, 470, 270, "අන්තිමට!", "#22252C", "#FFC93C", 52, 92)}</g>
<g id="s2" class="ph"><rect class="k" x="40" y="430" width="1000" height="560" rx="40" fill="#CFE8C0"/>
  <ellipse class="k" cx="540" cy="710" rx="400" ry="230" fill="{ROCK}"/>
  {"".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{ROCK2}" opacity=".6"/>' for x, y, r in ((330, 600, 30), (700, 590, 40), (450, 830, 26), (780, 820, 34), (600, 640, 18), (260, 770, 22)))}
  <path id="gd2" d="{TUN}" fill="none" stroke="#FFFDF7" stroke-width="10" stroke-dasharray="4 14" stroke-linecap="round" pathLength="1"/>
  <path id="tnL" d="{TL_}" fill="none" stroke="#22252C" stroke-width="34" stroke-linecap="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/>
  <path id="tnR" d="{TR_}" fill="none" stroke="#22252C" stroke-width="34" stroke-linecap="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/>
  <path id="hl2" d="{TUN}" fill="none" stroke="#FFC93C" stroke-width="14" stroke-linecap="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/>
  <rect id="dk2" class="ph" x="40" y="430" width="1000" height="560" rx="40" fill="#1E2A4A" opacity=".55"/>
  <g id="lmL" class="ph"><circle cx="400" cy="690" r="46" fill="#FFC93C" opacity=".5"/></g><g id="lmR" class="ph"><circle cx="690" cy="740" r="46" fill="#FFC93C" opacity=".5"/></g>
  {WORKER("wkL", "pkL", 120, 760, False)}{WORKER("wkR", "pkR", 960, 680, True)}
  <g id="arL" class="ph"><path class="k" fill="{RED}" d="M170 860 H270 V830 L330 880 L270 930 V900 H170Z"/></g>
  <g id="arR" class="ph"><path class="k" fill="{RED}" d="M910 580 H810 V550 L750 600 L810 650 V620 H910Z"/></g>
  {T("cmL", 70, 900, 200, "කොළඹ", "#FFFDF7", fs=44, h=80)}{T("cmR", 820, 450, 180, "නුවර", "#FFFDF7", fs=44, h=80)}
  {T("bn2", 380, 450, 230, "වංගු 2", RED, "#FFFDF7", 52, 92)}
  {Q("q2", 540, 600, 80)}{YEARS}
  <g transform="translate(540 700)"><g id="sp2" class="ph"><path class="k" fill="#FFC93C" d="M0 -90 L22 -22 L90 0 L22 22 L0 90 L-22 22 L-90 0 L-22 -22Z"/></g></g>
  {T("yr2", 120, 450, 260, "1863", "#22252C", "#FFC93C", 72, 110)}{T("ok2", 390, 440, 300, "1866 ✓", "#2E8B4E", "#FFFDF7", 64, 104)}
  {T("m2", 380, 860, 320, "මීටර් 334", "#2E8B4E", "#FFFDF7", 56, 96)}
  <g transform="translate(200 520) scale(.75)"><g id="md2" class="ph"><circle r="78" fill="#FFC93C" class="k"/><circle r="56" fill="none" stroke="#22252C" stroke-width="6"/><text y="24" text-anchor="middle" class="num" font-size="70">2</text>
    <path class="k" fill="{RED}" d="M-50 64 L-74 150 L-40 130 L-20 160 L0 72Z"/><path class="k" fill="{RED}" d="M50 64 L74 150 L40 130 L20 160 L0 72Z"/></g></g>
  {T("lg2", 380, 440, 520, "ලංකාවේ දෙවෙනි දිගම!", RED, "#FFFDF7", 48, 90)}</g>
<g id="s3" class="ph"><g id="mn3" class="ph"><path class="k" fill="#E89B3C" d="{MANE}"/></g>
  <path class="k" fill="{ROCK}" d="M200 1100 V800 C200 560 360 450 540 450 C720 450 880 560 880 800 V1100Z"/>
  <path d="M280 640 Q330 600 380 640 M700 600 Q760 580 800 630" fill="none" stroke="{ROCK2}" stroke-width="8" stroke-linecap="round"/>
  <path class="k" fill="{ROCK2}" d="M330 880 Q540 640 750 880 L760 830 Q540 580 320 830Z"/>
  <path class="k" fill="#22252C" d="M360 1100 V930 Q540 700 720 930 V1100Z"/>
  <g id="fg3" class="ph"><path class="k" fill="#FFFDF7" d="M430 850 L460 930 L490 830Z M590 830 L620 930 L650 850Z"/></g>
  <g id="ey3" class="ph"><circle class="k" cx="440" cy="610" r="34" fill="#FFFDF7"/><circle cx="446" cy="614" r="15" fill="#22252C"/>
    <circle class="k" cx="640" cy="610" r="34" fill="#FFFDF7"/><circle cx="634" cy="614" r="15" fill="#22252C"/>
    <g id="lids3"><rect x="400" y="572" width="80" height="78" fill="{ROCK}"/><rect x="600" y="572" width="80" height="78" fill="{ROCK}"/></g></g>
  <g id="ns3" class="ph"><path class="k" fill="#6B4A2E" d="M505 680 H575 L540 725Z"/></g>
  <path d="M-40 1090 H700" stroke="#6B4A2E" stroke-width="12"/>
  <g id="tr3"><g transform="scale(.62)">{train("b")}</g></g>
  {Q("q3", 860, 450, 80)}
  <g id="ar3" class="ph"><path class="k" fill="{RED}" d="M880 600 L800 690 L830 690 L830 760 L870 760 L870 690 L900 690Z" transform="rotate(-50 850 680)"/></g>
  {T("kd3", 100, 330, 500, "කඩුගන්නාව පැත්ත", "#FFFDF7", fs=42, h=84)}
  {T("mg3", 80, 330, 460, "මොරගල්ල උමඟ", "#22252C", "#FFC93C", 46, 92)}{T("sk3", 570, 326, 320, "සිංහ කට!", RED, "#FFFDF7", 60, 100)}</g>
'''
PINE = lambda x, b, s: (f'<g transform="translate({x} {b}) scale({s})"><rect x="-10" y="-40" width="20" height="40" fill="#6B4A2E" class="ks"/>'
    f'<path class="k" fill="#2F6B3A" d="M-70 -40 L0 -130 L70 -40Z M-56 -100 L0 -180 L56 -100Z M-40 -150 L0 -220 L40 -150Z"/></g>')
PINES = ''.join(PINE(x + k * 540, b, sc) for k in range(3) for x, b, sc in ((90, 1640, .9), (360, 1900, 1.1)))
TEAROWS = ''.join(f'<path d="M{x} {1350 + r * 120} q20 -26 40 0 q20 -26 40 0 q20 -26 40 0" fill="none" stroke="{TEA}" stroke-width="10" stroke-linecap="round"/>' for r in range(5) for x in range(10 + (r % 2) * 100, 1500, 200))
import json
wf = open('assets/words.js', encoding='utf-8').read(); WD = json.loads(wf[wf.index('['):wf.rindex(']') + 1])
for seq, rep in ((['එක්දහස්', 'අටසිය', 'හැටතුනේදී'], '1863දී'), (['එක්දහස්', 'අටසිය', 'හැටහයේදී'], '1866දී'), (['තුන්සිය', 'තිස්හතරක්'], '334ක්')):
    for i in range(len(WD)):
        if [w[0] for w in WD[i:i + len(seq)]] == seq: WD[i:i + len(seq)] = [[rep, WD[i][1], WD[i + len(seq) - 1][2]]]; break
open('assets/words.js', 'w', encoding='utf-8').write('window.WORDS=' + json.dumps(WD, ensure_ascii=False) + ';\n')
root = f'''    <div id="root" data-composition-id="main" data-start="0" data-duration="{END}" data-width="1080" data-height="1920">
      <div id="world" class="layer clip" data-start="0" data-duration="{END}" data-track-index="0" data-track-kind="graphics"><svg width="1080" height="1920" style="position:absolute;inset:0" data-layout-allow-overlap data-layout-allow-overflow>
        <defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#BFE3F5"/><stop offset="1" stop-color="#EAF6FC"/></linearGradient></defs>
        <rect width="1080" height="1920" fill="url(#sky)"/><g id="clouds"></g>
        <g id="cam">{sc}</g>
        <rect x="-5" y="1086" width="1090" height="214" fill="#B9DDB0" class="k"/><rect x="-5" y="1290" width="1090" height="640" fill="{HILL}" class="k"/><g id="tea">{TEAROWS}</g><g id="pines">{PINES}</g>
      </svg></div>
      <div id="over" class="layer clip" data-start="0" data-duration="{END}" data-track-index="1" data-track-kind="graphics" style="z-index:2">
        <div id="p1" class="pill" style="font-size:62px">කඩුගන්නාව · <b>Part 2</b></div><div id="p11" class="pill ph" style="font-size:56px">සිංහ කට <b>ගිහින්ද?</b></div>
        <div id="abA" class="ab ph" style="left:60px;top:480px;background:#2E8B4E"><b>A</b>ඔව්</div><div id="abB" class="ab ph" style="left:690px;top:480px;background:#E8453C"><b>B</b>නෑ</div>
        <div id="prog"><i><b></b></i><i><b></b></i><i><b></b></i></div><div id="caps"></div></div>
      <audio id="vo" src="voice.wav" data-start="0" data-duration="{VO}" data-track-index="9" data-volume="1"></audio>
      <audio id="music" src="assets/music.mp3" data-start="0" data-duration="{END}" data-track-index="8" data-volume="1"></audio>
'''
D = {'pop': (.5, .3), 'whoosh-short': (.57, .22), 'whoosh': (1.0, .3), 'error': (.4, .2), 'impact-bass-1': (1.2, .32), 'impact-bass-2': (1.0, .25), 'chime': (1.2, .22), 'sparkle': (1.2, .22), 'ping': (.8, .25), 'click-soft': (.37, .4), 'riser': (1.5, .18)}
fx = sorted([(0.0, 'whoosh'), (.5, 'pop'), (ST[1] - .1, 'impact-bass-2'), (ST[1] + .5, 'pop'), (1.0, 'whoosh-short'), (ST[1] + 2.0, 'impact-bass-1'), (ST[2], 'riser'), (ST[2] + .5, 'pop'),
      (ST[3] - .1, 'whoosh'), (ST[3] + .3, 'impact-bass-1'), (ST[3] + .7, 'pop'), (ST[3] + 1.0, 'pop'), (ST[4], 'click-soft'), (ST[4] + .3, 'pop'),
      (ST[5], 'whoosh-short'), (ST[5] + .8, 'pop'), (ST[6], 'riser'), (ST[6] + .4, 'pop'), (ST[7], 'click-soft'), (ST[7] + .45, 'click-soft'), (ST[7] + .9, 'click-soft'), (ST[7] + 1.35, 'click-soft'),
      (ST[8] + .3, 'sparkle'), (ST[8] + .7, 'impact-bass-2'), (ST[9], 'whoosh-short'), (ST[9] + .5, 'pop'), (ST[10], 'chime'), (ST[10] + .5, 'pop'),
      (ST[11] - .1, 'whoosh'), (ST[11] + .3, 'pop'), (ST[12] + .1, 'pop'), (ST[12] + .4, 'pop'), (ST[13], 'riser'), (ST[13] + .55, 'impact-bass-1'),
      (ST[14], 'pop'), (ST[14] + .8, 'impact-bass-2'), (ST[15] + .1, 'whoosh'), (ST[16], 'pop'), (ST[17], 'pop'), (float(END) - .5, 'whoosh')])
fx = [(round(t, 2), n) for t, n in fx]
for i, (t, n) in enumerate(fx):
    d, v = D[n]
    ms = ' data-media-start="0.58"' if n == 'error' else ''
    root += f'      <audio id="fx{i}" src="assets/sfx/{n}.mp3" data-start="{t}"{ms} data-duration="{d}" data-track-index="{10 + i % 4}" data-volume="{v}"></audio>\n'
root += '    </div>\n'
cap = src[src.index('      const cues = []; let g = [];'):src.index('      tl.set({}, {}, END);')].replace('46.3', str(round(float(END) - .7, 2))).replace('tl.', 'TL.')
cap = cap.replace('      const box = $("#caps");', '''      // a lone last word takes the word before it along, so no one-word caption flashes by
      for (let i = 1; i < cues.length; i++) if (cues[i].length === 1 && !opens(cues[i][0]) && cues[i - 1].length > 2) cues[i].unshift(cues[i - 1].pop());
      const box = $("#caps");''')
assert 'unshift' in cap
js = open('scenes.js', encoding='utf-8').read().replace('__END__', END).replace('__STARTS__', STARTS).replace('/*CAPTIONS*/', cap)
open('index.html', 'w', encoding='utf-8').write(head + root + '    <script>\n' + js + '\n    </script>\n  </body>\n</html>\n')
