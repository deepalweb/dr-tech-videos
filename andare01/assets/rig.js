// Jointed characters drawn in SVG (no images, no API). Copy this file into a video's assets/ and load it before your script.
//   const ch = Rig.make(svgGroup, {type:'stick'|'toon', x, y, s, shirt, bottom:'trousers'|'sarong'|'dress', pants, hair, ...});
//   Rig.pose(tl, ch, 'point', 2.0);  Rig.walk(tl, ch, 0, 1.6, 300);  Rig.talk(tl, ch, 3, 1.2);  Rig.wave / jump / blink / face
// Angles: 0 = limb hangs down, positive = swings toward screen-right. (x, y) is the hip; feet are ~115 px below at s=1.
(function () {
  const NS = 'http://www.w3.org/2000/svg', INK = '#22252C';
  const el = (tag, at, p) => { const e = document.createElementNS(NS, tag); for (const k in at) e.setAttribute(k, at[k]); if (p) p.appendChild(e); return e; };
  const ks = { stroke: INK, 'stroke-width': 5, 'stroke-linejoin': 'round', 'stroke-linecap': 'round' };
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
  };

  function make(parent, o) {
    if (o.type === 'stick' && !o.hair) o.hair = 'none';
    o = Object.assign({ type: 'toon', x: 0, y: 0, s: 1, flip: false, skin: '#C98B5E', shirt: '#3D8BD9', bottom: 'trousers', pants: '#33415C',
      hair: 'short', hairCol: '#22252C', capCol: '#E8453C', shoes: '#22252C', glasses: false, mustache: false, beard: false, crown: false, necklace: false }, o);
    const st = o.type === 'stick';
    const D = st ? { hx: 0, th: 62, sh: 60, sx: 0, sy: -108, up: 54, fo: 52, ny: -122, hc: -44, R: 40, w: 11 }
                 : { hx: 20, th: 52, sh: 50, sx: 38, sy: -96, up: 46, fo: 44, ny: -112, hc: -56, R: 56, w: 16 };
    const R = D.R, root = el('g', {}, parent), J = {}, base = {};
    const joint = (n, p, x, y) => { base[n] = [x, y]; return (J[n] = el('g', {}, p)); };
    const body = el('g', {}, root);
    const legCol = o.bottom === 'trousers' ? o.pants : o.skin;
    for (const S of ['L', 'R']) {
      const hip = joint('hip' + S, body, S === 'L' ? -D.hx : D.hx, 0); bar(hip, D.th, legCol, D.w, st);
      const knee = joint('knee' + S, hip, 0, D.th); bar(knee, D.sh, legCol, D.w, st);
      if (!st) el('ellipse', Object.assign({ cx: S === 'L' ? -9 : 9, cy: D.sh + 7, rx: 21, ry: 11, fill: o.shoes }, ks), knee);
    }
    if (st) el('path', { d: `M0 0 L0 ${D.ny}`, stroke: INK, 'stroke-width': D.w, 'stroke-linecap': 'round' }, body);
    else {
      if (o.bottom === 'sarong') { el('path', Object.assign({ d: 'M-50 -12 L50 -12 L60 80 Q0 90 -60 80 Z', fill: o.pants }, ks), body);
        el('path', { d: 'M-56 66 Q0 76 56 66', stroke: '#fff', 'stroke-width': 6, fill: 'none', opacity: .55 }, body); }
      if (o.bottom === 'dress') el('path', Object.assign({ d: 'M-40 -108 Q0 -120 40 -108 L64 74 Q0 88 -64 74 Z', fill: o.shirt }, ks), body);
      el('rect', Object.assign({ x: -46, y: -116, width: 92, height: o.bottom === 'dress' ? 100 : 124, rx: 30, fill: o.shirt }, ks, { 'stroke-width': 6 }), body);
      if (o.necklace) el('path', { d: 'M-30 -112 Q0 -70 30 -112', stroke: '#FFC93C', 'stroke-width': 9, fill: 'none', 'stroke-linecap': 'round' }, body);
    }
    for (const S of ['L', 'R']) {
      const sh = joint('sh' + S, body, S === 'L' ? -D.sx : D.sx, D.sy); bar(sh, D.up, o.shirt, D.w, st);
      const elb = joint('el' + S, sh, 0, D.up); bar(elb, D.fo, o.skin, D.w, st);
      if (!st) el('circle', Object.assign({ cx: 0, cy: D.fo + 4, r: 13, fill: o.skin }, ks), elb);
    }
    const neck = joint('neck', body, 0, D.ny), H = el('g', { transform: `translate(0 ${D.hc})` }, neck);
    const hf = { fill: o.hairCol }, hp = (d) => el('path', Object.assign({ d }, hf, ks), H);
    if (o.hair === 'long') el('rect', Object.assign({ x: -R - 9, y: -R + 2, width: 2 * R + 18, height: R * 1.95, rx: R * .7 }, hf, ks), H);
    if (o.hair === 'bun') el('circle', Object.assign({ cx: 0, cy: -R * 1.05, r: R * .36 }, hf, ks), H);
    if (o.hair === 'elder') for (const sx of [-1, 1]) el('ellipse', Object.assign({ cx: sx * R * .92, cy: -R * .15, rx: R * .26, ry: R * .42 }, hf, ks), H);
    el('circle', Object.assign({ cx: 0, cy: 0, r: R, fill: st ? '#fff' : o.skin }, ks, { 'stroke-width': st ? 9 : 6 }), H);
    const cap = `M${-R - 2} 4 Q${-R} ${-R * 1.25} 0 ${-R * 1.08} Q${R} ${-R * 1.25} ${R + 2} 4 Q${R * .75} ${-R * .5} ${R * .1} ${-R * .6} Q${-R * .7} ${-R * .55} ${-R - 2} 4Z`;
    if (['short', 'long', 'bun'].includes(o.hair)) hp(cap);
    if (o.hair === 'cap') { el('path', Object.assign({ d: `M${-R - 1} ${-R * .2} Q${-R} ${-R * 1.22} 0 ${-R * 1.12} Q${R} ${-R * 1.22} ${R + 1} ${-R * .2} Z`, fill: o.capCol }, ks), H);
      el('path', Object.assign({ d: `M${R * .1} ${-R * .3} L${R * 1.5} ${-R * .18} Q${R * 1.45} ${-R * .02} ${R * .1} ${-R * .08}Z`, fill: o.capCol }, ks), H); }
    if (o.crown) el('path', Object.assign({ d: `M${-R * .62} ${-R * .72} L${-R * .72} ${-R * 1.45} L${-R * .32} ${-R * 1.1} L0 ${-R * 1.6} L${R * .32} ${-R * 1.1} L${R * .72} ${-R * 1.45} L${R * .62} ${-R * .72} Z`, fill: '#FFC93C' }, ks), H);
    const ey = -R * .02, ex = R * .34;
    if (!st) for (const sx of [-1, 1]) el('ellipse', { cx: sx * R * .56, cy: R * .3, rx: R * .14, ry: R * .08, fill: '#E8857A', opacity: .6 }, H);
    const eyes = el('g', {}, H);
    for (const sx of [-1, 1]) el('circle', { cx: sx * ex, cy: ey, r: R * (st ? .11 : .12), fill: INK }, eyes);
    if (o.glasses) { for (const sx of [-1, 1]) el('circle', { cx: sx * ex, cy: ey, r: R * .24, fill: 'none', stroke: INK, 'stroke-width': 5 }, H);
      el('path', { d: `M${-ex + R * .24} ${ey} L${ex - R * .24} ${ey}`, stroke: INK, 'stroke-width': 5 }, H); }
    if (o.beard) el('path', Object.assign({ d: `M${-R * .8} ${R * .2} Q${-R * .6} ${R * 1.25} 0 ${R * 1.25} Q${R * .6} ${R * 1.25} ${R * .8} ${R * .2} Q${R * .4} ${R * .75} 0 ${R * .72} Q${-R * .4} ${R * .75} ${-R * .8} ${R * .2}Z` }, hf, ks), H);
    if (o.mustache) el('path', Object.assign({ d: `M${-R * .38} ${R * .36} Q0 ${R * .14} ${R * .38} ${R * .36} Q0 ${R * .28} ${-R * .38} ${R * .36}Z` }, hf, ks), H);
    const m = R * .48, w = R * .3, ln = { fill: 'none', stroke: INK, 'stroke-width': st ? 6 : 5, 'stroke-linecap': 'round' };
    const mouths = {
      smile: el('path', Object.assign({ d: `M${-w} ${m} Q0 ${m + R * .3} ${w} ${m}` }, ln), H),
      open: el('path', Object.assign({ d: `M${-w} ${m - 4} Q0 ${m + R * .5} ${w} ${m - 4} Z`, fill: '#7A2E2E' }, ln, { fill: '#7A2E2E', 'stroke-linejoin': 'round' }), H),
      o: el('ellipse', { cx: 0, cy: m + 6, rx: R * .12, ry: R * .17, fill: INK }, H),
      flat: el('path', Object.assign({ d: `M${-w * .8} ${m + 6} L${w * .8} ${m + 6}` }, ln), H),
      sad: el('path', Object.assign({ d: `M${-w} ${m + 14} Q0 ${m - 6} ${w} ${m + 14}` }, ln), H),
      cry: el('g', {}, H),
      angry: el('g', {}, H),
    };
    el('path', Object.assign({ d: `M${-w} ${m + 16} Q0 ${m - 10} ${w} ${m + 16} Z`, fill: '#7A2E2E' }, ln, { 'stroke-linejoin': 'round' }), mouths.cry);
    for (const sx of [-1, 1]) el('path', { d: `M${sx * ex} ${ey + R * .16} q${-R * .09} ${R * .22} 0 ${R * .3} q${R * .09} ${-R * .08} 0 ${-R * .3}Z`, fill: '#4FA3D9', stroke: '#2F7FB8', 'stroke-width': 3 }, mouths.cry);
    el('path', Object.assign({ d: `M${-w * .8} ${m + 8} L${w * .8} ${m + 8}` }, ln), mouths.angry);
    for (const sx of [-1, 1]) el('path', Object.assign({ d: `M${sx * ex * 1.5} ${ey - R * .3} L${sx * ex * .4} ${ey - R * .16}` }, ln, { 'stroke-width': 6 }), mouths.angry);
    for (const k in mouths) if (k !== 'smile') mouths[k].setAttribute('opacity', 0);
    const a = Object.assign({ x: 0, y: 0, bob: 0, s: 1, eye: 1 }, STAND, st ? { shL: -20, shR: 20 } : {});
    const ch = { a, J, mouths, root, o };
    ch.apply = () => {
      root.setAttribute('transform', `translate(${o.x + a.x} ${o.y + a.y + a.bob}) scale(${(o.flip ? -1 : 1) * o.s * a.s} ${o.s * a.s})`);
      body.setAttribute('transform', `rotate(${a.lean})`);
      for (const n in base) J[n].setAttribute('transform', `translate(${base[n][0]} ${base[n][1]}) rotate(${-a[n]})`);
      eyes.setAttribute('transform', `translate(0 ${ey}) scale(1 ${a.eye}) translate(0 ${-ey})`);
    };
    ch.apply();
    return ch;
  }

  const pose = (tl, ch, name, t, d = .35, ease = 'back.out(1.7)') =>
    tl.to(ch.a, Object.assign({ duration: d, ease, onUpdate: ch.apply }, typeof name === 'string' ? POSES[name] : name, name === 'stand' && ch.o.type === 'stick' ? { shL: -20, shR: 20 } : {}), t);
  const face = (tl, ch, name, t) => { for (const k in ch.mouths) tl.set(ch.mouths[k], { opacity: k === name ? 1 : 0 }, t); };
  const talk = (tl, ch, t, dur, end = 'smile', pr = ['open', 'smile']) => { let i = 0; for (let u = t; u < t + dur; u += .14) face(tl, ch, pr[i++ % 2], u); face(tl, ch, end, t + dur); };
  const blink = (tl, ch, t) => tl.to(ch.a, { eye: .1, duration: .07, yoyo: true, repeat: 1, ease: 'none', onUpdate: ch.apply }, t);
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
  window.Rig = { make, pose, face, talk, blink, walk, wave, jump, POSES };
})();
