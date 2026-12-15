# rail01's head CSS and helpers + this video's scenes -> index.html
import re
src=open('../rail01/index.html',encoding='utf-8').read()
END='44.2'
head=src[:src.index('    <div id="root"')]
head=re.sub(r'<!-- Vishwalokaya.*?-->','<!-- Vishwalokaya · video 15: Labugama water to Colombo. Style: Vishwa Denuma cartoon. Built by build.py -->',head)
T=lambda id,x,y,w,txt,bg='#FFC93C',fg='#22252C',fs=46,h=84:f'<g transform="translate({x} {y})"><g id="{id}" class="ph"><rect width="{w}" height="{h}" rx="20" fill="{bg}" class="k"/><text x="{w/2}" y="{h*.69}" text-anchor="middle" font-size="{fs}" fill="{fg}">{txt}</text></g></g>'
X=lambda id,x,y,s=1:f'<g transform="translate({x} {y}) scale({s})"><g id="{id}" class="ph"><path d="M-70 -70 L70 70 M70 -70 L-70 70" stroke="#22252C" stroke-width="38" stroke-linecap="round"/><path d="M-70 -70 L70 70 M70 -70 L-70 70" stroke="#E8453C" stroke-width="24" stroke-linecap="round"/></g></g>'
NUM=lambda id,x,y,fs,txt:f'<text id="{id}" class="num ph" x="{x}" y="{y}" font-size="{fs}" fill="#FFC93C" stroke="#22252C" stroke-width="10" paint-order="stroke">{txt}</text>'
PIPE='M705 676 Q590 708 522 845 Q455 978 330 978 H262'
def land(p):
    return f'''<g id="{p}trees"></g>
      <path class="k" fill="#4FA3D9" d="M740 596 H1100 V720 H740Z"/><path id="{p}wave" d="M760 622 q22 -14 44 0 t44 0 t44 0 t44 0 t44 0 t44 0 t44 0" stroke="#FFFDF7" stroke-width="6" fill="none" stroke-linecap="round"/>
      <path class="k" fill="#7CC36B" d="M-20 1090 V1000 H330 Q470 1000 540 862 Q600 730 700 700 H1100 V1090Z"/>
      <path class="k" fill="#9AA0A8" d="M690 704 L712 566 H752 L768 704Z"/><path d="M704 620 H756 M700 662 H762" stroke="#22252C" stroke-width="4"/>
      <g id="{p}city">
        <rect class="k" x="40" y="830" width="220" height="170" fill="#FFFDF7"/><path class="k" fill="#E8453C" d="M24 830 L60 776 H240 L276 830Z"/>
        <path class="ks" fill="#BFE3F5" d="M62 1000 V926 q21 -30 42 0 V1000Z M129 1000 V926 q21 -30 42 0 V1000Z M196 1000 V926 q21 -30 42 0 V1000Z"/>
        <rect class="k" x="122" y="690" width="56" height="88" fill="#F2C98A"/><path class="k" fill="#E8453C" d="M112 692 L150 640 L188 692Z"/><circle class="ks" cx="150" cy="732" r="18" fill="#FFFDF7"/><path d="M150 732 V720 M150 732 H159" stroke="#22252C" stroke-width="4"/>
      </g>
      <path d="{PIPE}" stroke="#22252C" stroke-width="46" fill="none" stroke-linecap="round"/><path d="{PIPE}" stroke="#C9CED6" stroke-width="34" fill="none" stroke-linecap="round"/>
      <path id="{p}fill" d="{PIPE}" stroke="#4FA3D9" stroke-width="22" fill="none" stroke-linecap="round"/><path id="{p}flow" d="{PIPE}" stroke="#FFFDF7" stroke-width="7" fill="none" stroke-linecap="round" stroke-dasharray="20 34"/>'''
tap='<path class="k" fill="#9AA0A8" d="M-150 -40 H30 Q80 -40 80 10 V60 H20 V30 Q20 20 10 20 H-150Z"/><rect class="k" x="-176" y="-62" width="34" height="104" rx="8" fill="#5B616C"/><rect class="k" x="-58" y="-84" width="26" height="46" fill="#5B616C"/><rect class="k" x="-105" y="-112" width="120" height="32" rx="16" fill="#E8453C"/>'
well='<path class="ks" d="M-84 -80 V-230 M84 -80 V-230" stroke-width="12"/><path class="k" fill="#E8453C" d="M-120 -222 L0 -296 L120 -222Z"/><path class="k" fill="#9AA0A8" d="M-110 -84 H110 V0 H-110Z"/><path d="M-110 -42 H110 M-50 -84 V-42 M30 -84 V-42 M-10 -42 V0 M66 -42 V0 M-76 -42 V0" stroke="#22252C" stroke-width="4"/><ellipse class="k" cx="0" cy="-86" rx="110" ry="20" fill="#4FA3D9"/>'
def card(id,x,title,):
    return f'''<g transform="translate({x} 480)"><g id="{id}" class="ph"><rect width="366" height="400" rx="30" fill="#FFFDF7" class="k"/><rect x="24" y="24" width="318" height="210" fill="#BFE3F5" class="ks"/><path class="ks" fill="#7CC36B" d="M24 170 Q100 70 190 130 T342 100 V234 H24Z"/><path class="ks" fill="#4FA3D9" d="M120 160 H342 V234 H120Z"/><path class="ks" fill="#9AA0A8" d="M84 234 L104 142 H134 L150 234Z"/><text x="183" y="300" text-anchor="middle" font-size="54">{title}</text></g></g>'''
def icon(n):
    return ['<path class="ks" fill="#4FA3D9" d="M0 -30 H56 V34 H0Z"/><path class="ks" fill="#9AA0A8" d="M-40 34 L-24 -44 H2 L16 34Z"/>',
            '<path d="M-50 20 H50" stroke="#22252C" stroke-width="42" stroke-linecap="round"/><path d="M-50 20 H50" stroke="#C9CED6" stroke-width="30" stroke-linecap="round"/><path d="M-34 -24 H34" stroke="#22252C" stroke-width="30" stroke-linecap="round"/><path d="M-34 -24 H34" stroke="#C9CED6" stroke-width="18" stroke-linecap="round"/>',
            '<path class="k" fill="#4FA3D9" d="M0 -56 C-30 -12 -40 4 -40 20 A40 40 0 0 0 40 20 C40 4 30 -12 0 -56Z"/>'][n-1]
bad=lambda n,x:f'<g transform="translate({x} 590)"><g id="bd{n}" class="ph"><rect x="-112" y="-110" width="224" height="250" rx="28" fill="#FFFDF7" class="k"/><g transform="translate(0 34)">{icon(n)}</g><circle cx="-84" cy="-92" r="46" fill="#FFC93C" class="k"/><text x="-84" y="-72" text-anchor="middle" class="num" font-size="54">{n}</text></g></g>'
rain=''.join(f'<path class="rd" d="M{430+i*37%620} {470+(i*83)%120} l-10 44" stroke="#3D8BD9" stroke-width="7" stroke-linecap="round"/>' for i in range(26))
towers=[(90,620,100),(205,700,90),(312,560,96),(424,660,110),(552,600,92),(660,720,110)]
tw=''.join(f'<g class="tw"><rect class="k" x="{x}" y="{y}" width="{w}" height="{1010-y}" fill="{["#3D8BD9","#F2C98A","#E8453C","#4CB86A"][i%4]}"/>'+''.join(f'<rect x="{x+14+c*(w-28)/2}" y="{yy}" width="{(w-40)/2}" height="22" fill="#BFE3F5" stroke="#22252C" stroke-width="3"/>' for yy in range(y+22,980,46) for c in (0,1))+'</g>' for i,(x,y,w) in enumerate(towers))
sc=f'''
<g id="s1"><g id="zoom1">{land("a")}{T("t40",330,560,220,"40 km",fs=56)}
  <g transform="translate(330 790)"><g id="pump" class="ph"><rect class="k" x="-70" y="-50" width="140" height="90" rx="16" fill="#E8453C"/><circle class="k" r="34" cx="0" cy="-6" fill="#FFFDF7"/><path d="M0 -34 V22 M-28 -6 H28" stroke="#22252C" stroke-width="8"/><rect class="k" x="-50" y="38" width="100" height="20" fill="#5B616C"/><rect class="k" x="-20" y="-84" width="40" height="34" fill="#9AA0A8"/></g></g>{X("xp",330,780)}
</g></g>
<g id="s2" class="ph"><path class="k" fill="#7CC36B" d="M-20 1090 V1030 Q540 1000 1100 1030 V1090Z"/><g transform="translate(470 1046) scale(1.35)">{well}</g>
  <clipPath id="undr"><rect x="300" y="750" width="340" height="190"/></clipPath><g clip-path="url(#undr)"><g id="rope"><path d="M470 400 V750" stroke="#22252C" stroke-width="7"/><path class="k" fill="#B58A52" d="M434 750 H506 L494 820 H446Z"/></g></g><g id="wm"></g><g id="br"></g>{T("tb",120,380,400,"1886ට කලින්")}</g>
<g id="s3" class="ph">{bad(1,235)}{bad(2,500)}{bad(3,765)}
  <g transform="translate(130 800)"><g id="mys" class="ph"><rect width="430" height="240" rx="28" fill="#E8453C" class="k"/><text x="215" y="180" text-anchor="middle" class="num" font-size="190" fill="#FFC93C" stroke="#22252C" stroke-width="9" paint-order="stroke">?</text></g></g><g id="dn3"></g></g>
<g id="s4" class="ph"><path class="k" fill="#5E9C6A" d="M-20 1000 Q160 760 420 800 T1100 640 V1090 H-20Z"/><g id="tr4"></g>
  <clipPath id="basin"><path d="M372 560 H1100 V760 Q900 800 800 900 Q700 1000 372 1000Z"/></clipPath>
  <path fill="#B58A52" d="M372 1000 Q700 1000 800 900 Q900 800 1100 760 V1090 H372Z" class="k"/>
  <g clip-path="url(#basin)"><g id="lvl"><rect x="360" y="720" width="760" height="420" fill="#4FA3D9"/><path d="M360 720 H1120" stroke="#FFFDF7" stroke-width="8"/></g></g>
  <path class="k" fill="#7CC36B" d="M-20 1090 V1000 H1100 V1090Z"/>
  <g id="dam"><path class="k" fill="#9AA0A8" d="M230 1004 L316 640 H384 L412 1004Z"/><path d="M300 710 H390 M282 780 H396 M266 850 H402 M250 920 H407 M340 640 V710 M330 780 V850 M352 710 V780 M352 850 V920 M316 920 V1000" stroke="#22252C" stroke-width="4"/></g>
  <g id="rc"></g><g id="rain" class="ph">{rain}</g>{NUM("n82",120,540,180,"1882")}{T("tl",560,870,230,"ලබුගම")}</g>
<g id="s5" class="ph"><path class="k" fill="#7CC36B" d="M-20 1090 V1010 H1100 V1090Z"/><g id="tr5"></g>
  <g id="laid"></g><g id="drag"><path d="M330 900 Q420 880 470 930" stroke="#B58A52" stroke-width="10" fill="none"/><path d="M480 950 H790" stroke="#22252C" stroke-width="86"/><path d="M480 950 H790" stroke="#C9CED6" stroke-width="74"/><ellipse class="k" cx="480" cy="950" rx="22" ry="40" fill="#5B616C"/></g><g id="ele"></g>
  <g transform="translate(120 400)"><g id="sg5" class="ph"><path class="k" fill="#FFC93C" d="M0 60 L60 0 H380 V120 H60Z"/><text x="215" y="80" text-anchor="middle" font-size="54">කොළඹට</text></g></g></g>
<g id="s6" class="ph">{land("b")}{T("th",600,430,230,"උසයි ↑",fs=52)}{T("tlo",70,540,260,"පහළයි ↓","#3D8BD9","#FFFDF7",52)}
  <g transform="translate(440 640) rotate(-60)"><g id="garr" class="ph"><path class="k" fill="#FFC93C" d="M-130 20 V-20 H0 V-50 L-0 -50 V-20" opacity="0"/><path class="k" fill="#FFC93C" d="M120 -24 H-50 V-56 L-130 0 L-50 56 V24 H120Z"/></g></g></g>
<g id="s7" class="ph"><path class="k" fill="#7CC36B" d="M-20 1090 V1030 H1100 V1090Z"/><g transform="translate(360 700) scale(1.25)">{tap}</g><g id="strm" class="ph"><path d="M422 780 V940" stroke="#22252C" stroke-width="52"/><path d="M422 776 V944" stroke="#4FA3D9" stroke-width="40"/><path id="strmf" d="M422 780 V940" stroke="#FFFDF7" stroke-width="8" stroke-dasharray="22 26"/></g><g id="pot7"></g><g id="wm7"></g>{NUM("n86",120,530,180,"1886")}</g>
<g id="s8" class="ph">{tw}<path class="k" fill="#7CC36B" d="M-20 1090 V1008 H1100 V1090Z"/><path d="M-20 1052 H1100" stroke="#22252C" stroke-width="46"/><path d="M-20 1052 H1100" stroke="#4FA3D9" stroke-width="32"/><path id="f8" d="M1100 1052 H-20" stroke="#FFFDF7" stroke-width="8" stroke-dasharray="24 34" stroke-linecap="round"/><text x="120" y="530" class="num" font-size="180" fill="#FFC93C" stroke="#22252C" stroke-width="10" paint-order="stroke" id="cnt">140</text><text id="yr" x="520" y="526" font-size="70">අවුරුදු</text></g>
<g id="s9" class="ph">{card("c1",110,"ලබුගම")}{card("c2",510,"කලටුවාව")}{T("e1",138,800,310,"ඉංග්‍රීසි ✓","#2E8B4E","#FFFDF7",46,80)}{T("e2",538,800,310,"ඉංග්‍රීසි ✗","#E8453C","#FFFDF7",46,80)}{T("ind",190,950,620,"නිදහසෙන් පස්සේ!",fs=54,h=100)}<g id="xk9"></g></g>
<g id="s10" class="ph"><path class="k" fill="#7CC36B" d="M-20 1090 V1060 Q540 1030 1100 1060 V1090Z"/><g transform="translate(290 850) scale(.8)"><g id="i1" class="ph">{tap}<path class="ks" fill="#4FA3D9" d="M50 78 C30 108 26 118 26 128 A24 24 0 0 0 74 128 C74 118 70 108 50 78Z"/></g></g><g transform="translate(565 1040) scale(.85)"><g id="i2" class="ph">{well}</g></g><g id="dn"></g></g>
'''
P=[(f'p1','<div id="p1" class="pill">පොම්ප <b>නැතුව?</b></div>')]
root=f'''    <div id="root" data-composition-id="main" data-start="0" data-duration="{END}" data-width="1080" data-height="1920">
      <div id="world" class="layer clip" data-start="0" data-duration="{END}" data-track-index="0" data-track-kind="graphics"><svg width="1080" height="1920" style="position:absolute;inset:0" data-layout-allow-overlap data-layout-allow-overflow>
        <defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#BFE3F5"/><stop offset="1" stop-color="#EAF6FC"/></linearGradient></defs>
        <rect width="1080" height="1920" fill="url(#sky)"/><g id="clouds"></g><path d="M0 860 Q180 760 360 840 T720 820 T1080 800 V1100 H0Z" fill="#A9D9A0" stroke="#22252C" stroke-width="5" opacity=".7"/>
        <g id="cam">{sc}</g>
        <rect x="-5" y="1086" width="1090" height="214" fill="#6BB35C" class="k"/><rect x="-5" y="1290" width="1090" height="640" fill="#B58A52" class="k"/>
        <g fill="#D9B98A" stroke="#22252C" stroke-width="5"><ellipse cx="160" cy="1370" rx="34" ry="20"/><ellipse cx="820" cy="1350" rx="26" ry="16"/><ellipse cx="460" cy="1650" rx="40" ry="24"/><ellipse cx="930" cy="1740" rx="34" ry="20"/><ellipse cx="180" cy="1790" rx="28" ry="17"/></g>
        <path d="M-20 1500 H1100" stroke="#22252C" stroke-width="96"/><path d="M-20 1500 H1100" stroke="#C9CED6" stroke-width="84"/><path d="M-20 1500 H1100" stroke="#4FA3D9" stroke-width="54"/><path id="under" d="M1100 1500 H-20" stroke="#FFFDF7" stroke-width="10" stroke-dasharray="40 60" stroke-linecap="round"/>
      </svg></div>
      <div id="over" class="layer clip" data-start="0" data-duration="{END}" data-track-index="1" data-track-kind="graphics" style="z-index:2">
        {P[0][1]}<div id="p10" class="pill ph" style="font-size:58px">නළ වතුරද, <b>ළිං වතුරද?</b></div>
        <div id="abA" class="ab ph" style="left:120px;background:#2E8B4E"><b>A</b>නළ</div><div id="abB" class="ab ph" style="left:450px;background:#E8453C"><b>B</b>ළිං</div>
        <div id="prog"><i><b></b></i><i><b></b></i><i><b></b></i><i><b></b></i></div><div id="caps"></div></div>
      <audio id="vo" src="voice.wav" data-start="0" data-duration="43.32" data-track-index="9" data-volume="1"></audio>
      <audio id="music" src="assets/music.mp3" data-start="0" data-duration="{END}" data-track-index="8" data-volume="1"></audio>
'''
D={'pop':(.5,.3),'whoosh-short':(.57,.22),'error':(.4,.2),'impact-bass-1':(1.2,.3),'impact-bass-2':(1.0,.25),'chime':(1.2,.22),'sparkle':(1.2,.22),'ping':(.8,.25),'click-soft':(.37,.4)}
fx=[(0.45,'whoosh-short'),(2.75,'pop'),(3.2,'error'),(4.82,'whoosh-short'),(7.1,'whoosh-short'),(7.45,'pop'),(7.75,'pop'),(8.05,'pop'),(8.62,'impact-bass-2'),(11.45,'whoosh-short'),(12.15,'pop'),(14.7,'impact-bass-1'),(18.15,'whoosh-short'),(18.95,'click-soft'),(19.25,'click-soft'),(19.55,'click-soft'),(22.5,'whoosh-short'),(23.2,'pop'),(24.25,'pop'),(26.9,'sparkle'),(27.48,'whoosh-short'),(29.35,'chime'),(30.85,'whoosh-short'),(32.9,'pop'),(34.9,'whoosh-short'),(36.1,'error'),(37.19,'impact-bass-1'),(38.8,'whoosh-short'),(41.23,'click-soft'),(42.31,'click-soft'),(43.4,'whoosh-short')]
for i,(t,n) in enumerate(fx):
    d,v=D[n]; ms=' data-media-start="0.58"' if n=='error' else ''
    root+=f'      <audio id="fx{i}" src="assets/sfx/{n}.mp3" data-start="{t}"{ms} data-duration="{d}" data-track-index="{10+i%4}" data-volume="{v}"></audio>\n'
root+='    </div>\n'
cap=src[src.index('      const cues = []; let g = [];'):src.index('      tl.set({}, {}, END);')].replace('46.3','43.45')
cap=cap.replace("      const box = $(\"#caps\");","""      // a lone last word takes the word before it along, so no one-word caption flashes by
      for (let i = 1; i < cues.length; i++) if (cues[i].length === 1 && !opens(cues[i][0]) && cues[i - 1].length > 2) cues[i].unshift(cues[i - 1].pop());
      window.CUES = cues.map(c => c.map(w => w[0]).join(" "));
      const box = $("#caps");""")
assert 'unshift' in cap
js=open('scenes.js',encoding='utf-8').read().replace('/*CAPTIONS*/',cap)
open('index.html','w',encoding='utf-8').write(head+root+'    <script>\n'+js+'\n    </script>\n  </body>\n</html>\n')
