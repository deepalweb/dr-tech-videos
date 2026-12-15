      const W = window.WORDS, END = 44.2;
      const $ = s => document.querySelector(s), $$ = s => Array.from(document.querySelectorAll(s));
      const STARTS = [3.13, 4.88, 7.18, 8.59, 9.38, 11.54, 12.15, 13.8, 16.63, 18.24, 18.9, 20.67, 22.58, 23.15, 24.25, 25.32, 27.56, 29.35, 30.91, 32.87, 34.96, 37.19, 38.85, 40.05, 41.23, 42.31];
      const opens = w => STARTS.some(t => Math.abs(t - w[1]) < 0.02);
      const mk = (p, id) => { const g = document.createElementNS("http://www.w3.org/2000/svg", "g"); if (id) g.id = id; $(p).appendChild(g); return g; };
      [[860, 470, .7], [420, 440, .55], [170, 620, .6]].forEach(([x, y, s], i) => Props.make(mk("#clouds", "cl" + i), "cloud", { x, y, s }));
      ["a", "b"].forEach(p => [[800, 640, .55], [880, 630, .7], [970, 640, .6], [1050, 635, .72]].forEach(([x, y, s]) => Props.make($("#" + p + "trees"), "tree", { x, y, s })));
      [[60, 900, .7], [160, 830, .6], [520, 800, .6], [640, 780, .7], [780, 760, .6], [900, 730, .75], [1020, 700, .7]].forEach(([x, y, s]) => Props.make($("#tr4"), "tree", { x, y, s }));
      [[90, 1010, 1], [860, 1010, 1.1], [1010, 1010, .9]].forEach(([x, y, s]) => Props.make($("#tr5"), "tree", { x, y, s }));
      const rc = [[470, 480, 1], [700, 450, 1.15], [920, 480, 1]].map(([x, y, s]) => Props.make($("#rc"), "cloud", { x, y, s }));
      $("#laid").innerHTML = [0, 1, 2, 3].map(i => `<g id="lp${i}" class="ph"><path d="M${120 + i * 200} 1048 H${300 + i * 200}" stroke="#22252C" stroke-width="56"/><path d="M${120 + i * 200} 1048 H${300 + i * 200}" stroke="#C9CED6" stroke-width="44"/><rect x="${286 + i * 200}" y="1014" width="26" height="68" rx="6" fill="#5B616C" stroke="#22252C" stroke-width="5"/></g>`).join("");
      const ele = Props.make($("#ele"), "elephant", { x: 1160, y: 1016, s: 1, flip: true });
      Props.make($("#pot7"), "pot", { x: 422, y: 1042, s: 1.1 });
      const R = window.Rig, person = (p, o, gy) => { const c = R.make($(p), Object.assign({ y: 800 }, o)); c.o.y = gy - c.feet * c.o.s; c.apply(); return c; };
      const saree = { top: "tshirt", bottom: "saree", shirt: "#4CB86A", pants: "#E8453C", trim: "#FFC93C", hair: "bun", earrings: true };
      const kid = { age: "kid", top: "tshirt", bottom: "shorts", shirt: "#FFC93C", pants: "#3D8BD9", hair: "short", flip: true };
      const wm = person("#wm", Object.assign({ x: 210, s: 1.25 }, saree), 1060);
      const br = person("#br", { x: 750, s: 1.25, flip: true, skin: "#F0C8A0", top: "tie", bottom: "trousers", shirt: "#FFFDF7", pants: "#B58A52", trim: "#3D8BD9", hair: "cap", capCol: "#F2C98A", mustache: true }, 1060);
      const d3 = person("#dn3", Object.assign({ x: 720, s: 1.2 }, kid), 1080);
      const wm7 = person("#wm7", Object.assign({ x: 720, s: 1.45, flip: true }, saree), 1062);
      const dn = person("#dn", Object.assign({ x: 800, s: 1.2 }, kid), 1070);

      const tl = gsap.timeline({ paused: true });
      const popIn = (sel, t, d = .35) => tl.fromTo(sel, { scale: 0, opacity: 0, transformOrigin: "50% 50%" }, { scale: 1, opacity: 1, duration: d, ease: "back.out(2.2)", immediateRender: false }, t);
      const show = (sel, t, d = .2) => tl.fromTo(sel, { opacity: 0 }, { opacity: 1, duration: d, immediateRender: false }, t);
      const hide = (sel, t, d = .15) => tl.to(sel, { opacity: 0, duration: d }, t);
      const stamp = (sel, t) => tl.fromTo(sel, { opacity: 0, scale: 1.9, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: .22, ease: "power3.in", immediateRender: false }, t);
      const shake = t => [14, -11, 8, -5, 3, 0].forEach((x, i) => tl.to("#cam", { x, y: -x * .5, duration: .04, ease: "none" }, t + i * .04));
      const flow = (sel, t, d, v = 260) => tl.fromTo(sel, { strokeDashoffset: 0 }, { strokeDashoffset: -v * d, duration: d, ease: "none", immediateRender: false }, t);
      const swap = (a, b, t) => { tl.to(a, { x: -260, opacity: 0, duration: .22, ease: "power2.in" }, t - .12);
        tl.fromTo(b, { x: 260, opacity: 0 }, { x: 0, opacity: 1, duration: .3, ease: "back.out(1.4)", immediateRender: false }, t + .06); };
      const cuts = [0, 4.88, 7.18, 11.54, 18.24, 22.58, 27.56, 30.91, 34.96, 38.85, 43.45, END];
      cuts.slice(0, -1).forEach((a, i) => tl.fromTo("#cam", { scale: 1 }, { scale: 1.04, svgOrigin: "500 760", duration: cuts[i + 1] - a, ease: "none", immediateRender: false }, a));
      [0, 1, 2].forEach(i => tl.fromTo("#cl" + i, { x: -30 }, { x: 60 + i * 20, duration: END, ease: "none" }, 0));
      flow("#under", 0, END, 200);
      gsap.set("#prog b", { scaleX: 0 });
      $$("#prog b").forEach((b, i) => tl.fromTo(b, { scaleX: 0 }, { scaleX: 1, duration: .4, ease: "power2.out", immediateRender: false }, [11.54, 18.24, 22.58, 34.96][i]));

      // 1 hook: water runs 40 km downhill, no pump
      flow("#aflow", 0, 4.9); tl.fromTo("#awave", { x: -14 }, { x: 14, duration: .7, yoyo: true, repeat: 5, ease: "sine.inOut" }, 0);
      // camera rides with the water: reservoir -> down the pipe -> Colombo -> wide for the pump gag
      { const v = { k: 1, x: 480, y: 760 }, ap = () => $("#zoom1").setAttribute("transform", `translate(${480 - v.k * v.x} ${760 - v.k * v.y}) scale(${v.k})`);
        tl.to(v, { k: 1.5, x: 700, y: 680, duration: .45, ease: "power3.out", onUpdate: ap }, .45);
        tl.to(v, { x: 310, y: 860, duration: 1.1, ease: "power2.inOut", onUpdate: ap }, 1.25);
        tl.to(v, { k: 1, x: 480, y: 760, duration: .35, ease: "power2.out", onUpdate: ap }, 2.5); }
      popIn("#t40", 2.75); popIn("#pump", 2.9, .25); stamp("#xp", 3.15); shake(3.38);
      hide("#p1", 4.7);
      // 2 wells for everyone
      swap("#s1", "#s2", 4.88);
      popIn("#tb", 5.0); tl.fromTo("#rope", { y: 112 }, { y: 30, duration: .9, yoyo: true, repeat: 1, ease: "sine.inOut", immediateRender: false }, 4.95);
      R.breathe(tl, wm, 4.9, 2.2); R.breathe(tl, br, 4.9, 2.2); R.pose(tl, wm, "point", 5.2); R.look(tl, br, -1, 5); R.pose(tl, br, "think", 5.7); R.face(tl, wm, "smile", 5);
      // 3 the promise
      swap("#s2", "#s3", 7.18);
      [1, 2, 3].forEach(n => popIn("#bd" + n, 7.15 + n * .3));
      R.breathe(tl, d3, 7.2, 4.2); stamp("#mys", 8.6); shake(8.82); R.pose(tl, d3, "point", 8.9); R.face(tl, d3, "wow", 8.9);
      tl.fromTo("#mys", { rotation: -2.5 }, { rotation: 2.5, transformOrigin: "50% 50%", duration: .35, yoyo: true, repeat: 5, ease: "sine.inOut", immediateRender: false }, 9.3);
      // 4 step one: dam + rain
      swap("#s3", "#s4", 11.54);
      popIn("#n82", 12.15);
      tl.fromTo("#lvl", { y: 330 }, { y: 330, duration: .01, immediateRender: false }, 11.4);
      tl.fromTo("#dam", { y: 400 }, { y: 0, duration: 1.0, ease: "steps(6)", immediateRender: false }, 13.8); tl.set("#dam", { y: 400 }, 11.3); shake(14.8);
      popIn("#tl", 15.05);
      tl.fromTo("#rc", { y: -260, opacity: 0 }, { y: 0, opacity: 1, duration: .6, ease: "power2.out", immediateRender: false }, 15.5); tl.set("#rc", { opacity: 0 }, 11.3); hide("#n82", 15.4);
      show("#rain", 16.2); tl.fromTo("#rain", { y: 0 }, { y: 130, x: -30, duration: .34, repeat: 5, ease: "none", immediateRender: false }, 16.2);
      tl.to("#lvl", { y: 0, duration: 1.6, ease: "power1.inOut" }, 16.5);
      // 5 step two: pipes + elephant
      swap("#s4", "#s5", 18.24);
      popIn("#sg5", 18.5);
      [0, 1, 2, 3].forEach(i => tl.fromTo("#lp" + (3 - i), { y: -160, opacity: 0 }, { y: 0, opacity: 1, duration: .28, ease: "bounce.out", immediateRender: false }, 18.85 + i * .3));
      Props.walk(tl, ele, 20.1, 2.4, -760); Props.swing(tl, ele, "ear", 12, 20.1, 2.4, .6); Props.swing(tl, ele, "tail", 16, 20.1, 2.4, .5); Props.swing(tl, ele, "trunk", 9, 20.1, 2.4, .8);
      tl.set("#drag", { x: 980 }, 18); tl.fromTo("#drag", { x: 980 }, { x: 220, duration: 2.4, ease: "none", immediateRender: false }, 20.1);
      // 6 step three: high to low, the water runs by itself
      swap("#s5", "#s6", 22.58);
      { const L = $("#bfill").getTotalLength(); gsap.set("#bfill", { strokeDasharray: L + 30, strokeDashoffset: L + 30 }); gsap.set("#bflow", { opacity: 0 });
        tl.fromTo("#bfill", { strokeDashoffset: L + 30 }, { strokeDashoffset: 0, duration: 1.3, ease: "power1.in", immediateRender: false }, 25.35); }
      popIn("#th", 23.15); popIn("#tlo", 24.25); popIn("#garr", 25.3); tl.fromTo("#garr", { x: 22 }, { x: -22, duration: .3, yoyo: true, repeat: 5, ease: "sine.inOut", immediateRender: false }, 25.65);
      show("#bflow", 26.6); flow("#bflow", 26.6, 1);
      tl.fromTo("#bcity", { scaleY: 1 }, { scaleY: 1.06, svgOrigin: "150 1000", duration: .15, yoyo: true, repeat: 3, immediateRender: false }, 26.7);
      // 7 1886: the tap runs
      swap("#s6", "#s7", 27.56);
      popIn("#n86", 27.7); R.breathe(tl, wm7, 27.6, 3.2); R.pose(tl, wm7, "think", 27.7); show("#strm", 29.2, .1); flow("#strmf", 29.2, 1.8);
      R.pose(tl, wm7, "cheer", 29.4); R.face(tl, wm7, "open", 29.4);
      // 8 140 years later
      swap("#s7", "#s8", 30.91); flow("#f8", 30.9, 4.1);
      { const c = { v: 0 }; tl.fromTo(c, { v: 0 }, { v: 140, duration: 1.2, ease: "power1.out", immediateRender: false, onUpdate: () => { $("#cnt").textContent = Math.round(c.v); } }, 30.95); }
      $$(".tw").forEach((e, i) => { tl.set(e, { y: 520 }, 30.6); tl.fromTo(e, { y: 520 }, { y: 0, duration: .45, ease: "back.out(1.3)", immediateRender: false }, 31.5 + i * .33); });
      tl.fromTo("#cnt", { scale: 1 }, { scale: 1.1, transformOrigin: "0% 100%", duration: .2, yoyo: true, repeat: 1, immediateRender: false }, 33.6);
      // 9 twist: Kalatuwawa wasn't English
      swap("#s8", "#s9", 34.96);
      popIn("#c1", 34.95); popIn("#c2", 35.3); popIn("#e1", 35.6); stamp("#e2", 36.1); shake(36.32);
      stamp("#ind", 37.2); shake(37.42); tl.fromTo("#c2", { rotation: -2 }, { rotation: 2, transformOrigin: "50% 50%", duration: .3, yoyo: true, repeat: 3, ease: "sine.inOut", immediateRender: false }, 37.4);
      // 10 the ask
      swap("#s9", "#s10", 38.85);
      show("#p10", 38.95); popIn("#i1", 39.4); popIn("#i2", 40.05); R.breathe(tl, dn, 38.9, 4.5); R.pose(tl, dn, "think", 39); R.face(tl, dn, "o", 39);
      popIn("#abA", 41.23); popIn("#abB", 42.31); R.pose(tl, dn, "point", 41.3); R.look(tl, dn, -1, 41.3); R.face(tl, dn, "grin", 41.3);
      // loop: the hook picture again
      hide("#p10, #abA, #abB", 43.35); tl.set("#t40, #pump, #xp", { opacity: 0 }, 43.2); swap("#s10", "#s1", 43.45); show("#p1", 43.5); flow("#aflow", 43.45, .75);
      tl.to("#prog b", { scaleX: 0, duration: .2 }, 43.45);

/*CAPTIONS*/
      tl.set({}, {}, END);
      window.__timelines = window.__timelines || {};
      window.__timelines["main"] = tl;
