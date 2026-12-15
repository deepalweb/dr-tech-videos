      const W = window.WORDS, END = 37.4;
      const $ = s => document.querySelector(s), $$ = s => Array.from(document.querySelectorAll(s));
      const STARTS = [1.84, 4.73, 6.09, 7.56, 11.70, 13.29, 15.63, 17.02, 18.51, 20.07, 22.92, 24.82, 27.07, 28.43, 31.57, 33.45, 34.38, 35.24];
      const opens = w => STARTS.some(t => Math.abs(t - w[1]) < 0.02);
      const mk = (p, id) => { const g = document.createElementNS("http://www.w3.org/2000/svg", "g"); if (id) g.id = id; $(p).appendChild(g); return g; };
      [[860, 450, .7], [480, 420, .5], [120, 560, .6]].forEach(([x, y, s], i) => Props.make(mk("#clouds", "cl" + i), "cloud", { x, y, s }));
      const trees = (sel, a) => a.forEach(([x, y, s]) => Props.make($(sel), "tree", { x, y, s }));
      trees("#tr1b", [[300, 1060, .45], [760, 1070, .5]]); trees("#tr1", [[40, 1095, .55], [1010, 1095, .6], [520, 1100, .38]]);
      trees("#tr3b", [[160, 1060, .4], [600, 1070, .45], [900, 1060, .4]]); trees("#tr3", [[30, 1095, .45], [1040, 1095, .5], [380, 1100, .3], [760, 1100, .32]]);

      // a steam engine + one carriage, facing right, wheels on y=0 (from rail01)
      function train(id) {
        const wh = (x, r, n) => `<g transform="translate(${x} ${-r})"><g class="wh" id="${id}w${n}"><circle r="${r}" fill="#5B616C" class="ks"/><path d="M0 ${-r + 6} V${r - 6} M${-r + 6} 0 H${r - 6}" stroke="#22252C" stroke-width="5"/><circle r="7" fill="#FFC93C"/></g></g>`;
        return `<rect x="-232" y="-150" width="214" height="108" rx="12" fill="#F2C98A" class="ks"/><rect x="-240" y="-162" width="230" height="18" rx="6" fill="#22252C"/>`
          + [-212, -150, -88].map(x => `<rect x="${x}" y="-128" width="46" height="40" rx="6" fill="#BFE3F5" class="ks"/>`).join("")
          + `<path d="M-18 -52 H6" stroke="#22252C" stroke-width="8"/>` + wh(-190, 24, 4) + wh(-60, 24, 5)
          + `<rect x="0" y="-62" width="250" height="22" fill="#22252C"/><rect x="70" y="-134" width="172" height="76" rx="34" fill="#2E7D5B" class="ks"/>`
          + `<rect x="0" y="-172" width="92" height="114" rx="6" fill="#2E7D5B" class="ks"/><rect x="-10" y="-186" width="112" height="18" rx="6" fill="#22252C"/>`
          + `<rect x="22" y="-152" width="48" height="40" rx="6" fill="#BFE3F5" class="ks"/><rect x="190" y="-186" width="34" height="56" fill="#22252C"/><rect x="180" y="-198" width="54" height="18" rx="4" fill="#22252C"/>`
          + `<circle cx="140" cy="-138" r="16" fill="#FFC93C" class="ks"/><circle cx="244" cy="-112" r="11" fill="#FFC93C" class="ks"/><path d="M250 -42 L286 -4 H250 Z" fill="#E8453C" class="ks"/>`
          + wh(50, 30, 1) + wh(132, 30, 2) + wh(210, 26, 3);
      }
      $("#trAin").innerHTML = train("a"); $("#trCin").innerHTML = train("c"); $("#trFin").innerHTML = train("f");

      const R = window.Rig, person = (p, o, gy) => { const c = R.make($(p), Object.assign({ y: 800 }, o)); c.o.y = gy - c.feet * c.o.s; c.apply(); return c; };
      const dn = person("#dn", { x: 820, s: 1.2, age: "kid", top: "tshirt", bottom: "shorts", shirt: "#FFC93C", pants: "#3D8BD9", hair: "short", flip: true }, 1080);

      const tl = gsap.timeline({ paused: true });
      const popIn = (sel, t, d = .35) => tl.fromTo(sel, { scale: 0, opacity: 0, transformOrigin: "50% 50%" }, { scale: 1, opacity: 1, duration: d, ease: "back.out(2.2)", immediateRender: false }, t);
      const show = (sel, t, d = .2) => tl.fromTo(sel, { opacity: 0 }, { opacity: 1, duration: d, immediateRender: false }, t);
      const hide = (sel, t, d = .15) => tl.to(sel, { opacity: 0, duration: d }, t);
      const stamp = (sel, t) => tl.fromTo(sel, { opacity: 0, scale: 1.9, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: .22, ease: "power3.in", immediateRender: false }, t);
      const shake = t => [14, -11, 8, -5, 3, 0].forEach((x, i) => tl.to("#cam", { x, y: -x * .5, duration: .04, ease: "none" }, t + i * .04));
      const draw = (sel, t, d) => $$(sel).forEach(p => { const L = p.getTotalLength(); gsap.set(p, { strokeDasharray: L + 4, strokeDashoffset: L + 4 }); tl.fromTo(p, { strokeDashoffset: L + 4 }, { strokeDashoffset: 0, duration: d, ease: "power1.in", immediateRender: false }, t); });
      const swap = (a, b, t) => { tl.to(a, { x: -260, opacity: 0, duration: .22, ease: "power2.in" }, t - .12);
        tl.fromTo(b, { x: 260, opacity: 0 }, { x: 0, opacity: 1, duration: .3, ease: "back.out(1.4)", immediateRender: false }, t + .06); };
      const roll = (id, sel, t, d, x0, x1) => { tl.fromTo(sel, { x: x0 }, { x: x1, duration: d, ease: "none", immediateRender: false }, t);
        [1, 2, 3, 4, 5].forEach(n => tl.fromTo(`#${id}w${n}`, { rotation: 0 }, { rotation: (x1 - x0) / (n === 3 ? 26 : n > 3 ? 24 : 30) * 57.3, svgOrigin: "0 0", duration: d, ease: "none", immediateRender: false }, t)); };
      const zoomer = sel => { const o = { k: 1, x: 540, y: 760 }; return { o, ap: () => $(sel).setAttribute("transform", `translate(${540 - o.k * o.x} ${760 - o.k * o.y}) scale(${o.k})`) }; };
      const go = (T, v, t, d, ease = "none") => tl.to(T.o, Object.assign({ duration: d, ease, onUpdate: T.ap }, v), t);
      const cuts = [0, 4.73, 7.56, 13.29, 20.07, 24.82, 27.07, 31.57, 35.24, END];
      cuts.slice(0, -1).forEach((a, i) => tl.fromTo("#cam", { scale: 1 }, { scale: 1.035, svgOrigin: "540 760", duration: cuts[i + 1] - a, ease: "none", immediateRender: false }, a));
      gsap.set("#prog b", { scaleX: 0 });
      $$("#prog b").forEach((b, i) => tl.fromTo(b, { scaleX: 0 }, { scaleX: 1, duration: .4, ease: "power2.out", immediateRender: false }, [13.29, 20.07, 24.82, 27.07][i]));

      // 1 hook: a heavy train rolls onto a bridge of stone, brick and cement (frame 0 already full)
      roll("a", "#trA", 0, 4.75, 0, 150);
      popIn("#m1", 2.71); popIn("#m2", 2.96); popIn("#m3", 3.33); shake(3.85);
      tl.fromTo("#wt1", { y: 0 }, { y: 14, duration: .2, yoyo: true, repeat: 21, ease: "sine.inOut", immediateRender: false }, 0);
      tl.fromTo("#sn1", { opacity: 1 }, { opacity: .25, duration: .2, yoyo: true, repeat: 21, ease: "sine.inOut", immediateRender: false }, 0);
      hide("#p1", 4.55, .2);
      // 2 a straight stone beam snaps in the middle
      swap("#s1", "#s2", 4.73);
      tl.fromTo("#wt2", { y: -520, opacity: 1 }, { y: 0, opacity: 1, duration: .32, ease: "power2.in", immediateRender: false }, 5.25); shake(5.58);
      stamp("#ck2", 6.09); shake(6.12);
      tl.to("#bL", { rotation: 26, svgOrigin: "250 770", duration: .45, ease: "power2.in" }, 6.2); tl.to("#bR", { rotation: -26, svgOrigin: "830 770", duration: .45, ease: "power2.in" }, 6.2);
      tl.to("#wt2", { y: 330, rotation: 8, duration: .45, ease: "power2.in" }, 6.2); hide("#ck2", 6.3, .1); stamp("#x2", 6.75); popIn("#no2", 6.85);
      // 3 the Nine Arch Bridge: count the arches, 100+ years, the secret is the shape
      swap("#s2", "#s3", 7.56);
      roll("c", "#trC", 7.5, 5.8, -400, 2100);
      popIn("#tg3", 7.79); for (let i = 0; i < 9; i++) popIn("#n" + i, 8.14 + i * .085, .25);
      popIn("#yr3", 10.02); hide("#tg3, #yr3, #n0, #n1, #n2, #n3, #n4, #n5, #n6, #n7, #n8", 11.55);
      { const z = zoomer("#zoom3"); go(z, { k: 1.9, x: 540, y: 720 }, 11.7, .7, "power2.inOut"); }
      tl.to("#cring4", { attr: { stroke: "#FFC93C", "stroke-width": 16 }, duration: .2 }, 11.9); popIn("#sh3", 12.56);
      tl.fromTo("#cring4", { opacity: 1 }, { opacity: .4, duration: .16, yoyo: true, repeat: 3, immediateRender: false }, 12.6);
      // 4 one arch: the stones squeeze, the weight goes to both sides, down the pillars
      swap("#s3", "#s4", 13.29);
      tl.fromTo("#wt4", { y: -300, opacity: 1 }, { y: 0, opacity: 1, duration: .3, ease: "power2.in", immediateRender: false }, 13.4);
      [5, 4, 6, 3, 7, 2, 8, 1, 9, 0, 10].forEach((n, i) => tl.to("#wg" + n, { attr: { fill: "#FFC93C" }, duration: .08, yoyo: true, repeat: 1 }, 13.94 + i * .07));
      popIn("#tq4", 14.69);
      show("#cv4", 15.63, .05); draw("#cvL, #cvR", 15.63, .7); popIn("#hL", 16.3, .2); popIn("#hR", 16.3, .2);
      popIn("#dL", 17.02); popIn("#dR", 17.02); tl.fromTo("#dL, #dR", { y: -30 }, { y: 10, duration: .25, yoyo: true, repeat: 3, immediateRender: false }, 17.3); shake(17.6);
      // 5 one arch alone isn't enough: its feet push out
      hide("#cv4, #hL, #hR, #dL, #dR, #tq4", 18.45);
      popIn("#oL", 18.6); popIn("#oR", 18.6);
      tl.to("#pL", { rotation: -7, svgOrigin: "200 1090", duration: .5, ease: "power2.in" }, 18.85); tl.to("#pR", { rotation: 7, svgOrigin: "880 1090", duration: .5, ease: "power2.in" }, 18.85);
      tl.to("#arc4, #wt4", { y: 40, duration: .5, ease: "power2.in" }, 18.85); shake(19.3); popIn("#md4", 19.49);
      // 6 nine arches push on each other, so it doesn't lean
      swap("#s4", "#s6", 20.07);
      roll("f", "#trF", 20.0, 4.8, -500, 2000);
      [0, 1, 2].forEach(i => { popIn(`#pp${i}a`, 21.16 + i * .25); popIn(`#pp${i}b`, 21.16 + i * .25); });
      tl.fromTo('[id^="pp"][id$="a"]', { x: 0 }, { x: 12, duration: .14, yoyo: true, repeat: 5, immediateRender: false }, 21.85);
      tl.fromTo('[id^="pp"][id$="b"]', { x: 0 }, { x: -12, duration: .14, yoyo: true, repeat: 5, immediateRender: false }, 21.85); shake(21.9);
      stamp("#ok6", 23.68);
      // 7 and it bends round a curve (seen from above)
      swap("#s6", "#s7", 24.82);
      popIn("#tg7", 25.15); tl.fromTo("#t7", { rotation: -36 }, { rotation: 36, svgOrigin: "540 1150", duration: 2.3, ease: "none", immediateRender: false }, 24.82);
      // 8 the folk story: the steel ship turned back because of the war, so they built it all in stone
      swap("#s7", "#s8", 27.07);
      stamp("#fk8", 27.15); popIn("#lk8", 27.4);
      tl.fromTo("#ship8", { x: 160 }, { x: 0, duration: 1.3, ease: "power1.out", immediateRender: false }, 27.07);
      stamp("#wr8", 28.43); shake(28.6);
      tl.to("#ship8", { scaleX: -1, svgOrigin: "0 0", duration: .3 }, 28.86); tl.to("#ship8", { x: 520, duration: 1.0, ease: "power1.in" }, 29.1);
      hide("#wr8", 29.1, .1); stamp("#ir8", 29.2);
      ["#bk0", "#bk1", "#bk2"].forEach((b, i) => tl.fromTo(b, { y: -300, opacity: 1 }, { y: 0, opacity: 1, duration: .25, ease: "bounce.out", immediateRender: false }, 30.02 + i * .13));
      hide("#bk8", 30.4, .1); popIn("#mb8", 30.45, .4);
      // 9 the ask
      swap("#s8", "#s9", 31.57);
      show("#p11", 31.65); R.breathe(tl, dn, 31.6, 3.6); R.pose(tl, dn, "think", 31.7); R.face(tl, dn, "o", 31.7);
      popIn("#abA", 33.45); popIn("#abB", 34.38); R.pose(tl, dn, "point", 33.5); R.look(tl, dn, -1, 33.5); R.face(tl, dn, "grin", 33.5);
      // loop: "next time a train comes..." over the first picture, train rolling up to its frame-0 spot
      hide("#p11, #abA, #abB", 35.1); tl.set("#m1, #m2, #m3", { opacity: 0 }, 35.0);
      tl.fromTo("#wt1", { y: 0 }, { y: 14, duration: .2, yoyo: true, repeat: 9, ease: "sine.inOut", immediateRender: false }, 35.4);
      tl.fromTo("#sn1", { opacity: .25 }, { opacity: 1, duration: .2, yoyo: true, repeat: 9, ease: "sine.inOut", immediateRender: false }, 35.4);
      swap("#s9", "#s1", 35.24); show("#p1", 35.3); tl.to("#prog b", { scaleX: 0, duration: .2 }, 35.24);
      roll("a", "#trA", 35.24, END - 35.24, -300, 0);

/*CAPTIONS*/
      tl.set({}, {}, END);
      window.__timelines = window.__timelines || {};
      window.__timelines["main"] = tl;
