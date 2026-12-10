// Jointed characters drawn in SVG (no images, no API). Copy this file into a video's assets/ and load it before your script.
//   const ch = Rig.make(svgGroup, {type:'stick'|'toon', x, y, s, age:'adult'|'kid', top, bottom, shirt, pants, hair, ...});
//   Rig.pose(tl, ch, 'point', 2.0);  Rig.walk(tl, ch, 0, 1.6, 300);  Rig.talk(tl, ch, 3, 1.2);  Rig.face(tl, ch, 'angry', 4)
//   Rig.wave / jump / blink / look.  ch.hand.R / ch.hand.L = groups that move with the hands (append a prop at y = ch.hand.y).
// Angles: 0 = limb hangs down, positive = swings toward screen-right. (x, y) is the hip; feet are ch.feet px below (x s).
// v2 (Dec 2026): eyes with whites + brows, ears, nose, neck, shaped torso with a flat shade, thumbs, shoes/slippers/bare feet,
//   tops tshirt|shirt|tie|banian|robe, bottoms trousers|shorts|sarong|dress|saree, hair short|long|bun|ponytail|curly|elder|cap|none,
//   kids (age:'kid'), cane, earrings, ground shadow. Old options still work.
(function () {
  const NS = 'http://www.w3.org/2000/svg', INK = '#22252C';
  const el = (tag, at, p) => { const e = document.createElementNS(NS, tag); for (const k in at) e.setAttribute(k, at[k]); if (p) p.appendChild(e); return e; };
  const ks = { stroke: INK, 'stroke-width': 5, 'stroke-linejoin': 'round', 'stroke-linecap': 'round' };
  const P = (d, fill, p, x) => el('path', Object.assign({ d, fill }, ks, x || {}), p);
  function bar(p, len, col, w, stick) { // limb segment from (0,0) down to (0,len), outlined
    const d = `M0 0 L0 ${len}`;
    if (!stick) el('path', { d, stroke: INK, 'stroke-width': w + 11, 'stroke-linecap': 'round', fill: 'none' }, p);
    el('path', { d, stroke: stick ? INK : col, 'stroke-width': w, 'stroke-linecap': 'round', fill: 'none' }, p);
  }
  const STAND = { hipL: -4, kneeL: 0, hipR: 4, kneeR: 0, shL: -12, elL: -4, shR: 12, elR: 4, neck: 0, lean: 0 };
  const POSES = {
    stand: STAND,
    point: { shR: 95, elR: 0, shL: -12, elL: -4, neck: -3 },
    pointUp: { shR: 150, elR: 10, neck: -6 },
    shrug: { shL: -50, elL: -100, shR: 50, elR: 100, neck: 8 },
    think: { shR: -10, elR: -150, shL: -12, elL: -4, neck: -8 },
    cheer: { shL: -135, elL: -20, shR: 135, elR: 20, neck: 0 },
    hips: { shL: -55, elL: 70, shR: 55, elR: -70 },
    scared: { shL: -70, elL: -70, shR: 70, elR: 70, neck: 0, lean: 0 },
    sad: { shL: -6, elL: 0, shR: 6, elR: 0, neck: 12 },
    crouch: { hipL: -28, kneeL: 50, hipR: 28, kneeR: -50 },
    hold: { shR: 30, elR: 75, shL: -12, elL: -4 },          // right hand forward at chest height (phone, lamp, coin)
    holdBoth: { shL: -30, elL: -75, shR: 30, elR: 75 },     // both hands forward (pot, box)
    facepalm: { shR: -20, elR: -160, neck: 10 },
  };
  // brows: inner-end rotation (deg) and lift (px) per expression
  const BROW = { smile: [0, 0], open: [0, -2], grin: [0, -2], flat: [0, 0], o: [-6, -5], wow: [-8, -6], sad: [-16, -2], cry: [-18, -2], angry: [22, 4] };

  function make(parent, o) {
    if (o.type === 'stick' && !o.hair) o.hair = 'none';
    o = Object.assign({ type: 'toon', x: 0, y: 0, s: 1, flip: false, age: 'adult', skin: '#C98B5E', shirt: '#3D8BD9', top: 'tshirt', bottom: 'trousers', pants: '#33415C',
      trim: '#FFC93C', hair: 'short', hairCol: '#22252C', capCol: '#E8453C', shoes: '#22252C', glasses: false, mustache: false, beard: false,
      crown: false, necklace: false, earrings: false, cane: false, shadow: true }, o);
    const st = o.type === 'stick', kid = o.age === 'kid' && !st, k = kid ? .74 : 1;
    const skinD = shade(o.skin, -.18);
    const D = st ? { hx: 0, th: 62, sh: 60, sx: 0, sy: -108, up: 54, fo: 52, ny: -122, hc: -44, R: 40, w: 11 }
                 : { hx: 20, th: 52 * k, sh: 50 * k, sx: 38 * (kid ? .86 : 1), sy: -96 * k, up: 46 * k, fo: 44 * k, ny: -112 * k, hc: -56, R: kid ? 58 : 56, w: kid ? 14 : 16 };
    const R = D.R, J = {}, base = {};
    const shadowEl = o.shadow ? el('ellipse', { cx: 0, cy: 0, rx: 62, ry: 11, fill: '#000', opacity: .14 }, parent) : null;
    const root = el('g', {}, parent);
    const joint = (n, p, x, y) => { base[n] = [x, y]; return (J[n] = el('g', {}, p)); };
    const body = el('g', {}, root);
    const longSkirt = o.bottom === 'saree' || o.bottom === 'dress';
    const thighCol = o.bottom === 'trousers' || o.bottom === 'shorts' ? o.pants : o.skin, shinCol = o.bottom === 'trousers' ? o.pants : o.skin;
    // legs
    for (const S of ['L', 'R']) {
      const sx = S === 'L' ? -1 : 1;
      const hip = joint('hip' + S, body, sx * D.hx, 0); bar(hip, D.th, thighCol, D.w, st);
      const knee = joint('knee' + S, hip, 0, D.th); bar(knee, D.sh, shinCol, D.w, st);
      if (st) continue;
      const fy = D.sh + 4;
      if (o.shoes === 'none' || o.shoes === 'slippers') {
        if (o.shoes === 'slippers') el('ellipse', Object.assign({ cx: sx * 8, cy: fy + 9, rx: 22, ry: 6, fill: o.trim }, ks, { 'stroke-width': 4 }), knee);
        el('ellipse', Object.assign({ cx: sx * 8, cy: fy + 2, rx: 16, ry: 9, fill: o.skin }, ks), knee);
      } else {
        P(`M${sx * -14} ${fy - 6} Q${sx * -16} ${fy + 12} ${sx * -6} ${fy + 12} L${sx * 26} ${fy + 12} Q${sx * 32} ${fy + 12} ${sx * 28} ${fy + 2} Q${sx * 18} ${fy - 8} ${sx * 2} ${fy - 8} Z`, o.shoes, knee);
        el('path', { d: `M${sx * -10} ${fy + 7} L${sx * 22} ${fy + 7}`, stroke: '#fff', 'stroke-width': 3, opacity: .35, 'stroke-linecap': 'round' }, knee);
      }
    }
    const top = -118 * k, armTop = o.top === 'banian' ? o.skin : o.shirt;
    if (st) el('path', { d: `M0 0 L0 ${D.ny}`, stroke: INK, 'stroke-width': D.w, 'stroke-linecap': 'round' }, body);
    else {
      // skirts and sarongs sit behind the torso
      if (o.bottom === 'sarong') { P('M-50 -12 L50 -12 L60 80 Q0 90 -60 80 Z', o.pants, body, { 'stroke-width': 6 });
        el('path', { d: 'M-8 -10 L-2 82', stroke: INK, 'stroke-width': 3, opacity: .35 }, body);
        el('path', { d: 'M-56 66 Q0 76 56 66', stroke: '#fff', 'stroke-width': 6, fill: 'none', opacity: .55 }, body); }
      if (o.bottom === 'saree') { const by = D.th + D.sh - 4;
        P(`M-46 -8 L46 -8 L58 ${by} Q0 ${by + 10} -58 ${by} Z`, o.pants, body, { 'stroke-width': 6 });
        for (const px of [-18, 0, 18]) el('path', { d: `M${px} 10 L${px * 1.3} ${by - 6}`, stroke: INK, 'stroke-width': 3, opacity: .25 }, body);
        el('path', { d: `M-56 ${by - 14} Q0 ${by - 4} 56 ${by - 14}`, stroke: o.trim, 'stroke-width': 10, fill: 'none' }, body); }
      if (o.bottom === 'dress') P(`M-40 ${top + 10} Q0 ${top - 2} 40 ${top + 10} L64 74 Q0 88 -64 74 Z`, o.shirt, body, { 'stroke-width': 6 });
      // torso: wider at the shoulders, flat shade on the right
      const tb = longSkirt && o.bottom === 'dress' ? -16 : 8;
      const torso = `M-40 ${tb} L-48 ${top + 18} Q-50 ${top} -30 ${top - 2} L30 ${top - 2} Q50 ${top} 48 ${top + 18} L40 ${tb} Q0 ${tb + 6} -40 ${tb} Z`;
      P(torso, o.top === 'banian' ? '#FBFBF5' : o.shirt, body, { 'stroke-width': 6 });
      el('path', { d: `M22 ${top - 1} Q46 ${top + 2} 46 ${top + 18} L38 ${tb - 2} Q30 ${tb + 1} 22 ${tb + 2} Z`, fill: '#000', opacity: .1 }, body);
      if (o.top === 'tshirt') el('path', { d: `M-18 ${top - 1} Q0 ${top + 16} 18 ${top - 1}`, stroke: INK, 'stroke-width': 4, fill: 'none' }, body);
      if (o.top === 'shirt' || o.top === 'tie') {
        for (const cy of [.32, .55, .78]) el('circle', { cx: 0, cy: top + (tb - top) * cy, r: 3.5, fill: INK, opacity: .55 }, body);
        if (o.top === 'tie') P(`M-7 ${top + 6} L7 ${top + 6} L10 ${top + 62} L0 ${top + 74} L-10 ${top + 62} Z`, o.trim, body, { 'stroke-width': 4 });
        for (const sx of [-1, 1]) P(`M${sx * 4} ${top - 2} L${sx * 26} ${top - 2} L${sx * 12} ${top + 18} Z`, shade(o.shirt, .25), body, { 'stroke-width': 4 });
        if (o.top === 'shirt') P(`M-34 ${top + 30} L-16 ${top + 30} L-16 ${top + 46} Q-25 ${top + 50} -34 ${top + 46} Z`, 'none', body, { 'stroke-width': 3, opacity: .5 });
      }
      if (o.top === 'banian') P(`M-22 ${top - 1} Q0 ${top + 34} 22 ${top - 1} Z`, o.skin, body, { 'stroke-width': 4 });
      if (o.top === 'robe') { P(`M-48 ${top + 14} Q-46 ${top - 4} -28 ${top - 2} L48 ${tb - 2} L40 ${tb} Q10 ${tb + 4} -10 ${tb + 3} Z`, shade(o.shirt, -.12), body, { 'stroke-width': 4 });
        el('path', { d: `M-20 ${top + 6} L36 ${tb - 8}`, stroke: INK, 'stroke-width': 3, opacity: .3 }, body); }
      if (o.bottom === 'saree') { P(`M-48 ${top + 16} Q-48 ${top} -26 ${top - 2} L-8 ${top - 2} L46 ${tb - 2} L36 ${tb + 6} Q4 ${tb + 8} -20 ${tb + 4} Z`, o.pants, body, { 'stroke-width': 5 });
        el('path', { d: `M-14 ${top - 1} L42 ${tb}`, stroke: o.trim, 'stroke-width': 8 }, body); }
      if (o.bottom === 'trousers' || o.bottom === 'shorts') el('path', { d: `M-40 ${tb - 4} Q0 ${tb + 2} 40 ${tb - 4}`, stroke: '#3A2A1E', 'stroke-width': 8, opacity: .6 }, body);
      if (o.necklace) el('path', { d: `M-28 ${top + 4} Q0 ${top + 46} 28 ${top + 4}`, stroke: '#FFC93C', 'stroke-width': 8, fill: 'none', 'stroke-linecap': 'round' }, body);
    }
    // arms, with a thumb on each hand
    const hand = {};
    for (const S of ['L', 'R']) {
      const sx = S === 'L' ? -1 : 1;
      const sh = joint('sh' + S, body, sx * D.sx, D.sy); bar(sh, D.up, o.top === 'robe' && S === 'R' ? o.skin : armTop, D.w, st);
      const elb = joint('el' + S, sh, 0, D.up); bar(elb, D.fo, o.skin, D.w, st);
      hand[S] = elb;
      if (st) continue;
      el('circle', Object.assign({ cx: -sx * 9, cy: D.fo, r: 7, fill: o.skin }, ks, { 'stroke-width': 4 }), elb);
      el('circle', Object.assign({ cx: 0, cy: D.fo + 4, r: 13, fill: o.skin }, ks), elb);
      if (o.cane && S === 'R') el('path', { d: `M0 ${D.fo + 4} L-4 ${D.fo + 4 + (D.th + D.sh + 16) - (D.sy + D.up + D.fo + 4)}`, stroke: '#8A5A2B', 'stroke-width': 8, 'stroke-linecap': 'round' }, elb);
    }
    // head
    const neck = joint('neck', body, 0, D.ny);
    if (!st) el('rect', Object.assign({ x: -11, y: -22, width: 22, height: 26, fill: skinD }, ks, { 'stroke-width': 4 }), neck);
    const H = el('g', { transform: `translate(0 ${D.hc})` }, neck);
    const hf = { fill: o.hairCol }, hp = (d) => el('path', Object.assign({ d }, hf, ks), H);
    if (o.hair === 'long') el('rect', Object.assign({ x: -R - 9, y: -R + 2, width: 2 * R + 18, height: R * 1.95, rx: R * .7 }, hf, ks), H);
    if (o.hair === 'ponytail') el('ellipse', Object.assign({ cx: R * .98, cy: R * .05, rx: R * .3, ry: R * .62 }, hf, ks), H);
    if (o.hair === 'bun') el('circle', Object.assign({ cx: 0, cy: -R * 1.05, r: R * .36 }, hf, ks), H);
    if (o.hair === 'elder') for (const sx of [-1, 1]) el('ellipse', Object.assign({ cx: sx * R * .92, cy: -R * .15, rx: R * .26, ry: R * .42 }, hf, ks), H);
    if (!st) for (const sx of [-1, 1]) { el('circle', Object.assign({ cx: sx * R * .97, cy: R * .1, r: R * .2, fill: o.skin }, ks), H);
      el('path', { d: `M${sx * R * .93} ${R * .02} q${sx * R * .1} ${R * .08} 0 ${R * .18}`, stroke: skinD, 'stroke-width': 4, fill: 'none' }, H);
      if (o.earrings) el('circle', Object.assign({ cx: sx * R * 1.0, cy: R * .38, r: 6, fill: '#FFC93C' }, ks, { 'stroke-width': 3 }), H); }
    el('circle', Object.assign({ cx: 0, cy: 0, r: R, fill: st ? '#fff' : o.skin }, ks, { 'stroke-width': st ? 9 : 6 }), H);
    const cap = `M${-R - 2} 4 Q${-R} ${-R * 1.25} 0 ${-R * 1.08} Q${R} ${-R * 1.25} ${R + 2} 4 Q${R * .75} ${-R * .5} ${R * .1} ${-R * .6} Q${-R * .7} ${-R * .55} ${-R - 2} 4Z`;
    if (['short', 'long', 'bun', 'ponytail'].includes(o.hair)) { hp(cap);
      el('path', { d: `M${-R * .55} ${-R * .8} Q${-R * .1} ${-R * 1.02} ${R * .35} ${-R * .9}`, stroke: '#fff', 'stroke-width': 6, opacity: .22, fill: 'none', 'stroke-linecap': 'round' }, H); }
    if (o.hair === 'curly') { for (let i = 0; i <= 8; i++) { const a = Math.PI * (1.02 + i * .12); el('circle', Object.assign({ cx: Math.cos(a) * R * .9, cy: Math.sin(a) * R * .9 - R * .05, r: R * .3 }, hf, ks), H); }
      el('path', Object.assign({ d: `M${-R * .9} ${-R * .2} Q0 ${-R * 1.3} ${R * .9} ${-R * .2} Q0 ${-R * .62} ${-R * .9} ${-R * .2}Z` }, hf), H); }
    if (o.hair === 'cap') { el('path', Object.assign({ d: `M${-R - 1} ${-R * .2} Q${-R} ${-R * 1.22} 0 ${-R * 1.12} Q${R} ${-R * 1.22} ${R + 1} ${-R * .2} Z`, fill: o.capCol }, ks), H);
      el('path', Object.assign({ d: `M${R * .1} ${-R * .3} L${R * 1.5} ${-R * .18} Q${R * 1.45} ${-R * .02} ${R * .1} ${-R * .08}Z`, fill: o.capCol }, ks), H); }
    if (o.crown) el('path', Object.assign({ d: `M${-R * .62} ${-R * .72} L${-R * .72} ${-R * 1.45} L${-R * .32} ${-R * 1.1} L0 ${-R * 1.6} L${R * .32} ${-R * 1.1} L${R * .72} ${-R * 1.45} L${R * .62} ${-R * .72} Z`, fill: '#FFC93C' }, ks), H);
    const ey = -R * .02, ex = R * .34;
    if (!st) for (const sx of [-1, 1]) el('ellipse', { cx: sx * R * .58, cy: R * .32, rx: R * .14, ry: R * .08, fill: '#E8857A', opacity: .55 }, H);
    // eyes: whites, pupils (follow a.look), a highlight; stick men keep dot eyes
    const eyes = el('g', {}, H), pupils = el('g', {}, eyes);
    for (const sx of [-1, 1]) {
      if (st) { el('circle', { cx: sx * ex, cy: ey, r: R * .11, fill: INK }, pupils); continue; }
      el('ellipse', Object.assign({ cx: sx * ex, cy: ey, rx: R * (kid ? .19 : .17), ry: R * (kid ? .22 : .2), fill: '#fff' }, ks, { 'stroke-width': 4 }), eyes);
      eyes.insertBefore(eyes.lastChild, pupils);
      el('circle', { cx: sx * ex, cy: ey + R * .02, r: R * (kid ? .11 : .1), fill: INK }, pupils);
      el('circle', { cx: sx * ex + R * .04, cy: ey - R * .03, r: R * .035, fill: '#fff' }, pupils);
    }
    const brows = {};
    if (!st) for (const S of ['L', 'R']) { const sx = S === 'L' ? -1 : 1;
      brows[S] = el('path', { d: `M${sx * R * .14} 0 L${sx * R * .46} ${-R * .03}`, stroke: o.hair === 'none' || o.hairCol === '#C9CCD3' ? INK : o.hairCol, 'stroke-width': 7, 'stroke-linecap': 'round', fill: 'none' }, H); }
    if (!st) el('path', { d: `M${-R * .04} ${R * .17} Q${R * .08} ${R * .27} ${R * .12} ${R * .19}`, stroke: skinD, 'stroke-width': 5, fill: 'none', 'stroke-linecap': 'round' }, H);
    if (o.glasses) { for (const sx of [-1, 1]) el('circle', { cx: sx * ex, cy: ey, r: R * .26, fill: 'none', stroke: INK, 'stroke-width': 5 }, H);
      el('path', { d: `M${-ex + R * .26} ${ey} L${ex - R * .26} ${ey}`, stroke: INK, 'stroke-width': 5 }, H); }
    if (o.beard) el('path', Object.assign({ d: `M${-R * .8} ${R * .2} Q${-R * .6} ${R * 1.25} 0 ${R * 1.25} Q${R * .6} ${R * 1.25} ${R * .8} ${R * .2} Q${R * .4} ${R * .75} 0 ${R * .72} Q${-R * .4} ${R * .75} ${-R * .8} ${R * .2}Z` }, hf, ks), H);
    if (o.mustache) el('path', Object.assign({ d: `M${-R * .38} ${R * .38} Q0 ${R * .16} ${R * .38} ${R * .38} Q0 ${R * .3} ${-R * .38} ${R * .38}Z` }, hf, ks), H);
    const m = R * .5, w = R * .3, ln = { fill: 'none', stroke: INK, 'stroke-width': st ? 6 : 5, 'stroke-linecap': 'round' };
    const mouths = {
      smile: el('path', Object.assign({ d: `M${-w} ${m} Q0 ${m + R * .3} ${w} ${m}` }, ln), H),
      open: el('path', Object.assign({ d: `M${-w} ${m - 4} Q0 ${m + R * .5} ${w} ${m - 4} Z` }, ln, { fill: '#7A2E2E', 'stroke-linejoin': 'round' }), H),
      grin: el('g', {}, H),
      o: el('ellipse', { cx: 0, cy: m + 6, rx: R * .12, ry: R * .17, fill: INK }, H),
      wow: el('ellipse', Object.assign({ cx: 0, cy: m + 8, rx: R * .17, ry: R * .24, fill: '#7A2E2E' }, ln), H),
      flat: el('path', Object.assign({ d: `M${-w * .8} ${m + 6} L${w * .8} ${m + 6}` }, ln), H),
      sad: el('path', Object.assign({ d: `M${-w} ${m + 14} Q0 ${m - 6} ${w} ${m + 14}` }, ln), H),
      cry: el('g', {}, H),
      angry: el('g', {}, H),
    };
    el('path', Object.assign({ d: `M${-w * 1.1} ${m - 4} Q0 ${m + R * .48} ${w * 1.1} ${m - 4} Z` }, ln, { fill: '#7A2E2E', 'stroke-linejoin': 'round' }), mouths.grin);
    el('path', { d: `M${-w * .95} ${m} Q0 ${m + R * .1} ${w * .95} ${m} L${w * .8} ${m + R * .12} Q0 ${m + R * .2} ${-w * .8} ${m + R * .12} Z`, fill: '#fff' }, mouths.grin);
    el('path', Object.assign({ d: `M${-w} ${m + 16} Q0 ${m - 10} ${w} ${m + 16} Z` }, ln, { fill: '#7A2E2E', 'stroke-linejoin': 'round' }), mouths.cry);
    for (const sx of [-1, 1]) el('path', { d: `M${sx * ex} ${ey + R * .2} q${-R * .09} ${R * .22} 0 ${R * .3} q${R * .09} ${-R * .08} 0 ${-R * .3}Z`, fill: '#4FA3D9', stroke: '#2F7FB8', 'stroke-width': 3 }, mouths.cry);
    el('path', Object.assign({ d: `M${-w * .8} ${m + 10} Q0 ${m + 2} ${w * .8} ${m + 10}` }, ln), mouths.angry);
    if (st) for (const sx of [-1, 1]) el('path', Object.assign({ d: `M${sx * ex * 1.5} ${ey - R * .3} L${sx * ex * .4} ${ey - R * .16}` }, ln, { 'stroke-width': 6 }), mouths.angry);
    for (const n in mouths) if (n !== 'smile') mouths[n].setAttribute('opacity', 0);
    const a = Object.assign({ x: 0, y: 0, bob: 0, s: 1, eye: 1, look: 0, bRot: 0, bLift: 0 }, STAND, st ? { shL: -20, shR: 20 } : {});
    const feet = st ? 122 : D.th + D.sh + 16;
    const ch = { a, J, mouths, root, o, hand: Object.assign(hand, { y: D.fo + 4 }), feet, R };
    ch.apply = () => {
      root.setAttribute('transform', `translate(${o.x + a.x} ${o.y + a.y + a.bob}) scale(${(o.flip ? -1 : 1) * o.s * a.s} ${o.s * a.s})`);
      body.setAttribute('transform', `rotate(${a.lean})`);
      for (const n in base) J[n].setAttribute('transform', `translate(${base[n][0]} ${base[n][1]}) rotate(${-a[n]})`);
      eyes.setAttribute('transform', `translate(0 ${ey}) scale(1 ${a.eye}) translate(0 ${-ey})`);
      pupils.setAttribute('transform', `translate(${a.look * R * .07} 0)`);
      if (brows.L) { brows.L.setAttribute('transform', `translate(0 ${ey - R * .3 + a.bLift}) rotate(${a.bRot} ${-R * .14} 0)`);
        brows.R.setAttribute('transform', `translate(0 ${ey - R * .3 + a.bLift}) rotate(${-a.bRot} ${R * .14} 0)`); }
      if (shadowEl) { const kk = Math.max(.45, 1 + Math.min(0, a.y) / 320) * o.s * a.s;
        shadowEl.setAttribute('transform', `translate(${o.x + a.x} ${o.y + feet * o.s * a.s - 2}) scale(${kk * (kid ? .8 : 1)})`); }
    };
    ch.apply();
    return ch;
  }
  function shade(hex, f) { // lighten (f>0) or darken (f<0) a #rrggbb colour
    const n = parseInt(hex.slice(1), 16), c = [n >> 16, (n >> 8) & 255, n & 255].map(v => Math.round(f > 0 ? v + (255 - v) * f : v * (1 + f)));
    return '#' + c.map(v => v.toString(16).padStart(2, '0')).join('');
  }

  const pose = (tl, ch, name, t, d = .35, ease = 'back.out(1.7)') =>
    tl.to(ch.a, Object.assign({ duration: d, ease, onUpdate: ch.apply }, typeof name === 'string' ? POSES[name] : name, name === 'stand' && ch.o.type === 'stick' ? { shL: -20, shR: 20 } : {}), t);
  const mouth = (tl, ch, name, t) => { for (const k in ch.mouths) tl.set(ch.mouths[k], { opacity: k === name ? 1 : 0 }, t); };
  const face = (tl, ch, name, t) => { mouth(tl, ch, name, t); const b = BROW[name] || [0, 0];
    tl.to(ch.a, { bRot: b[0], bLift: b[1], duration: .15, ease: 'power2.out', onUpdate: ch.apply }, t); };
  const talk = (tl, ch, t, dur, end = 'smile', pr = ['open', 'smile']) => { let i = 0; for (let u = t; u < t + dur; u += .14) mouth(tl, ch, pr[i++ % 2], u); mouth(tl, ch, end, t + dur); };
  const blink = (tl, ch, t) => tl.to(ch.a, { eye: .1, duration: .07, yoyo: true, repeat: 1, ease: 'none', onUpdate: ch.apply }, t);
  const look = (tl, ch, dir, t, d = .2) => tl.to(ch.a, { look: dir, duration: d, ease: 'power2.out', onUpdate: ch.apply }, t);
  function walk(tl, ch, t, dur, toX) {
    const n = Math.max(1, Math.round(dur / .3)), step = dur / n, u = ch.apply;
    tl.to(ch.a, { x: toX, duration: dur, ease: 'none', onUpdate: u }, t);
    tl.fromTo(ch.a, { hipL: -22, hipR: 18, shL: -2, shR: 30 }, { hipL: 18, hipR: -22, shL: -30, shR: 2, duration: step, ease: 'sine.inOut', repeat: n - 1, yoyo: true, immediateRender: false, onUpdate: u }, t);
    tl.fromTo(ch.a, { bob: 0 }, { bob: -7, duration: step / 2, ease: 'sine.out', repeat: 2 * n - 1, yoyo: true, immediateRender: false, onUpdate: u }, t);
    pose(tl, ch, 'stand', t + dur, .25, 'power2.out');
  }
  function wave(tl, ch, t, dur) {
    pose(tl, ch, { shR: 150, elR: 25 }, t, .3);
    tl.fromTo(ch.a, { elR: 25 }, { elR: -20, duration: .22, ease: 'sine.inOut', repeat: Math.max(1, Math.round(dur / .22) - 1), yoyo: true, immediateRender: false, onUpdate: ch.apply }, t + .3);
  }
  function jump(tl, ch, t, h = 140) {
    pose(tl, ch, Object.assign({ y: 16 }, POSES.crouch), t, .16, 'power2.out');
    pose(tl, ch, Object.assign({ y: -h }, STAND, POSES.cheer), t + .16, .3, 'power2.out');
    pose(tl, ch, { y: 0 }, t + .46, .28, 'power2.in');
    pose(tl, ch, Object.assign({ y: 12 }, POSES.crouch), t + .74, .1, 'power1.out');
    pose(tl, ch, Object.assign({ y: 0 }, STAND), t + .84, .3);
  }
  // idle breathing so nobody stands frozen: a tiny bob for the whole span
  const breathe = (tl, ch, t, dur) => tl.fromTo(ch.a, { bob: 0 }, { bob: -3, duration: 1.1, ease: 'sine.inOut', repeat: Math.max(1, Math.floor(dur / 1.1)) - 1, yoyo: true, immediateRender: false, onUpdate: ch.apply }, t);
  window.Rig = { make, pose, face, talk, blink, look, walk, wave, jump, breathe, POSES, shade };
})();
