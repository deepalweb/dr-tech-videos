      const W = window.WORDS, END = 39.06;
      const $ = s => document.querySelector(s), $$ = s => Array.from(document.querySelectorAll(s));
      const STARTS = [1.52, 3.45, 6.0, 7.55, 9.84, 13.44, 16.85, 19.04, 20.79, 24.01, 25.88, 28.0, 28.54, 30.8, 32.77, 34.54, 37.0, 38.13];
      const opens = w => STARTS.some(t => Math.abs(t - w[1]) < 0.06);
      const mk = (p, id) => { const g = document.createElementNS("http://www.w3.org/2000/svg", "g"); if (id) g.id = id; $(p).appendChild(g); return g; };
      [[860, 420, .7], [560, 360, .5], [140, 330, .6]].forEach(([x, y, s], i) => Props.make(mk("#clouds", "cl" + i), "cloud", { x, y, s }));

      const TL = gsap.timeline({ paused: true });
      // scene cues were laid on the first voice; M() moves them onto this voice's phrase starts (exact, one clip per phrase)
      const OLD = [0, 1.32, 3.06, 5.36, 6.64, 8.4, 11.24, 12.43, 14.06, 16.06, 17.52, 20.2, 22.0, 23.8, 26.6, 28.48, 30.12, 32.46], NEW = [0, 1.52, 3.45, 6.0, 7.55, 9.84, 13.44, 16.85, 19.04, 20.79, 24.01, 25.88, 28.0, 28.54, 30.8, 32.77, 34.54, 37.0];
      const M = t => { for (let i = 0; i < OLD.length - 1; i++) if (t <= OLD[i + 1]) return NEW[i] + (t - OLD[i]) * (NEW[i + 1] - NEW[i]) / (OLD[i + 1] - OLD[i]);
        return NEW[NEW.length - 1] + t - OLD[OLD.length - 1]; };
      const tl = { fromTo: (a, b, c, t) => TL.fromTo(a, b, c, M(t)), to: (a, b, t) => TL.to(a, b, M(t)), set: (a, b, t) => TL.set(a, b, M(t)) };
      const popIn = (sel, t, d = .35) => tl.fromTo(sel, { scale: 0, opacity: 0, transformOrigin: "50% 50%" }, { scale: 1, opacity: 1, duration: d, ease: "back.out(2.2)", immediateRender: false }, t);
      const show = (sel, t, d = .2) => tl.fromTo(sel, { opacity: 0 }, { opacity: 1, duration: d, immediateRender: false }, t);
      const hide = (sel, t, d = .15) => tl.to(sel, { opacity: 0, duration: d }, t);
      const stamp = (sel, t) => tl.fromTo(sel, { opacity: 0, scale: 1.9, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: .22, ease: "power3.in", immediateRender: false }, t);
      const shake = t => [14, -11, 8, -5, 3, 0].forEach((x, i) => tl.to("#cam", { x, y: -x * .5, duration: .04, ease: "none" }, t + i * .04));
      const swap = (a, b, t) => { tl.to(a, { x: -260, opacity: 0, duration: .22, ease: "power2.in" }, t - .12);
        tl.fromTo(b, { x: 260, opacity: 0 }, { x: 0, opacity: 1, duration: .3, ease: "back.out(1.4)", immediateRender: false }, t + .06); };
      const cuts = [0, NEW[5], NEW[8], NEW[11], END - .45, END];
      cuts.slice(0, -1).forEach((a, i) => TL.fromTo("#cam", { scale: 1 }, { scale: 1.04, svgOrigin: "540 760", duration: cuts[i + 1] - a, ease: "none", immediateRender: false }, a));
      gsap.set("#prog", { opacity: 0 });
      // steam from every chimney, all the time
      ["a", "b", "c"].forEach(p => [0, 1, 2].forEach(i => tl.fromTo(`#${p}s${i}`, { x: 0, y: 0, scale: .6, opacity: .9, transformOrigin: "50% 50%" },
        { x: -40, y: -110, scale: 1.9, opacity: 0, duration: .9, ease: "power1.out", repeat: Math.ceil(END / .9), immediateRender: false }, i * .3)));
      // turn the train to face along a track segment (flipped when it runs left)
      const face = (r, dx, dy, t, d = .15) => { const left = dx < 0;
        tl.to(r, { scaleX: left ? -1 : 1, rotation: left ? Math.atan2(-dy, -dx) * 180 / Math.PI : Math.atan2(dy, dx) * 180 / Math.PI, svgOrigin: "0 0", duration: d }, t); };
      gsap.set("#tr1", { x: 150, y: 1000 }); gsap.set("#tr1r", { scale: 1.5, svgOrigin: "0 0" }); gsap.set("#hl2", { y: 450 });

      // 1 hook: hill after hill rises in front of a small train
      tl.fromTo("#tr1", { x: 150, y: 1000 }, { x: 300, y: 995, duration: 1.3, ease: "none", immediateRender: false }, 0);
      tl.fromTo("#hl2", { y: 450 }, { y: 0, duration: .5, ease: "back.out(1.6)", immediateRender: false }, .35); shake(.6);
      tl.to("#tr1r", { scale: 1, svgOrigin: "0 0", duration: .8, ease: "power2.inOut" }, .5);
      // can it climb? it strains and rocks
      popIn("#q1a", 1.4); tl.fromTo("#tr1", { x: 300 }, { x: 286, duration: .12, yoyo: true, repeat: 9, ease: "sine.inOut", immediateRender: false }, 1.5);
      hide("#q1a", 2.9);
      // round and round up the slope: the track draws and the train follows it
      const ZZ = [[300, 995], [860, 975], [430, 875], [880, 775], [520, 685], [820, 600], [700, 520]];
      const lens = ZZ.slice(1).map((p, i) => Math.hypot(p[0] - ZZ[i][0], p[1] - ZZ[i][1])), tot = lens.reduce((a, b) => a + b);
      tl.fromTo("#trk1", { strokeDashoffset: 1 }, { strokeDashoffset: 0, duration: 2.1, ease: "none", immediateRender: false }, 3.06);
      let t = 3.1;
      ZZ.slice(1).forEach((p, i) => { const d = 2.2 * lens[i] / tot, q = ZZ[i];
        face("#tr1r", p[0] - q[0], p[1] - q[1], t - .05);
        tl.fromTo("#tr1", { x: q[0], y: q[1] }, { x: p[0], y: p[1], duration: d, ease: "none", immediateRender: false }, t); t += d; });
      hide("#p1", 4.5, .2);
      // ...but a secret waits at the very top
      show("#gl1", 5.36, .3); tl.fromTo("#gl1", { scale: 1 }, { scale: 1.18, transformOrigin: "50% 50%", duration: .4, yoyo: true, repeat: 6, ease: "sine.inOut", immediateRender: false }, 5.5);
      popIn("#q1", 5.4); popIn("#en1", 5.6);
      tl.fromTo("#q1", { rotation: 0 }, { rotation: 360, svgOrigin: "0 0", duration: .6, ease: "power2.inOut", immediateRender: false }, 7.4);
      // 2 1893: Pattipola station opens; 1,897 m above the sea; the highest station
      swap("#s1", "#s2", 8.40); popIn("#yr2", 8.5);
      gsap.set("#tr2", { x: -300, y: 990 });
      tl.fromTo("#tr2", { x: -300, y: 990 }, { x: 560, y: 990, duration: 1.0, ease: "power2.out", immediateRender: false }, 8.45);
      tl.fromTo("#bd2", { y: 0 }, { y: -12, duration: .15, yoyo: true, repeat: 1, immediateRender: false }, 9.0);
      show("#gg2", 11.24, .15); tl.fromTo("#gf2", { attr: { y: 988, height: 0 } }, { attr: { y: 452, height: 536 }, duration: .9, ease: "power2.out", immediateRender: false }, 11.3);
      popIn("#m2", 11.9); hide("#yr2", 12.3);
      // the 1,897 m line runs 3 s in this voice: pulse the gauge and its tag so the picture keeps moving
      TL.fromTo("#gg2", { scale: 1 }, { scale: 1.08, svgOrigin: "895 1000", duration: .25, yoyo: true, repeat: 3, immediateRender: false }, 14.6);
      TL.fromTo("#m2", { y: 0 }, { y: -22, duration: .2, yoyo: true, repeat: 3, immediateRender: false }, 15.3);
      popIn("#md2", 12.43, .45); stamp("#hi2", 12.7);
      tl.fromTo("#md2", { rotation: 0 }, { rotation: 8, svgOrigin: "0 0", duration: .2, yoyo: true, repeat: 3, immediateRender: false }, 13.2);
      // 3 how cold? Horton Plains: 5 °C nights, frost in February
      swap("#s2", "#s3", 14.06); popIn("#q3", 14.2);
      tl.fromTo("#q3", { scale: 1 }, { scale: 1.12, svgOrigin: "0 0", duration: .25, yoyo: true, repeat: 3, immediateRender: false }, 14.7);
      hide("#q3", 15.9); show("#nt3, #st3", 16.06, .4); popIn("#hp3", 16.3);
      tl.fromTo("#tm3", { attr: { y: 500, height: 420 } }, { attr: { y: 840, height: 80 }, duration: .7, ease: "power2.inOut", immediateRender: false }, 16.7);
      stamp("#dg3", 17.0); popIn("#fe3", 17.55);
      for (let i = 0; i < 12; i++) popIn("#fr" + i, 17.7 + i * .12, .25);
      tl.fromTo("[id^=fr]", { rotation: 0 }, { rotation: 45, svgOrigin: "0 0", duration: 1, ease: "none", immediateRender: false }, 19.2);
      popIn("#ic3", 19.05);
      // 4 does the train stop here? no!
      swap("#s3", "#s4", 20.20);
      gsap.set("#tr4", { x: 440, y: 792 }); popIn("#q4", 20.5);
      hide("#q4", 21.9); stamp("#no4", 22.0); shake(22.05);
      hide("#no4", 23.6);
      tl.fromTo("#tr4", { x: 440, y: 792 }, { x: 600, y: 792, duration: .6, ease: "power1.in", immediateRender: false }, 23.8);
      face("#tr4r", 220, -160, 24.35, .25);
      tl.fromTo("#tr4", { x: 600, y: 792 }, { x: 790, y: 654, duration: 1.6, ease: "power1.out", immediateRender: false }, 24.4);
      // the real top is not the station... it is the summit just past it
      popIn("#hs4", 26.65); stamp("#x4", 27.9);
      hide("#hs4, #x4", 28.4); popIn("#sm4", 28.5, .45); stamp("#ok4", 29.3);
      tl.fromTo("#sm4", { scale: 1 }, { scale: 1.06, svgOrigin: "0 0", duration: .3, yoyo: true, repeat: 1, immediateRender: false }, 29.0);
      // 5 the ask over the first picture; the train chugs back to its frame-0 spot (loop)
      tl.set("#tr1", { x: 30, y: 1000 }, 30.0); tl.set("#tr1r", { scale: 1.5, scaleX: 1.5, rotation: 0, svgOrigin: "0 0" }, 30.0);
      tl.set("#trk1", { strokeDashoffset: 1 }, 30.0); tl.set("#gl1, #q1, #en1, #q1a", { opacity: 0 }, 30.0); tl.set("#hl2", { y: 450 }, 30.0);
      // 5 the ask: the train runs over the summit into the misty Pattipola tunnel; A/B cards
      const A = NEW[16];
      TL.to("#hs4, #x4, #ok4", { opacity: 0, duration: .15 }, A - .1); TL.fromTo("#p11", { opacity: 0 }, { opacity: 1, duration: .2, immediateRender: false }, A + .2);
      TL.fromTo("#mist4", { opacity: 0, x: -40 }, { opacity: 1, x: 40, duration: END - A, ease: "none", immediateRender: false }, A);
      TL.to("#tr4r", { rotation: Math.atan2(180, 300) * 180 / Math.PI, svgOrigin: "0 0", duration: .3 }, A + .1);
      TL.fromTo("#tr4", { x: 790, y: 654 }, { x: 985, y: 741, duration: 1.7, ease: "power1.in", immediateRender: false }, A + .15);
      TL.to("#tr4", { opacity: 0, duration: .35 }, A + 1.7);
      [["#abA", 37.25], ["#abB", 38.18]].forEach(([q, t]) => TL.fromTo(q, { scale: 0, opacity: 0, transformOrigin: "50% 50%" }, { scale: 1, opacity: 1, duration: .35, ease: "back.out(2.2)", immediateRender: false }, t));
      // last half-second: cut back to the opening picture so the replay is seamless
      TL.to("#s4", { x: -260, opacity: 0, duration: .22, ease: "power2.in" }, END - .5);
      TL.fromTo("#s1", { x: 260, opacity: 0 }, { x: 0, opacity: 1, duration: .3, ease: "back.out(1.4)", immediateRender: false }, END - .4);
      TL.fromTo("#tr1", { x: 130 }, { x: 150, duration: .45, ease: "none", immediateRender: false }, END - .45);
      TL.to("#p11, #abA, #abB", { opacity: 0, duration: .12 }, END - .3); TL.fromTo("#p1", { opacity: 0 }, { opacity: 1, duration: .12, immediateRender: false }, END - .25);
      // the tea rows and pines in the lower half drift slowly; they move exactly one pattern width, so the loop matches
      TL.fromTo("#tea", { x: 0 }, { x: -400, duration: END, ease: "none", immediateRender: false }, 0);
      TL.fromTo("#pines", { x: 0 }, { x: -540, duration: END, ease: "none", immediateRender: false }, 0);

/*CAPTIONS*/
      TL.set({}, {}, END);
      window.__timelines = window.__timelines || {};
      window.__timelines["main"] = TL;
