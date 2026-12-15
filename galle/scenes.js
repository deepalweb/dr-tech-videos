      const W = window.WORDS, END = 31.3;
      const $ = s => document.querySelector(s), $$ = s => Array.from(document.querySelectorAll(s));
      const STARTS = [1.82, 2.62, 4.75, 6.52, 8.42, 9.46, 11.08, 13.72, 14.99, 15.49, 16.04, 17.34, 19.11, 20.36, 23.04, 25.17, 27.16, 29.63];
      const opens = w => STARTS.some(t => Math.abs(t - w[1]) < 0.02);
      const mk = (p, id) => { const g = document.createElementNS("http://www.w3.org/2000/svg", "g"); if (id) g.id = id; $(p).appendChild(g); return g; };
      [[860, 420, .7], [560, 380, .5], [140, 330, .6]].forEach(([x, y, s], i) => Props.make(mk("#clouds", "cl" + i), "cloud", { x, y, s }));

      const tl = gsap.timeline({ paused: true });
      const popIn = (sel, t, d = .35) => tl.fromTo(sel, { scale: 0, opacity: 0, transformOrigin: "50% 50%" }, { scale: 1, opacity: 1, duration: d, ease: "back.out(2.2)", immediateRender: false }, t);
      const show = (sel, t, d = .2) => tl.fromTo(sel, { opacity: 0 }, { opacity: 1, duration: d, immediateRender: false }, t);
      const hide = (sel, t, d = .15) => tl.to(sel, { opacity: 0, duration: d }, t);
      const stamp = (sel, t) => tl.fromTo(sel, { opacity: 0, scale: 1.9, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: .22, ease: "power3.in", immediateRender: false }, t);
      const shake = t => [14, -11, 8, -5, 3, 0].forEach((x, i) => tl.to("#cam", { x, y: -x * .5, duration: .04, ease: "none" }, t + i * .04));
      const swap = (a, b, t) => { tl.to(a, { x: -260, opacity: 0, duration: .22, ease: "power2.in" }, t - .12);
        tl.fromTo(b, { x: 260, opacity: 0 }, { x: 0, opacity: 1, duration: .3, ease: "back.out(1.4)", immediateRender: false }, t + .06); };
      const cuts = [0, 8.42, 13.72, 17.34, 27.16, END];
      cuts.slice(0, -1).forEach((a, i) => tl.fromTo("#cam", { scale: 1 }, { scale: 1.04, svgOrigin: "540 760", duration: cuts[i + 1] - a, ease: "none", immediateRender: false }, a));
      gsap.set("#prog", { opacity: 0 });

      // 1 hook: the tsunami is already towering over Galle at frame 0, then crashes
      tl.fromTo("#wave1", { x: 0 }, { x: 150, duration: 1.75, ease: "power1.in", immediateRender: false }, 0);
      tl.to("#wave1", { x: 380, scaleY: .25, opacity: 0, svgOrigin: "100 1000", duration: .45, ease: "power2.in" }, 1.75); shake(1.8);
      tl.fromTo("#fl1", { y: 130, opacity: 0 }, { y: 0, opacity: 1, duration: .5, ease: "power2.out", immediateRender: false }, 1.8);
      stamp("#tc1", 1.9); tl.to("#ck1", { y: 30, rotation: -7, svgOrigin: "680 1000", opacity: .35, duration: .6 }, 2.0);
      stamp("#tn1", 2.75); tl.to("#h1", { x: 140, rotation: 28, svgOrigin: "875 1000", opacity: 0, duration: .8, ease: "power1.in" }, 2.9);
      tl.to("#h2", { x: 140, rotation: 22, svgOrigin: "1005 1000", opacity: 0, duration: .8, ease: "power1.in" }, 3.15); shake(3.3);
      hide("#tc1, #tn1", 4.2); tl.to("#fl1", { y: 130, opacity: 0, duration: .8, ease: "power1.in" }, 4.2); hide("#p1", 4.55, .2);
      // ...but one thing stood: the fort glows, a question, "watch to the end"
      show("#gl1", 4.75, .3); tl.fromTo("#gl1", { scale: 1 }, { scale: 1.15, transformOrigin: "50% 50%", duration: .4, yoyo: true, repeat: 7, ease: "sine.inOut", immediateRender: false }, 4.9);
      tl.fromTo("#fort1", { y: 0 }, { y: -10, duration: .2, yoyo: true, repeat: 1, immediateRender: false }, 4.8);
      popIn("#q1", 5.3); popIn("#en1", 6.6);
      tl.fromTo("#q1", { rotation: 0 }, { rotation: 360, svgOrigin: "0 0", duration: .6, ease: "power2.inOut", immediateRender: false }, 7.4);
      // 2 Galle Fort: Portuguese, then the Dutch made it strong with stone and coral
      swap("#s1", "#s2", 8.42); popIn("#gf2", 8.55);
      popIn("#fp2", 9.5); tl.fromTo("#fp2", { rotation: 0 }, { rotation: -3, svgOrigin: "0 0", duration: .3, yoyo: true, repeat: 3, immediateRender: false }, 9.9);
      hide("#fp2", 11.0, .1); popIn("#fd2", 11.1);
      for (let i = 0; i < 12; i++) tl.fromTo("#bk" + i, { y: -500, opacity: 1 }, { y: 0, opacity: 1, duration: .3, ease: "bounce.out", immediateRender: false }, 11.25 + i * .09);
      popIn("#gr2", 12.1); popIn("#co2", 12.7);
      // 3 the map: 14 bastions; Sun, Moon, Star
      swap("#s2", "#s3", 13.72); stamp("#n3", 13.8);
      for (let i = 0; i < 14; i++) popIn("#b" + i, 13.95 + i * .065, .25);
      hide("#n3", 14.9); popIn("#ic0", 14.99); popIn("#is3", 15.05);
      tl.fromTo("#ic0", { rotation: 0 }, { rotation: 90, svgOrigin: "0 0", duration: 2.3, ease: "none", immediateRender: false }, 15.0);
      popIn("#ic1", 15.49); popIn("#ms3", 15.55); popIn("#ic2", 16.04); popIn("#ts3", 16.1);
      tl.fromTo("#ic2", { scale: 1 }, { scale: 1.2, svgOrigin: "0 0", duration: .25, yoyo: true, repeat: 3, immediateRender: false }, 16.4);
      // 4 why such strong walls? not for waves... for enemy ships' cannons
      swap("#s3", "#s4", 17.34); stamp("#q4", 17.45); shake(17.5);
      tl.fromTo("#q4", { scale: 1 }, { scale: 1.12, svgOrigin: "0 0", duration: .25, yoyo: true, repeat: 3, immediateRender: false }, 17.9);
      hide("#q4", 19.0); popIn("#nw4", 19.15); popIn("#sw4", 19.2); stamp("#x4", 19.5);
      hide("#nw4, #sw4, #x4", 20.25);
      show("#sh4", 20.36, .1); tl.fromTo("#sh4", { x: -420 }, { x: 0, duration: .5, ease: "power2.out", immediateRender: false }, 20.36); popIn("#cn4", 20.45);
      tl.fromTo("#sh4", { y: 0 }, { y: 8, duration: .4, yoyo: true, repeat: 5, ease: "sine.inOut", immediateRender: false }, 20.9);
      [[20.9, 230, 960, 640, 820], [21.4, 450, 990, 650, 900], [21.9, 240, 960, 640, 760], [22.4, 460, 990, 655, 870]].forEach(([t, x0, y0, x1, y1], i) => {
        tl.fromTo("#cb" + i, { attr: { cx: x0, cy: y0 }, opacity: 1 }, { attr: { cx: x1, cy: y1 }, opacity: 1, duration: .35, ease: "power1.in", immediateRender: false }, t - .35);
        hide("#cb" + i, t, .05); popIn("#pf" + i, t, .2); hide("#pf" + i, t + .35, .2); });
      // 350 years later, the same walls faced the sea itself
      hide("#cn4", 23.0); hide("#sh4", 23.0, .5); popIn("#yr4", 23.1);
      show("#wave4", 24.4, .1); tl.fromTo("#wave4", { x: -450 }, { x: 80, duration: .8, ease: "power2.in", immediateRender: false }, 24.4);
      hide("#yr4", 25.1); tl.to("#wave4", { x: 330, scaleY: .25, opacity: 0, svgOrigin: "100 1000", duration: .4, ease: "power2.in" }, 25.2); shake(25.25);
      tl.fromTo("#wl4", { x: 0 }, { x: 6, duration: .06, yoyo: true, repeat: 5, immediateRender: false }, 25.25); stamp("#ok4", 25.65);
      // 5 the ask over the first picture; the wave grows back to its frame-0 spot (loop)
      tl.set("#wave1", { x: -220, scaleY: 1, opacity: 1 }, 27.0); tl.set("#fl1, #gl1, #q1, #en1, #tc1, #tn1", { opacity: 0 }, 27.0);
      tl.set("#ck1, #h1, #h2", { x: 0, y: 0, rotation: 0, opacity: 1 }, 27.0);
      swap("#s4", "#s1", 27.16); tl.fromTo("#wave1", { x: -220 }, { x: 0, duration: END - 27.16, ease: "none", immediateRender: false }, 27.16);
      show("#p11", 27.3); popIn("#cm", 29.7);
      hide("#p11, #cm", 31.05, .12); show("#p1", 31.08, .12);

/*CAPTIONS*/
      tl.set({}, {}, END);
      window.__timelines = window.__timelines || {};
      window.__timelines["main"] = tl;
