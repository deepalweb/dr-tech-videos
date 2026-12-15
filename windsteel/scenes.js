      const W = window.WORDS, END = 39.3;
      const $ = s => document.querySelector(s), $$ = s => Array.from(document.querySelectorAll(s));
      const STARTS = [1.63, 2.46, 3.86, 6.62, 7.995, 8.61, 10.255, 10.856, 12.41, 13.363, 14.504, 15.01, 16.84, 18.01, 18.59, 20.8, 22.71, 24.33, 26.447, 27.41, 28.47, 29.52, 30.54, 31.72, 34.64, 36.45, 37.52];
      const opens = w => STARTS.some(t => Math.abs(t - w[1]) < 0.02);
      const mk = (p, id) => { const g = document.createElementNS("http://www.w3.org/2000/svg", "g"); if (id) g.id = id; $(p).appendChild(g); return g; };
      [[860, 450, .7], [480, 420, .5], [120, 560, .6]].forEach(([x, y, s], i) => Props.make(mk("#clouds", "cl" + i), "cloud", { x, y, s }));
      const trees = (sel, a) => a.forEach(([x, y, s]) => Props.make($(sel), "tree", { x, y, s }));
      trees("#tr1", [[60, 950, .5], [330, 915, .45], [600, 830, .5], [1010, 770, .7]]);
      trees("#tr4", [[900, 640, .6], [1000, 650, .75], [900, 1040, .6], [720, 1050, .5]]);
      trees("#tr8", [[330, 915, .5], [630, 900, .5], [980, 870, .7]]);

      const R = window.Rig, person = (p, o, gy) => { const c = R.make($(p), Object.assign({ y: 800 }, o)); c.o.y = gy - c.feet * c.o.s; c.apply(); return c; };
      const kid = { age: "kid", top: "tshirt", bottom: "shorts", shirt: "#FFC93C", pants: "#3D8BD9", hair: "short", flip: true };
      const smith = { top: "banian", bottom: "sarong", pants: "#B5532E", hair: "bun", mustache: true, shoes: "none", skin: "#9A6238" };
      const prof = { top: "tie", bottom: "trousers", shirt: "#FFFDF7", pants: "#5A4632", trim: "#3D8BD9", hair: "short", glasses: true };
      const s1 = person("#sm1", Object.assign({ x: 905, s: 1.0, flip: true }, smith), 1070), s5 = person("#sm5", Object.assign({ x: 880, s: .6, flip: true }, smith), 568);
      const p2 = person("#sci2", Object.assign({ x: 240, s: 1.5 }, prof), 1062), d3 = person("#dn3", Object.assign({ x: 720, s: 1.2 }, kid), 1080);
      const e7 = person("#en7", { x: 300, s: 1.75, age: "kid", top: "tshirt", bottom: "shorts", shirt: "#FFC93C", pants: "#3D8BD9", hair: "short" }, 1058);
      const a8 = person("#arch8", { x: 190, s: 1.35, top: "shirt", bottom: "trousers", shirt: "#E9D8A6", pants: "#5A6B4A", hair: "ponytail", hairCol: "#8A5A2B", skin: "#F0C9A0" }, 1066);
      const dn = person("#dn", Object.assign({ x: 800, s: 1.2 }, kid), 1070);

      const tl = gsap.timeline({ paused: true });
      const go = (T, v, t, d, ease = "none") => tl.to(T.o, Object.assign({ duration: d, ease, onUpdate: T.ap }, v), t);
      const popIn = (sel, t, d = .35) => tl.fromTo(sel, { scale: 0, opacity: 0, transformOrigin: "50% 50%" }, { scale: 1, opacity: 1, duration: d, ease: "back.out(2.2)", immediateRender: false }, t);
      const show = (sel, t, d = .2) => tl.fromTo(sel, { opacity: 0 }, { opacity: 1, duration: d, immediateRender: false }, t);
      const hide = (sel, t, d = .15) => tl.to(sel, { opacity: 0, duration: d }, t);
      const stamp = (sel, t) => tl.fromTo(sel, { opacity: 0, scale: 1.9, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: .22, ease: "power3.in", immediateRender: false }, t);
      const shake = t => [14, -11, 8, -5, 3, 0].forEach((x, i) => tl.to("#cam", { x, y: -x * .5, duration: .04, ease: "none" }, t + i * .04));
      const flow = (sel, t, d, v = 420) => tl.fromTo(sel, { strokeDashoffset: 0 }, { strokeDashoffset: -v * d, duration: d, ease: "none", immediateRender: false }, t);
      const swap = (a, b, t) => { tl.to(a, { x: -260, opacity: 0, duration: .22, ease: "power2.in" }, t - .12);
        tl.fromTo(b, { x: 260, opacity: 0 }, { x: 0, opacity: 1, duration: .3, ease: "back.out(1.4)", immediateRender: false }, t + .06); };
      const zoomer = sel => { const o = { k: 1, x: 480, y: 760 }; return { o, ap: () => $(sel).setAttribute("transform", `translate(${480 - o.k * o.x} ${760 - o.k * o.y}) scale(${o.k})`) }; };
      const grow = (sel, t, from, to, d, ox, oy) => gsap.set(sel, { svgOrigin: `${ox} ${oy}` }) && tl.fromTo(sel, { scale: from }, { scale: to, svgOrigin: `${ox} ${oy}`, duration: d, ease: "power2.out", immediateRender: false }, t);
      const cuts = [0, 3.86, 6.62, 10.255, 14.5, 18.01, 24.33, 26.447, 31.72, 34.64, 38.25, END];
      cuts.slice(0, -1).forEach((a, i) => tl.fromTo("#cam", { scale: 1 }, { scale: 1.035, svgOrigin: "480 760", duration: cuts[i + 1] - a, ease: "none", immediateRender: false }, a));
      // every flame flickers for the whole film (even number of half-swings, so the loop joins)
      $$(".fl").forEach((f, i) => { const n = 2 * Math.round(END / (.26 + (i % 4) * .04) / 2); tl.fromTo(f, { scaleY: .86, scaleX: 1.05 }, { scaleY: 1.14, scaleX: .95, svgOrigin: "0 0", duration: END / n, repeat: n - 1, yoyo: true, ease: "sine.inOut" }, 0); });
      gsap.set("#prog b", { scaleX: 0 });
      $$("#prog b").forEach((b, i) => tl.fromTo(b, { scaleX: 0 }, { scaleX: 1, duration: .4, ease: "power2.out", immediateRender: false }, [10.255, 14.5, 18.01, 26.447][i]));

      // 1 hook: wind over the furnaces, then steel
      flow(".w1", 0, 4); R.breathe(tl, s1, .1, 3.6); R.look(tl, s1, 1, .3);
      { const z = zoomer("#zoom1"); go(z, { k: 1.08, x: 520, y: 790 }, 1.5, .5, "power2.inOut"); }
      ["fa", "fb", "fc"].forEach((f, i) => grow(`#${f}f`, .5 + i * .18, 1, 1.45, .5, 0, -112));
      hide("#p1", 2.3, .2); stamp("#st1", 2.5); shake(2.72); popIn("#ts1", 2.8); R.pose(tl, s1, "cheer", 2.6); R.face(tl, s1, "grin", 2.6);
      tl.fromTo("#st1", { rotation: 0 }, { rotation: 4, transformOrigin: "50% 50%", duration: .25, yoyo: true, repeat: 3, immediateRender: false }, 2.95);
      // 2 the experts said it can't work
      swap("#s1", "#s2", 3.86);
      flow(".w2", 3.8, 3, 220); R.breathe(tl, p2, 3.9, 2.6); R.pose(tl, p2, "think", 3.9); R.face(tl, p2, "flat", 4.0); R.look(tl, p2, 1, 4.1);
      stamp("#x2", 4.65); shake(4.87); popIn("#no2", 4.85); hide("#f2f", 4.8, .3); R.pose(tl, p2, "point", 5.2);
      tl.fromTo("#x2", { rotation: -5 }, { rotation: 5, transformOrigin: "50% 50%", duration: .25, yoyo: true, repeat: 3, immediateRender: false }, 5.3);
      // 3 the promise
      swap("#s2", "#s3", 6.62);
      [1, 2, 3].forEach(n => popIn("#bd" + n, 6.55 + n * .25));
      R.breathe(tl, d3, 6.7, 3.4); stamp("#mys", 8.0); shake(8.22); R.pose(tl, d3, "point", 8.3); R.face(tl, d3, "wow", 8.3);
      tl.fromTo("#mys", { rotation: -2.5 }, { rotation: 2.5, transformOrigin: "50% 50%", duration: .35, yoyo: true, repeat: 3, ease: "sine.inOut", immediateRender: false }, 8.6);
      // 4 step one: furnaces on the windy side of the hill
      swap("#s3", "#s4", 10.255);
      { const z = zoomer("#zoom4"); go(z, { k: 1.12, x: 560, y: 740 }, 10.7, 1.4, "power1.inOut"); go(z, { k: 1, x: 480, y: 760 }, 12.3, .5, "power2.inOut"); }
      popIn("#tg4", 10.95); show("#w4", 12.35, .25); flow(".w4", 12.3, 2.4); popIn("#wd4", 12.5);
      show("#ter4", 13.2, .15);
      ["f4c", "f4b", "f4a"].forEach((f, i) => popIn("#" + f, 13.36 + i * .2));
      // 5 step two: ore and charcoal in, then light it
      swap("#s4", "#s5", 14.504);
      R.breathe(tl, s5, 14.6, 3.2); R.pose(tl, s5, { shR: 80, elR: 20 }, 15.0, .3); popIn("#or5", 15.35); popIn("#ch5", 15.95);
      $$('#s5 [id^="ar"]').filter(g => /^ar\d+$/.test(g.id)).forEach((g, i) => tl.fromTo(g, { y: -560 + i * 8, opacity: 1 }, { y: 0, opacity: 1, duration: .42, ease: "bounce.out", immediateRender: false }, 15.0 + i * .062));
      show("#afire", 16.88, .1); grow("#afire", 16.88, .1, 1, .45, 580, 836); show("#ahot", 16.9, .5); shake(16.95);
      R.pose(tl, s5, "cheer", 17.0); R.face(tl, s5, "grin", 17.0);
      // 6 step three: the wind blows over the top, air is pulled in through the pipe
      tl.set("#s5", { opacity: 0 }, 18.01); tl.set("#s6", { opacity: 1 }, 18.01); tl.set("#bfire, #bhot", { opacity: 1 }, 18.01); gsap.set("#bfire", { scale: .75, svgOrigin: "580 836" });
      show("#w6", 18.55, .25); flow(".w6", 18.4, 6, 520); popIn("#wd6", 18.7);
      { const z = zoomer("#zoom6"); go(z, { k: 1.08, x: 520, y: 740 }, 18.6, 1.0, "power2.inOut"); go(z, { k: 1.45, x: 400, y: 890 }, 20.75, .45, "power2.inOut"); go(z, { k: 1.1, x: 520, y: 740 }, 22.55, .35, "power3.out"); }
      hide("#wd6", 20.7); show("#in6", 20.8, .2); flow(".in6", 20.7, 3.6, 300); popIn("#pi6", 21.15); hide("#pi6", 22.5);
      grow("#bfire", 21.3, .75, 1, .9, 580, 836); grow("#bfire", 22.72, 1, 1.4, .4, 580, 836); stamp("#c6", 22.85); shake(23.07);
      tl.fromTo("#bhot", { opacity: 1 }, { opacity: .55, duration: .16, yoyo: true, repeat: 7, immediateRender: false }, 22.9);
      // 7 does it really work?
      swap("#s6", "#s7", 24.33);
      R.breathe(tl, e7, 24.4, 1.9); R.pose(tl, e7, "think", 24.4); R.face(tl, e7, "flat", 24.4); R.look(tl, e7, 1, 24.6); popIn("#q7", 24.55);
      tl.fromTo("#q7", { rotation: -7 }, { rotation: 7, transformOrigin: "50% 60%", duration: .35, yoyo: true, repeat: 3, ease: "sine.inOut", immediateRender: false }, 24.95);
      // 8 the test: two furnaces rebuilt, the wind comes, steel
      swap("#s7", "#s8", 26.447);
      gsap.set("#f8af, #f8bf", { opacity: 0 }); popIn("#tg8", 26.65); R.breathe(tl, a8, 26.5, 5.1); R.look(tl, a8, 1, 26.6);
      popIn("#f8a", 27.45); popIn("#f8b", 27.85); R.pose(tl, a8, "point", 27.5);
      [28.5, 28.8].forEach(t => { R.pose(tl, a8, { shR: 130, elR: 20 }, t, .14); R.pose(tl, a8, { shR: 60, elR: 10 }, t + .15, .12); });
      hide("#tg8", 29.4); show("#w8", 29.5, .2); flow(".w8", 29.4, 2.4, 560); tl.to("#f8af, #f8bf", { opacity: 1, duration: .2 }, 29.65); ["f8a", "f8b"].forEach(f => grow(`#${f}f`, 29.7, .3, 1.4, .6, 0, -112));
      { const z = zoomer("#zoom8"); go(z, { k: 1.08, x: 480, y: 790 }, 29.5, .5, "power2.inOut"); }
      stamp("#st8", 30.5); shake(30.72); popIn("#ok8", 30.85); R.pose(tl, a8, "cheer", 30.6); R.face(tl, a8, "grin", 30.6);
      // 9 the journal
      swap("#s8", "#s9", 31.72);
      flow(".w9", 31.7, 3, 160); gsap.set("#mag", { svgOrigin: "0 0" }); tl.fromTo("#mag", { scaleX: .1 }, { scaleX: 1, svgOrigin: "0 0", duration: .45, ease: "back.out(1.5)", immediateRender: false }, 31.8);
      tl.fromTo("#mag", { scale: 1, rotation: 0 }, { scale: 1.14, rotation: -3, svgOrigin: "0 0", duration: .45, ease: "power3.out", immediateRender: false }, 32.6);
      { const L = $("#ln9").getTotalLength(); gsap.set("#ln9", { strokeDasharray: L + 4, strokeDashoffset: L + 4 }); tl.fromTo("#ln9", { strokeDashoffset: L + 4 }, { strokeDashoffset: 0, duration: 1.6, ease: "none", immediateRender: false }, 32.5); }
      // 10 the ask
      swap("#s9", "#s10", 34.64);
      show("#p11", 34.7); flow(".w10", 34.6, 3.8); R.breathe(tl, dn, 34.7, 3.5); R.pose(tl, dn, "think", 34.8); R.face(tl, dn, "o", 34.8);
      popIn("#abA", 36.45); popIn("#abB", 37.52); R.pose(tl, dn, "point", 36.5); R.look(tl, dn, -1, 36.5); R.face(tl, dn, "grin", 36.5);
      // loop: the first picture again
      hide("#p11, #abA, #abB", 38.15); tl.set("#st1, #ts1", { opacity: 0 }, 38.0); tl.set("#faf, #fbf, #fcf", { scale: 1 }, 38.0); tl.set("#zoom1", { attr: { transform: "translate(0 0) scale(1)" } }, 38.0);
      R.pose(tl, s1, "stand", 37.6, .1); swap("#s10", "#s1", 38.25); show("#p1", 38.3); flow(".w1", 38.1, 1.2); tl.to("#prog b", { scaleX: 0, duration: .2 }, 38.25);

/*CAPTIONS*/
      tl.set({}, {}, END);
      window.__timelines = window.__timelines || {};
      window.__timelines["main"] = tl;
