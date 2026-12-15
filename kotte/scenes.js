      const W = window.WORDS, END = 38.9;
      const $ = s => document.querySelector(s), $$ = s => Array.from(document.querySelectorAll(s));
      const STARTS = [1.13, 3.51, 5.35, 6.17, 8.87, 9.57, 10.52, 11.52, 14.20, 15.31, 16.53, 18.28, 19.14, 20.56, 23.24, 24.47, 26.76, 28.96, 30.97, 33.17, 34.84, 37.10, 38.01];
      const opens = w => STARTS.some(t => Math.abs(t - w[1]) < 0.02);
      const mk = (p, id) => { const g = document.createElementNS("http://www.w3.org/2000/svg", "g"); if (id) g.id = id; $(p).appendChild(g); return g; };
      [[860, 450, .7], [480, 420, .5], [120, 560, .6]].forEach(([x, y, s], i) => Props.make(mk("#clouds", "cl" + i), "cloud", { x, y, s }));

      // a foot soldier facing right (feet on y=0): spear, round shield, helmet
      const soldier = x => `<g transform="translate(${x} 0)"><g class="sol"><path d="M-12 -70 L-20 0 M12 -70 L20 0" stroke="#22252C" stroke-width="12" stroke-linecap="round"/>`
        + `<path d="M40 -200 V-4" stroke="#6B4A2E" stroke-width="9" stroke-linecap="round"/><path d="M40 -232 L30 -198 H50Z" fill="#B9BEC6" class="ks"/>`
        + `<rect x="-26" y="-132" width="52" height="70" rx="12" fill="#B5532E" class="ks"/><circle cy="-152" r="22" fill="#C98B5E" class="ks"/>`
        + `<path d="M-24 -156 A24 24 0 0 1 24 -156Z" fill="#9AA0A8" class="ks"/><circle cx="26" cy="-100" r="28" fill="#FFC93C" class="ks"/><circle cx="26" cy="-100" r="8" fill="#B5532E"/></g></g>`;
      const army = (sel, gy) => { const m = mk(sel, sel.slice(1) + "m");
        const els = [-90, 130].map(x => Props.make(m, "elephant", { x, y: gy, s: .5 }));
        m.insertAdjacentHTML("beforeend", `<g transform="translate(0 ${gy})">${[270, 340, 410].map(soldier).join("")}</g>`);
        return els; };
      const el1 = army("#army1", 1000), el7 = army("#army7", 1000);

      const R = window.Rig, person = (p, o, gy) => { const c = R.make($(p), Object.assign({ y: 800 }, o)); c.o.y = gy - c.feet * c.o.s; c.apply(); return c; };
      const al = person("#dn4", { x: 220, s: 1.15, top: "shirt", bottom: "sarong", shirt: "#FFFDF7", pants: "#B5532E", hair: "elder", beard: true, mustache: true }, 1000);
      $("#sd6").innerHTML = `<g transform="translate(0 1040) scale(1.5)"><g id="so6">${soldier(0)}</g></g>`;

      const tl = gsap.timeline({ paused: true });
      const popIn = (sel, t, d = .35) => tl.fromTo(sel, { scale: 0, opacity: 0, transformOrigin: "50% 50%" }, { scale: 1, opacity: 1, duration: d, ease: "back.out(2.2)", immediateRender: false }, t);
      const show = (sel, t, d = .2) => tl.fromTo(sel, { opacity: 0 }, { opacity: 1, duration: d, immediateRender: false }, t);
      const hide = (sel, t, d = .15) => tl.to(sel, { opacity: 0, duration: d }, t);
      const stamp = (sel, t) => tl.fromTo(sel, { opacity: 0, scale: 1.9, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: .22, ease: "power3.in", immediateRender: false }, t);
      const shake = t => [14, -11, 8, -5, 3, 0].forEach((x, i) => tl.to("#cam", { x, y: -x * .5, duration: .04, ease: "none" }, t + i * .04));
      const draw = (sel, t, d) => $$(sel).forEach(p => { const L = p.getTotalLength(); gsap.set(p, { strokeDasharray: L + 4, strokeDashoffset: L + 4 }); tl.fromTo(p, { strokeDashoffset: L + 4 }, { strokeDashoffset: 0, duration: d, ease: "power1.in", immediateRender: false }, t); });
      const swap = (a, b, t) => { tl.to(a, { x: -260, opacity: 0, duration: .22, ease: "power2.in" }, t - .12);
        tl.fromTo(b, { x: 260, opacity: 0 }, { x: 0, opacity: 1, duration: .3, ease: "back.out(1.4)", immediateRender: false }, t + .06); };
      // army marches: the group slides, elephants step, soldiers bob
      const march = (sel, els, t, d, x0, x1) => { tl.fromTo(sel + "m", { x: x0 }, { x: x1, duration: d, ease: "none", immediateRender: false }, t);
        els.forEach(e => { Props.swing(tl, e, "legFL", 14, t, d, .5); Props.swing(tl, e, "legBR", 14, t, d, .5); Props.swing(tl, e, "legFR", -14, t, d, .5); Props.swing(tl, e, "legBL", -14, t, d, .5); Props.swing(tl, e, "trunk", 8, t, d, .9); });
        tl.fromTo(`${sel} .sol`, { y: 0 }, { y: -8, duration: .16, yoyo: true, repeat: Math.max(1, Math.round(d / .16)) - 1, ease: "sine.inOut", immediateRender: false }, t); };
      const cuts = [0, 3.51, 6.17, 10.52, 14.20, 20.56, 23.24, 30.97, 34.84, END];
      cuts.slice(0, -1).forEach((a, i) => tl.fromTo("#cam", { scale: 1 }, { scale: 1.035, svgOrigin: "540 760", duration: cuts[i + 1] - a, ease: "none", immediateRender: false }, a));
      tl.fromTo(".flag", { scaleX: 1 }, { scaleX: .8, transformOrigin: "0% 50%", duration: .4, yoyo: true, repeat: Math.round(END / .4) - 1, ease: "sine.inOut", immediateRender: false }, 0);
      gsap.set("#prog", { opacity: 0 }); gsap.set("#prog b", { scaleX: 0 });
      show("#prog", 14.2); hide("#prog", 20.45);
      $$("#prog b").forEach((b, i) => tl.fromTo(b, { scaleX: 0 }, { scaleX: 1, duration: .4, ease: "power2.out", immediateRender: false }, [15.31, 16.53, 18.28][i]));

      // 1 hook: an army marches on a fort that stands in the middle of a swamp (frame 0 already full)
      march("#army1", el1, 0, 3.5, 0, 30);
      popIn("#tm1", 2.3); hide("#p1", 3.3, .2);
      // 2 most forts sit on a hill... why a swamp?
      swap("#s1", "#s2", 3.51);
      popIn("#hl2", 4.6); show("#sw2", 5.35, .25); stamp("#q2", 5.5); shake(5.55);
      // 3 the teaser: that swamp still runs the whole country. How? Watch to the end
      swap("#s2", "#s3", 6.17);
      $$("#rip3 ellipse").forEach((e, i) => tl.fromTo(e, { scale: .3, opacity: 1, transformOrigin: "50% 50%" }, { scale: 4, opacity: 0, duration: 1.6, repeat: 2, ease: "power1.out", immediateRender: false }, 6.2 + i * .5));
      tl.fromTo("#q3", { y: 320, opacity: 1 }, { y: 0, opacity: 1, duration: .8, ease: "back.out(1.6)", immediateRender: false }, 6.3);
      popIn("#rt3", 7.07);
      tl.to("#q3", { rotation: 360, svgOrigin: "0 0", duration: .6, ease: "power2.inOut" }, 8.87);
      hide("#rt3", 9.4); popIn("#en3", 9.57);
      tl.fromTo("#q3", { scale: 1 }, { scale: 1.12, svgOrigin: "0 0", duration: .25, yoyo: true, repeat: 1, immediateRender: false }, 9.6);
      // 4 this is Kotte, built 600+ years ago by Alakeshvara: walls rise on the island
      swap("#s3", "#s4", 10.52);
      tl.fromTo("#pin4", { y: -300, opacity: 1 }, { y: 0, opacity: 1, duration: .4, ease: "bounce.out", immediateRender: false }, 10.6); popIn("#kt4", 10.75);
      R.breathe(tl, al, 10.5, 3.7); popIn("#al4", 11.6); popIn("#yr4", 12.3);
      R.pose(tl, al, "point", 12.6); R.face(tl, al, "grin", 12.6);
      for (let i = 0; i < 8; i++) tl.fromTo("#wb" + i, { y: -400, opacity: 1 }, { y: 0, opacity: 1, duration: .3, ease: "bounce.out", immediateRender: false }, 12.9 + i * .13);
      // 5 the map: a triangle, marsh on two sides, a moat on the third, stone walls
      swap("#s4", "#s5", 14.20);
      draw("#tr5", 14.2, .9); popIn("#tg5", 14.4);
      show("#mw5", 15.31, .3); hide("#tg5", 15.2); popIn("#sw5a", 15.4); popIn("#sw5b", 15.55);
      show("#mo5", 16.53, .05); draw("#mo5 path", 16.53, .7); popIn("#mo5t", 16.7);
      show("#wl5", 18.28, .2); hide("#tr5", 18.3); popIn("#wl5t", 18.35); shake(18.35);
      hide("#wl5t, #mo5t, #sw5a, #sw5b", 19.05); stamp("#jd5", 19.14); shake(19.2);
      // 6 an army can't cross a swamp easily: the soldier sinks
      swap("#s5", "#s6", 20.56);
      tl.fromTo("#so6", { x: 160 }, { x: 330, duration: 1.0, ease: "none", immediateRender: false }, 20.6);
      tl.fromTo("#so6 .sol", { y: 0 }, { y: -8, duration: .16, yoyo: true, repeat: 5, ease: "sine.inOut", immediateRender: false }, 20.6);
      tl.to("#so6", { y: 95, duration: .9, ease: "power2.in" }, 21.6);
      stamp("#x6", 22.2); popIn("#no6", 22.35); shake(22.3);
      // 7 an invasion came... and stopped in front of Kotte; Kotte became the capital; then time passes
      swap("#s6", "#s7", 23.24);
      march("#army7", el7, 23.24, 1.2, -480, 0); stamp("#at7", 23.35);
      hide("#at7", 24.4); stamp("#x7", 24.6); shake(24.65); popIn("#st7", 25.1);
      tl.fromTo("#army7m", { x: 0 }, { x: -40, duration: .5, ease: "power2.out", immediateRender: false }, 25.1);
      hide("#st7, #x7", 26.6); popIn("#cr7", 26.8); popIn("#cp7", 27.0);
      tl.fromTo("#cr7", { y: 0 }, { y: -14, duration: .3, yoyo: true, repeat: 5, ease: "sine.inOut", immediateRender: false }, 27.2);
      hide("#cr7, #cp7, #army7", 28.96, .3); hide("#fort7", 29.0, .8); show("#ruin7", 29.0, .8); popIn("#td7", 29.9);
      // 8 today, in the middle of the Diyawanna swamp: Parliament
      swap("#s7", "#s9", 30.97);
      popIn("#dy9", 31.1); popIn("#q9", 31.9);
      tl.fromTo("#q9", { scale: 1 }, { scale: 1.15, svgOrigin: "0 0", duration: .25, yoyo: true, repeat: 3, immediateRender: false }, 32.2);
      hide("#q9", 33.0, .1);
      tl.fromTo("#pa9", { scaleY: 0, opacity: 1, transformOrigin: "50% 100%" }, { scaleY: 1, opacity: 1, duration: .45, ease: "back.out(1.8)", immediateRender: false }, 33.1);
      stamp("#pl9", 33.2); shake(33.3);
      // 9 the ask over the first picture; the army walks back to its frame-0 spot (loop)
      swap("#s9", "#s1", 34.84); tl.set("#tm1", { opacity: 0 }, 34.7);
      show("#p11", 34.95); popIn("#abA", 37.10); popIn("#abB", 38.01);
      march("#army1", el1, 34.84, END - 34.84, -220, 0);
      hide("#p11, #abA, #abB", 38.68, .12); show("#p1", 38.7, .12);

/*CAPTIONS*/
      tl.set({}, {}, END);
      window.__timelines = window.__timelines || {};
      window.__timelines["main"] = tl;
