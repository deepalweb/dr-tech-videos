      const W = window.WORDS, END = __END__;
      const $ = s => document.querySelector(s), $$ = s => Array.from(document.querySelectorAll(s));
      const STARTS = [__STARTS__];
      const S = [0].concat(STARTS);  // S[i] = start of phrase i (one voice clip per phrase, exact)
      const opens = w => STARTS.some(t => Math.abs(t - w[1]) < 0.06);
      const mk = (p, id) => { const g = document.createElementNS("http://www.w3.org/2000/svg", "g"); if (id) g.id = id; $(p).appendChild(g); return g; };
      [[860, 420, .7], [560, 360, .5], [140, 330, .6]].forEach(([x, y, s], i) => Props.make(mk("#clouds", "cl" + i), "cloud", { x, y, s }));

      const TL = gsap.timeline({ paused: true }), tl = TL;
      const popIn = (sel, t, d = .35) => tl.fromTo(sel, { scale: 0, opacity: 0, transformOrigin: "50% 50%" }, { scale: 1, opacity: 1, duration: d, ease: "back.out(2.2)", immediateRender: false }, t);
      const show = (sel, t, d = .2) => tl.fromTo(sel, { opacity: 0 }, { opacity: 1, duration: d, immediateRender: false }, t);
      const hide = (sel, t, d = .15) => tl.to(sel, { opacity: 0, duration: d }, t);
      const stamp = (sel, t) => tl.fromTo(sel, { opacity: 0, scale: 1.9, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: .22, ease: "power3.in", immediateRender: false }, t);
      const shake = t => [14, -11, 8, -5, 3, 0].forEach((x, i) => tl.to("#cam", { x, y: -x * .5, duration: .04, ease: "none" }, t + i * .04));
      const pulse = (sel, t, n = 3, s = 1.1) => tl.fromTo(sel, { scale: 1 }, { scale: s, transformOrigin: "50% 50%", duration: .22, yoyo: true, repeat: n, immediateRender: false }, t);
      const swap = (a, b, t) => { tl.to(a, { x: -260, opacity: 0, duration: .22, ease: "power2.in" }, t - .12);
        tl.fromTo(b, { x: 260, opacity: 0 }, { x: 0, opacity: 1, duration: .3, ease: "back.out(1.4)", immediateRender: false }, t + .06); };
      const cuts = [0, S[3], S[7], S[11], END - .45, END];
      cuts.slice(0, -1).forEach((a, i) => TL.fromTo("#cam", { scale: 1 }, { scale: 1.04, svgOrigin: "540 760", duration: cuts[i + 1] - a, ease: "none", immediateRender: false }, a));
      gsap.set("#prog", { opacity: 0 });
      ["a", "b"].forEach(p => [0, 1, 2].forEach(i => tl.fromTo(`#${p}s${i}`, { x: 0, y: 0, scale: .6, opacity: .9, transformOrigin: "50% 50%" },
        { x: -40, y: -110, scale: 1.9, opacity: 0, duration: .9, ease: "power1.out", repeat: Math.ceil(END / .9), immediateRender: false }, i * .3)));

      // 1 hook: a train races toward a dark mouth in the rock
      gsap.set("#tr1", { x: -60, y: 1000 }); gsap.set("#lids3", { scaleY: 0 });
      tl.fromTo("#tr1", { x: -60 }, { x: 330, duration: S[1] + .3, ease: "power1.out", immediateRender: false }, 0);
      popIn("#q1", .5); pulse("#q1", .9, 3);
      // ...the last obstacle on the Kadugannawa climb: a huge rock hill
      pulse("#rk1", S[1] - .1, 1, 1.04); shake(S[1] + .3);
      hide("#q1", S[1] - .1, .1); popIn("#bd1", S[1] + .5);
      tl.fromTo("#tr1", { x: 330 }, { x: 318, duration: .1, yoyo: true, repeat: 7, ease: "sine.inOut", immediateRender: false }, S[1] + .6);
      // extra beats in the first seconds: punch in on the dark mouth, then out with a stamped tag
      tl.fromTo("#s1", { scale: 1 }, { scale: 1.18, svgOrigin: "705 930", duration: .5, ease: "power2.out", immediateRender: false }, 1.0);
      tl.to("#s1", { scale: 1, svgOrigin: "705 930", duration: .4, ease: "power2.inOut" }, S[1] - .3);
      stamp("#gk1", S[1] + 2.0); shake(S[1] + 2.2); hide("#gk1", S[2] - .1);
      hide("#p1", S[2] - .2, .2);
      // the secret of the lion's mouth comes at the end
      show("#gl1", S[2], .3); pulse("#gl1", S[2] + .2, 5, 1.18); popIn("#q1b", S[2] + .1); popIn("#en1", S[2] + .5);
      tl.fromTo("#q1b", { rotation: 0 }, { rotation: 360, svgOrigin: "0 0", duration: .6, ease: "power2.inOut", immediateRender: false }, S[3] - .8);

      // 2 1863: they dig from both ends (map seen from above)
      swap("#s1", "#s2", S[3]); stamp("#yr2", S[3] + .3);
      popIn("#wkL", S[3] + .7); popIn("#wkR", S[3] + 1.0);
      ["#pkL", "#pkR"].forEach((p, i) => tl.fromTo(p, { rotation: 0 }, { rotation: i ? 40 : -40, svgOrigin: "0 0", duration: .18, yoyo: true, repeat: Math.round((S[9] - S[3]) / .18), ease: "power1.in", immediateRender: false }, S[3] + 1));
      popIn("#arL", S[4]); popIn("#arR", S[4] + .15); popIn("#cmL", S[4] + .3); popIn("#cmR", S[4] + .45);
      const dig = (a, b, t, d) => tl.fromTo("#tnL, #tnR", { strokeDashoffset: 1 - a }, { strokeDashoffset: 1 - b, duration: d, ease: "none", immediateRender: false }, t);
      dig(0, .25, S[4], S[5] - S[4]);
      // but the tunnel bends twice
      hide("#yr2", S[5]); tl.fromTo("#gd2", { strokeDashoffset: 1 }, { strokeDashoffset: 0, duration: .9, ease: "none", immediateRender: false }, S[5]);
      popIn("#bn2", S[5] + .8); dig(.25, .45, S[5], S[6] - S[5]);
      // in the dark, will the two teams meet in the middle?
      hide("#arL, #arR, #bn2", S[6]); show("#dk2", S[6], .4); popIn("#q2", S[6] + .4); pulse("#q2", S[6] + .9, 3);
      show("#lmL, #lmR", S[6] + .3);
      dig(.45, .8, S[6], S[7] - S[6]);
      // 3 about three years of breaking rock
      hide("#q2", S[7]); [0, 1, 2, 3].forEach(i => { popIn("#yy" + i, S[7] + i * .45, .25); if (i < 3) hide("#yy" + i, S[7] + i * .45 + .42, .05); });
      dig(.8, .98, S[7], S[8] - S[7]);
      // 1866: they meet, the tunnel is done
      dig(.98, 1, S[8], .3); hide("#lmL, #lmR, #yy3", S[8] + .3); hide("#dk2", S[8] + .2, .3);
      popIn("#sp2", S[8] + .3, .3); tl.fromTo("#sp2", { rotation: 0 }, { rotation: 90, svgOrigin: "0 0", duration: 1.2, ease: "none", immediateRender: false }, S[8] + .3);
      stamp("#ok2", S[8] + .7);
      // 334 m, the second longest railway tunnel in Sri Lanka
      hide("#sp2, #ok2, #cmR", S[9] - .05); tl.fromTo("#hl2", { strokeDashoffset: 1 }, { strokeDashoffset: 0, duration: .8, ease: "power1.inOut", immediateRender: false }, S[9]);
      stamp("#m2", S[9] + .5); popIn("#md2", S[10], .45); popIn("#lg2", S[10] + .5);
      tl.fromTo("#md2", { rotation: 0 }, { rotation: 8, svgOrigin: "0 0", duration: .2, yoyo: true, repeat: 3, immediateRender: false }, S[10] + 1);

      // 4 but where is the lion's mouth? close-up of the Kadugannawa end
      swap("#s2", "#s3", S[11]); popIn("#q3", S[11] + .3); pulse("#q3", S[11] + .8, 3);
      hide("#q3", S[12]); popIn("#ar3", S[12] + .1); tl.fromTo("#ar3", { y: 0 }, { y: 24, duration: .25, yoyo: true, repeat: 5, immediateRender: false }, S[12] + .5);
      popIn("#kd3", S[12] + .4);
      // ...the rock over the door looks like an open lion's mouth
      hide("#ar3, #kd3", S[13] - .05); popIn("#mn3", S[13], .45); popIn("#ey3", S[13] + .25); popIn("#ns3", S[13] + .4);
      tl.fromTo("#fg3", { y: -60, opacity: 0 }, { y: 0, opacity: 1, duration: .3, ease: "bounce.out", immediateRender: false }, S[13] + .5); shake(S[13] + .55);
      tl.fromTo("#mn3", { rotation: 0 }, { rotation: 6, svgOrigin: "540 700", duration: .5, yoyo: true, repeat: 3, ease: "sine.inOut", immediateRender: false }, S[13] + .9);
      // so the Moragalla tunnel is called "the lion's mouth"
      popIn("#mg3", S[14]); stamp("#sk3", S[14] + .8);
      tl.fromTo("#lids3", { scaleY: 0 }, { scaleY: 1, transformOrigin: "50% 50%", duration: .08, yoyo: true, repeat: 1, immediateRender: false }, S[14] + 1.4);
      // 5 the ask: the train drives into the lion's mouth; A/B cards
      hide("#mg3, #sk3", S[15] - .05); show("#p11", S[15] + .1);
      gsap.set("#tr3", { x: -300, y: 1080 });
      tl.fromTo("#tr3", { x: -300 }, { x: 560, duration: 2.2, ease: "power1.inOut", immediateRender: false }, S[15] + .1);
      tl.to("#tr3", { opacity: 0, duration: .4 }, S[15] + 1.9);
      tl.fromTo("#lids3", { scaleY: 0 }, { scaleY: 1, transformOrigin: "50% 50%", duration: .08, yoyo: true, repeat: 1, immediateRender: false }, S[16] - .3);
      [["#abA", S[16]], ["#abB", S[17]]].forEach(([q, t]) => popIn(q, t));
      // last half-second: cut back to the opening picture so the replay is seamless
      TL.to("#s3", { x: -260, opacity: 0, duration: .22, ease: "power2.in" }, END - .5);
      TL.fromTo("#s1", { x: 260, opacity: 0 }, { x: 0, opacity: 1, duration: .3, ease: "back.out(1.4)", immediateRender: false }, END - .4);
      tl.set("#tr1", { x: -90 }, END - .5); tl.set("#bd1, #gl1, #q1b, #en1", { opacity: 0 }, END - .5);
      TL.fromTo("#tr1", { x: -90 }, { x: -60, duration: .45, ease: "none", immediateRender: false }, END - .45);
      TL.to("#p11, #abA, #abB", { opacity: 0, duration: .12 }, END - .3); TL.fromTo("#p1", { opacity: 0 }, { opacity: 1, duration: .12, immediateRender: false }, END - .25);
      // bushes and trees in the lower half drift slowly; one pattern width over the video, so the loop matches
      TL.fromTo("#tea", { x: 0 }, { x: -400, duration: END, ease: "none", immediateRender: false }, 0);
      TL.fromTo("#pines", { x: 0 }, { x: -540, duration: END, ease: "none", immediateRender: false }, 0);

/*CAPTIONS*/
      TL.set({}, {}, END);
      window.__timelines = window.__timelines || {};
      window.__timelines["main"] = TL;
