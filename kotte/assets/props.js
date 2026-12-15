// Animals and objects drawn in SVG, same flat cartoon look as rig.js (6 px #22252C outline, flat colours, one flat shade).
//   const e = Props.make(svgGroup, 'elephant', {x, y, s, flip, col});   (x, y) = where it stands on the ground (fish/phone/coin: centre)
//   Props.walk(tl, e, t, dur, toX)   Props.swing(tl, e, 'tail', 25, t, dur, period)   Props.pose(tl, e, {trunk:-40}, t)
//   Props.spin(tl, e, 'w1', turns, t, dur)   Props.flicker(tl, e, 'flame', t, dur)   Props.blink(tl, e, t)
// Joints rotate in degrees (positive = clockwise); every joint also has <name>S (scale) and <name>Y (vertical scale).
// Animals face screen-right; flip:true faces left.  Kinds: Props.KINDS.  e.screen = the laptop/phone screen group to draw on.
(function () {
  const NS = 'http://www.w3.org/2000/svg', INK = '#22252C';
  const el = (tag, at, p) => { const e = document.createElementNS(NS, tag); for (const k in at) e.setAttribute(k, at[k]); if (p) p.appendChild(e); return e; };
  const ks = { stroke: INK, 'stroke-width': 6, 'stroke-linejoin': 'round', 'stroke-linecap': 'round' };
  const P = (p, d, fill, x) => el('path', Object.assign({ d, fill }, ks, x || {}), p);
  const C = (p, cx, cy, r, fill, x) => el('circle', Object.assign({ cx, cy, r, fill }, ks, x || {}), p);
  const E = (p, cx, cy, rx, ry, fill, x) => el('ellipse', Object.assign({ cx, cy, rx, ry, fill }, ks, x || {}), p);
  const R = (p, x, y, w, h, rx, fill, xx) => el('rect', Object.assign({ x, y, width: w, height: h, rx, fill }, ks, xx || {}), p);
  const L = (p, d, col, w, x) => el('path', Object.assign({ d, stroke: col, 'stroke-width': w, fill: 'none', 'stroke-linecap': 'round', 'stroke-linejoin': 'round' }, x || {}), p);
  const tube = (p, d, col, w) => { L(p, d, INK, w + 12); L(p, d, col, w); };          // outlined thick stroke (legs, tails, trunks)
  const blob = (p, cs, col) => { for (const [x, y, r] of cs) C(p, x, y, r, INK, { 'stroke-width': 12 }); for (const [x, y, r] of cs) el('circle', { cx: x, cy: y, r, fill: col }, p); };
  const eye = (p, x, y, r, pup) => { const g = el('g', {}, p); C(g, x, y, r, '#fff', { 'stroke-width': 4 }); C(g, x + r * .2, y + r * .1, r * (pup || .55), INK, { stroke: 'none' }); C(g, x + r * .35, y - r * .2, r * .2, '#fff', { stroke: 'none' }); return g; };
  const shade = (hex, f) => { const n = parseInt(hex.slice(1), 16), c = [n >> 16, (n >> 8) & 255, n & 255].map(v => Math.round(f > 0 ? v + (255 - v) * f : v * (1 + f)));
    return '#' + c.map(v => v.toString(16).padStart(2, '0')).join(''); };

  function puppet(parent, o) {
    const shadowEl = o.shadow === false ? null : el('ellipse', { rx: 1, ry: 1, fill: '#000', opacity: .14 }, parent);
    const root = el('g', {}, parent), J = {}, base = {}, a = { x: 0, y: 0, bob: 0, s: 1, rot: 0 }, blinkers = [];
    const pp = { o, a, J, root, blinkers, shadowW: 0, legs: null, legAmp: 18 };
    pp.joint = (n, p, x, y) => { base[n] = [x, y]; a[n] = 0; a[n + 'S'] = 1; a[n + 'Y'] = 1; return (J[n] = el('g', {}, p)); };
    a.eye = 1;
    pp.apply = () => {
      root.setAttribute('transform', `translate(${o.x + a.x} ${o.y + a.y + a.bob}) rotate(${a.rot}) scale(${(o.flip ? -1 : 1) * o.s * a.s} ${o.s * a.s})`);
      for (const n in base) J[n].setAttribute('transform', `translate(${base[n][0]} ${base[n][1]}) rotate(${a[n]}) scale(${a[n + 'S']} ${a[n + 'S'] * a[n + 'Y']})`);
      for (const [g, x, y] of blinkers) g.setAttribute('transform', `translate(0 ${y}) scale(1 ${a.eye}) translate(0 ${-y})`);
      if (shadowEl && pp.shadowW) { const k = Math.max(.4, 1 + Math.min(0, a.y) / 300) * o.s * a.s;
        shadowEl.setAttribute('transform', `translate(${o.x + a.x} ${o.y - 2}) scale(${k})`); shadowEl.setAttribute('rx', pp.shadowW); shadowEl.setAttribute('ry', pp.shadowW * .15); }
    };
    return pp;
  }
  const leg = (pp, n, p, x, y, len, w, col, paw) => { const g = pp.joint(n, p, x, y); tube(g, `M0 0 L0 ${len}`, col, w); if (paw) E(g, 3, len + 2, w * .75, w * .45, paw, { 'stroke-width': 5 }); return g; };

  const B = {
    elephant(pp, o) { const c = o.col || '#9AA3AE', d = shade(c, -.16); pp.shadowW = 175; pp.legAmp = 14;
      const r = pp.root, legP = (n, x, col) => { const g = pp.joint(n, r, x, -118);
        P(g, 'M-24 0 L-24 104 Q-24 118 -10 118 L10 118 Q24 118 24 104 L24 0Z', col);
        L(g, 'M-14 111 q4 -7 8 0 M-3 111 q4 -7 8 0 M8 111 q4 -7 8 0', '#F4F1E8', 4); };
      legP('legBL', -95, d); legP('legFL', 80, d); legP('legBR', -60, c); legP('legFR', 116, c);  // all legs tuck behind the belly
      const tail = pp.joint('tail', r, -146, -185); L(tail, 'M0 0 Q-24 30 -16 74', INK, 7); P(tail, 'M-24 70 L-14 92 L-6 72Z', INK);
      E(r, 0, -168, 152, 98, c); el('path', { d: 'M-128 -118 Q0 -52 128 -118 Q0 -84 -128 -118Z', fill: d }, r);
      const head = pp.joint('head', r, 118, -205);
      P(head, 'M95 30 Q124 58 146 48 Q122 42 106 22Z', '#FBF8F0', { 'stroke-width': 5 });
      const tr = pp.joint('trunk', head, 96, 12); tube(tr, 'M0 0 Q26 42 18 92 Q14 120 40 128', c, 30); L(tr, 'M2 34 l12 -3 M10 60 l12 -1 M10 86 l12 1', d, 4);
      C(head, 40, 0, 78, c); E(head, 62, 44, 14, 6, '#7A2E2E', { 'stroke-width': 4 });
      const ear = pp.joint('ear', head, 22, -6); E(ear, -32, 18, 52, 70, c); E(ear, -30, 20, 34, 50, '#D9A3A0', { stroke: 'none' });
      pp.blinkers.push([eye(head, 76, -16, 12), 76, -16]); L(head, 'M62 -38 q14 -8 26 0', INK, 5);
      pp.legs = [['legFL', 'legBR'], ['legFR', 'legBL']]; },
    dog(pp, o) { const c = o.col || '#D9A066', d = shade(c, -.2); pp.shadowW = 86; pp.legAmp = 26;
      const r = pp.root; leg(pp, 'legBL', r, -46, -58, 48, 14, d, d); leg(pp, 'legFL', r, 38, -58, 48, 14, d, d);
      const tail = pp.joint('tail', r, -66, -86); tube(tail, 'M0 0 Q-30 -18 -26 -56', c, 10);
      E(r, 0, -78, 74, 36, c); el('path', { d: 'M-56 -60 Q0 -38 56 -60 Q0 -50 -56 -60Z', fill: d }, r);
      leg(pp, 'legBR', r, -32, -58, 48, 14, c, c); leg(pp, 'legFR', r, 52, -58, 48, 14, c, c);
      P(r, 'M44 -108 Q58 -84 70 -104', 'none', { stroke: '#E8453C', 'stroke-width': 10 });
      const head = pp.joint('head', r, 62, -104); C(head, 18, -14, 36, c);
      E(head, 48, 4, 26, 18, shade(c, .35)); E(head, 72, -4, 9, 7, INK, { 'stroke-width': 3 });
      if (o.tongue !== false) P(head, 'M52 18 Q56 34 64 30 Q66 22 62 16Z', '#E8857A', { 'stroke-width': 4 });
      L(head, 'M46 14 Q56 22 66 13', INK, 4);
      pp.blinkers.push([eye(head, 24, -22, 9, .62), 24, -22]);
      const ear = pp.joint('ear', head, 0, -40); P(ear, 'M0 0 Q-24 10 -20 46 Q-6 52 6 36 Q10 14 0 0Z', shade(c, -.38));
      pp.legs = [['legFL', 'legBR'], ['legFR', 'legBL']]; },
    cat(pp, o) { const c = o.col || '#F0A04B', d = shade(c, -.22); pp.shadowW = 70; pp.legAmp = 24;
      const r = pp.root; leg(pp, 'legBL', r, -38, -46, 40, 11, d, d); leg(pp, 'legFL', r, 34, -46, 40, 11, d, d);
      const tail = pp.joint('tail', r, -56, -70); tube(tail, 'M0 0 Q-36 -8 -30 -48 Q-26 -78 -46 -94', c, 9);
      E(r, 0, -64, 60, 29, c); for (const x of [-24, -4, 16]) L(r, `M${x} -92 q-6 14 0 26`, d, 6);
      leg(pp, 'legBR', r, -26, -46, 40, 11, c, c); leg(pp, 'legFR', r, 46, -46, 40, 11, c, c);
      const head = pp.joint('head', r, 52, -84);
      P(head, 'M-8 -34 L-2 -62 L16 -42Z', c); P(head, 'M18 -44 L36 -62 L40 -32Z', c);
      C(head, 14, -12, 31, c); P(head, 'M34 -4 L42 -4 L38 2Z', '#E8857A', { 'stroke-width': 3 });
      L(head, 'M38 2 q-4 8 -10 6 M38 2 q4 8 10 6', INK, 3); L(head, 'M46 0 L66 -4 M46 6 L66 8 M28 2 L8 -2', INK, 2.5);
      for (const x of [6, 28]) { const g = el('g', {}, head); E(g, x, -16, 7, 9, '#B6D96B', { 'stroke-width': 3 }); E(g, x + 1, -16, 2.2, 7, INK, { stroke: 'none' }); pp.blinkers.push([g, x, -16]); }
      pp.legs = [['legFL', 'legBR'], ['legFR', 'legBL']]; },
    cow(pp, o) { const c = o.col || '#FBFBF5', sp = o.spot || '#3A3D45'; pp.shadowW = 150; pp.legAmp = 12;
      const r = pp.root; leg(pp, 'legBL', r, -80, -96, 86, 22, shade(c, -.12), sp); leg(pp, 'legFL', r, 64, -96, 86, 22, shade(c, -.12), sp);
      const tail = pp.joint('tail', r, -110, -172); L(tail, 'M0 0 Q-16 40 -8 86', INK, 6); P(tail, 'M-16 82 Q-8 104 0 82Z', sp, { 'stroke-width': 4 });
      R(r, -112, -196, 224, 116, 50, c);
      for (const [x, y, rx, ry] of [[-60, -164, 30, 22], [20, -134, 26, 20], [62, -176, 18, 14]]) E(r, x, y, rx, ry, sp, { stroke: 'none' });
      E(r, -30, -78, 24, 14, '#F2B6B0', { 'stroke-width': 4 });
      leg(pp, 'legBR', r, -56, -96, 86, 22, c, sp); leg(pp, 'legFR', r, 88, -96, 86, 22, c, sp);
      const head = pp.joint('head', r, 112, -178);
      for (const sx of [-1, 1]) P(head, `M${28 + sx * 26} -40 Q${28 + sx * 44} -64 ${28 + sx * 34} -72`, 'none', { stroke: '#F1E3C2', 'stroke-width': 9 });
      for (const sx of [-1, 1]) E(head, 28 + sx * 44, -26, 20, 10, c, { 'stroke-width': 5 });
      E(head, 28, 4, 40, 50, c); E(head, 28, 42, 36, 23, '#F2B6B0'); E(head, 16, 42, 5, 7, '#B4706A', { stroke: 'none' }); E(head, 40, 42, 5, 7, '#B4706A', { stroke: 'none' });
      for (const x of [12, 44]) pp.blinkers.push([eye(head, x, -6, 9, .62), x, -6]);
      pp.legs = [['legFL', 'legBR'], ['legFR', 'legBL']]; },
    crow(pp, o) { const c = o.col || '#2A2D35', s = shade(c, .25); pp.shadowW = 36;
      const r = pp.root; L(r, 'M-6 -24 L-8 0 M8 -24 L10 0 M-16 0 L4 0 M2 0 L20 0', '#555B66', 4);
      P(r, 'M-28 -44 L-66 -34 L-62 -54Z', c); E(r, 0, -44, 38, 26, c);
      const head = pp.joint('head', r, 30, -66); C(head, 0, 0, 21, c); P(head, 'M16 -6 L42 2 L16 8Z', '#5A606B', { 'stroke-width': 4 });
      pp.blinkers.push([eye(head, 6, -5, 7, .6), 6, -5]);
      const wing = pp.joint('wing', r, 2, -52); P(wing, 'M0 0 Q-12 -6 -42 6 Q-22 24 8 14Z', s); },
    fish(pp, o) { const c = o.col || '#FF9F43'; pp.shadowW = 0;
      const r = pp.root, tail = pp.joint('tail', r, -44, 0); P(tail, 'M0 0 L-36 -26 L-28 0 L-36 26Z', shade(c, -.15));
      P(r, 'M-10 -28 Q4 -46 22 -28Z', shade(c, -.15)); E(r, 0, 0, 52, 31, c);
      for (const x of [-18, -2]) L(r, `M${x} -24 q8 24 0 48`, shade(c, .35), 5);
      pp.blinkers.push([eye(r, 28, -6, 9, .6), 28, -6]); L(r, 'M42 10 q-6 4 -10 0', INK, 4); },
    // ---- objects ----
    palm(pp, o) { pp.shadowW = 60; const r = pp.root;
      tube(r, 'M0 0 Q-34 -230 40 -430', '#A87B4F', 34); for (let i = 1; i < 9; i++) { const t = i / 9, x = (1 - t) * (1 - t) * 0 + 2 * (1 - t) * t * -34 + t * t * 40, y = 2 * (1 - t) * t * -230 + t * t * -430; L(r, `M${x - 15} ${y} q15 6 30 0`, '#7E5A36', 4); }
      const cr = pp.joint('crown', r, 40, -430);
      for (const ang of [-170, -128, -84, -40, 0, 30, 160, 200]) { const g = el('g', { transform: `rotate(${ang})` }, cr);
        P(g, 'M0 0 Q70 -46 158 6 Q76 -12 0 10Z', '#4CB86A', { 'stroke-width': 5 }); L(g, 'M8 2 Q76 -26 150 4', '#2F8A4A', 4); }
      for (const [x, y] of [[-14, 14], [10, 18], [0, 4]]) C(cr, x, y, 15, '#8A5A2B', { 'stroke-width': 5 }); },
    tree(pp, o) { pp.shadowW = 120; const r = pp.root, g = o.col || '#5BB55E';
      P(r, 'M-24 0 L-16 -160 L16 -160 L24 0Z', '#8A5A2B'); L(r, 'M-4 -110 L-40 -150 M6 -90 L36 -130', '#8A5A2B', 12);
      const cr = pp.joint('crown', r, 0, -190);
      blob(cr, [[-72, -6, 70], [62, -18, 76], [0, -86, 88], [-24, 26, 70], [42, 34, 60]], g);
      for (const [x, y, rr] of [[-60, -40, 16], [20, -110, 18], [70, -40, 14]]) el('circle', { cx: x, cy: y, r: rr, fill: shade(g, .3) }, cr); },
    bush(pp, o) { pp.shadowW = 80; blob(pp.root, [[-50, -34, 40], [0, -56, 52], [50, -32, 40]], o.col || '#4CB86A'); },
    rock(pp, o) { pp.shadowW = 70; P(pp.root, 'M-70 0 Q-80 -50 -30 -70 Q20 -86 56 -50 Q80 -20 70 0Z', o.col || '#A3A8B0'); L(pp.root, 'M-30 -50 Q0 -64 30 -52', '#fff', 5, { opacity: .3 }); },
    cloud(pp, o) { pp.shadowW = 0; blob(pp.root, [[-60, 0, 42], [0, -24, 58], [62, 0, 44], [0, 18, 40]], '#FFFFFF'); },
    sun(pp, o) { pp.shadowW = 0; const r = pp.root, rays = pp.joint('rays', r, 0, 0);
      for (let i = 0; i < 12; i++) el('path', { d: 'M0 -92 L0 -124', stroke: '#FFC93C', 'stroke-width': 12, 'stroke-linecap': 'round', transform: `rotate(${i * 30})` }, rays);
      C(r, 0, 0, 76, '#FFC93C'); el('circle', { cx: -24, cy: -24, r: 18, fill: '#FFE08A' }, r); },
    house(pp, o) { pp.shadowW = 240; const r = pp.root, wall = o.col || '#F4E3C3', roof = o.roof || '#C8553D';
      R(r, -180, -232, 360, 232, 4, wall); el('rect', { x: -177, y: -26, width: 354, height: 24, fill: shade(wall, -.22) }, r);
      R(r, -40, -150, 80, 150, 4, '#8A5A2B'); C(r, 24, -76, 5, '#FFC93C', { 'stroke-width': 3 }); L(r, 'M0 -146 L0 -4', INK, 3, { opacity: .3 });
      for (const sx of [-1, 1]) { const x = sx * 112; R(r, x - 36, -176, 72, 62, 4, '#CFEAF7'); L(r, `M${x} -176 L${x} -114 M${x - 36} -145 L${x + 36} -145`, INK, 5);
        R(r, x - 58, -180, 20, 70, 3, '#3D8BD9', { 'stroke-width': 4 }); R(r, x + 38, -180, 20, 70, 3, '#3D8BD9', { 'stroke-width': 4 }); }
      P(r, 'M-218 -226 L-150 -336 L150 -336 L218 -226Z', roof);
      for (const [y, w] of [[-262, 196], [-298, 172]]) L(r, `M${-w} ${y} L${w} ${y}`, shade(roof, -.25), 4);
      for (let x = -190; x <= 190; x += 30) L(r, `M${x} -230 l${x / 40} -10`, shade(roof, -.25), 3);
      el('rect', { x: -177, y: -232, width: 354, height: 14, fill: '#000', opacity: .12 }, r); },
    tuktuk(pp, o) { pp.shadowW = 160; const r = pp.root, c = o.col || '#E8453C';
      P(r, 'M-140 -52 L-140 -178 L104 -178 L134 -104 Q152 -74 152 -52 Z', c);
      P(r, 'M-140 -176 L-140 -246 Q-140 -268 -114 -268 L40 -268 Q74 -268 84 -238 L106 -176 Z', '#2B2E36');
      P(r, 'M48 -252 L92 -176 L62 -176 L32 -248 Z', '#CFEAF7', { 'stroke-width': 4 });
      R(r, -124, -170, 118, 96, 12, '#3A3D45', { 'stroke-width': 4 }); R(r, 8, -170, 44, 82, 10, '#3A3D45', { 'stroke-width': 4 });
      L(r, 'M-140 -96 L136 -96', o.trim || '#FFC93C', 10); C(r, 146, -112, 10, '#FFE08A', { 'stroke-width': 4 });
      for (const [n, x, rr] of [['w1', -80, 38], ['w2', 112, 34]]) { const w = pp.joint(n, r, x, -rr); C(w, 0, 0, rr, INK); C(w, 0, 0, rr * .55, '#C9CCD3', { 'stroke-width': 4 });
        L(w, `M${-rr * .5} 0 L${rr * .5} 0 M0 ${-rr * .5} L0 ${rr * .5}`, INK, 4); } },
    laptop(pp, o) { pp.shadowW = 150; const r = pp.root, lid = pp.joint('lid', r, 0, -24);
      R(lid, -126, -190, 252, 168, 12, '#2B2E36'); const sc = el('g', {}, lid); R(sc, -112, -178, 224, 142, 4, o.col || '#3D8BD9', { 'stroke-width': 3 });
      L(sc, 'M-90 -150 L20 -150 M-90 -126 L60 -126 M-90 -102 L-10 -102', '#CFEAF7', 8); pp.screen = sc;
      P(r, 'M-156 0 L156 0 L132 -26 L-132 -26 Z', '#B9C0CA'); L(r, 'M-40 -13 L40 -13', INK, 4, { opacity: .4 }); },
    phone(pp, o) { pp.shadowW = 0; const r = pp.root; R(r, -56, -110, 112, 220, 20, '#2B2E36');
      const sc = el('g', {}, r); R(sc, -46, -92, 92, 176, 8, o.col || '#3D8BD9', { 'stroke-width': 3 }); pp.screen = sc;
      el('rect', { x: -14, y: -104, width: 28, height: 6, rx: 3, fill: '#555B66' }, r); },
    pot(pp, o) { pp.shadowW = 62; const r = pp.root, c = o.col || '#C8693D';
      P(r, 'M-52 0 Q-88 -62 -50 -110 Q-32 -124 -32 -138 L32 -138 Q32 -124 50 -110 Q88 -62 52 0 Z', c);
      L(r, 'M-62 -76 Q0 -60 62 -76', '#F4E3C3', 6); el('path', { d: 'M30 -110 Q66 -70 44 -6 L52 0 Q88 -62 50 -110Z', fill: '#000', opacity: .12 }, r);
      E(r, 0, -138, 38, 10, shade(c, -.3)); },
    coin(pp, o) { pp.shadowW = 0; const r = pp.root; C(r, 0, 0, 40, '#FFC93C'); C(r, 0, 0, 28, 'none', { stroke: '#D99A1E', 'stroke-width': 5 });
      L(r, 'M-16 -22 Q-26 -6 -18 12', '#fff', 5, { opacity: .6 }); },
    coins(pp, o) { pp.shadowW = 60; const r = pp.root, n = o.n || 5;
      for (let i = 0; i < n; i++) { E(r, (i % 2) * 4, -10 - i * 14, 44, 13, '#FFC93C', { 'stroke-width': 5 }); } E(r, ((n - 1) % 2) * 4, -10 - (n - 1) * 14, 30, 7, 'none', { stroke: '#D99A1E', 'stroke-width': 4 }); },
    lamp(pp, o) { pp.shadowW = 60; const r = pp.root, fl = pp.joint('flame', r, 30, -40);
      el('circle', { cx: 0, cy: -34, r: 48, fill: '#FFC93C', opacity: .22 }, fl);
      P(fl, 'M0 0 Q-18 -22 0 -62 Q18 -22 0 0Z', '#FFC93C', { 'stroke-width': 4 }); el('path', { d: 'M0 -4 Q-8 -16 0 -34 Q8 -16 0 -4Z', fill: '#E8453C' }, fl);
      P(r, 'M-62 -40 Q-66 -6 -30 0 L30 0 Q66 -6 62 -40 Q40 -30 30 -40 Q0 -28 -62 -40Z', '#C8693D'); E(r, -14, -40, 46, 9, '#7A3E22', { 'stroke-width': 4 }); },
  };

  function make(parent, kind, o) {
    o = Object.assign({ x: 0, y: 0, s: 1, flip: false }, o || {});
    if (kind === 'fish' || kind === 'phone' || kind === 'coin' || kind === 'cloud' || kind === 'sun') o.shadow = o.shadow === true;
    const pp = puppet(parent, o); pp.kind = kind; B[kind](pp, o); pp.apply(); return pp;
  }
  const pose = (tl, pp, v, t, d = .35, ease = 'back.out(1.7)') => tl.to(pp.a, Object.assign({ duration: d, ease, onUpdate: pp.apply }, v), t);
  // back-and-forth on one value (tail wag, ear flap, frond sway, wing beat)
  const swing = (tl, pp, n, amp, t, dur, period = .5, mid = 0) => tl.fromTo(pp.a, { [n]: mid - amp }, { [n]: mid + amp, duration: period / 2, ease: 'sine.inOut',
    repeat: Math.max(1, Math.round(dur / (period / 2))) - 1, yoyo: true, immediateRender: false, onUpdate: pp.apply }, t);
  const spin = (tl, pp, n, turns, t, dur) => tl.fromTo(pp.a, { [n]: 0 }, { [n]: 360 * turns, duration: dur, ease: 'none', immediateRender: false, onUpdate: pp.apply }, t);
  const flicker = (tl, pp, n, t, dur) => tl.fromTo(pp.a, { [n + 'Y']: .86 }, { [n + 'Y']: 1.12, duration: .13, ease: 'sine.inOut', repeat: Math.max(1, Math.round(dur / .13)) - 1, yoyo: true, immediateRender: false, onUpdate: pp.apply }, t);
  const blink = (tl, pp, t) => tl.to(pp.a, { eye: .1, duration: .07, yoyo: true, repeat: 1, ease: 'none', onUpdate: pp.apply }, t);
  function walk(tl, pp, t, dur, toX, step = .32) {
    const n = Math.max(1, Math.round(dur / step)), st = dur / n, A = pp.legAmp, [g1, g2] = pp.legs;
    tl.to(pp.a, { x: toX, duration: dur, ease: 'none', onUpdate: pp.apply }, t);
    const from = {}, to = {}; for (const k of g1) { from[k] = -A; to[k] = A; } for (const k of g2) { from[k] = A; to[k] = -A; }
    tl.fromTo(pp.a, from, Object.assign({ duration: st, ease: 'sine.inOut', repeat: n - 1, yoyo: true, immediateRender: false, onUpdate: pp.apply }, to), t);
    tl.fromTo(pp.a, { bob: 0 }, { bob: -5, duration: st / 2, ease: 'sine.out', repeat: 2 * n - 1, yoyo: true, immediateRender: false, onUpdate: pp.apply }, t);
    const rest = {}; for (const k of g1.concat(g2)) rest[k] = 0; pose(tl, pp, rest, t + dur, .2, 'power2.out');
  }
  // vehicles: move and spin the wheels together (wheel radius ~ 36 px)
  function drive(tl, pp, t, dur, toX) { const dist = toX - pp.a.x; tl.to(pp.a, { x: toX, duration: dur, ease: 'power1.inOut', onUpdate: pp.apply }, t);
    for (const w of ['w1', 'w2']) spin(tl, pp, w, dist / (2 * Math.PI * 36) * (pp.o.flip ? -1 : 1), t, dur);
    tl.fromTo(pp.a, { bob: 0 }, { bob: -3, duration: .09, repeat: Math.max(1, Math.round(dur / .09)) - 1, yoyo: true, ease: 'none', immediateRender: false, onUpdate: pp.apply }, t); }
  window.Props = { make, pose, swing, spin, flicker, blink, walk, drive, KINDS: Object.keys(B), shade };
})();
