      const W = window.WORDS, END = 42.2;
      const $ = s => document.querySelector(s), $$ = s => Array.from(document.querySelectorAll(s));
      const STARTS = [1.38, 2.32, 4.48, 5.56, 6.89, 7.52, 9.11, 9.72, 12.3, 12.93, 14.65, 16.87, 17.79, 18.34, 20.51, 21.97, 24.25, 26.07, 27.69, 30.05, 31.86, 33.87, 35.32, 37.31, 39.42, 40.38];
      const opens = w => STARTS.some(t => Math.abs(t - w[1]) < 0.02);
      const mk = (p, id) => { const g = document.createElementNS("http://www.w3.org/2000/svg", "g"); if (id) g.id = id; $(p).appendChild(g); return g; };
      [[860, 450, .7], [480, 420, .5], [120, 560, .6]].forEach(([x, y, s], i) => Props.make(mk("#clouds", "cl" + i), "cloud", { x, y, s }));
      const trees = (sel, a) => a.forEach(([x, y, s]) => Props.make($(sel), "tree", { x, y, s }));
      ["a", "b", "c"].forEach(p => { trees("#" + p + "tr0", [[90, 655, .6], [170, 655, .45], [650, 655, .5], [740, 655, .62]]); trees("#" + p + "tr1", [[880, 650, .75], [1010, 620, .9], [1000, 830, .7], [1050, 1010, .8]]); });
      trees("#tre3", [[90, 590, .6], [880, 890, .7], [1010, 890, .8]]);
      trees("#tre5", [[900, 540, .5], [980, 700, .6], [960, 980, .6], [120, 760, .6], [200, 980, .5]]);

      // ---- trains: cars centred on x=0, wheels on y=0, facing right ----
      const wh = (x, r) => `<g transform="translate(${x} ${-r})"><g class="wh" data-r="${r}"><circle r="${r}" fill="#5B616C" class="ks"/><path d="M0 ${-r + 6} V${r - 6} M${-r + 6} 0 H${r - 6}" stroke="#22252C" stroke-width="5"/><circle r="7" fill="#FFC93C"/></g></g>`;
      const CAR = {
        coach: c => `<rect x="-107" y="-150" width="214" height="108" rx="12" fill="${c}" class="ks"/><rect x="-115" y="-162" width="230" height="18" rx="6" fill="#22252C"/>` + [-87, -23, 41].map(x => `<rect x="${x}" y="-128" width="46" height="40" rx="6" fill="#BFE3F5" class="ks"/>`).join("") + `<path d="M105 -52 H132" stroke="#22252C" stroke-width="8"/>` + wh(-65, 24) + wh(65, 24),
        steam: () => `<g transform="translate(-130 0)"><rect x="0" y="-62" width="250" height="22" fill="#22252C"/><rect x="70" y="-134" width="172" height="76" rx="34" fill="#2E7D5B" class="ks"/><rect x="0" y="-172" width="92" height="114" rx="6" fill="#2E7D5B" class="ks"/><rect x="-10" y="-186" width="112" height="18" rx="6" fill="#22252C"/><rect x="22" y="-152" width="48" height="40" rx="6" fill="#BFE3F5" class="ks"/><rect x="190" y="-186" width="34" height="56" fill="#22252C"/><rect x="180" y="-198" width="54" height="18" rx="4" fill="#22252C"/><circle cx="140" cy="-138" r="16" fill="#FFC93C" class="ks"/><circle cx="244" cy="-112" r="11" fill="#FFC93C" class="ks"/><path d="M250 -42 L286 -4 H250 Z" fill="#E8453C" class="ks"/>${wh(50, 30) + wh(132, 30) + wh(210, 26)}</g>`,
        diesel: () => `<g transform="translate(-145 0)"><path d="M0 -150 H230 Q276 -150 284 -96 L290 -44 H0 Z" fill="#3D8BD9" class="ks"/><rect x="2" y="-104" width="284" height="22" fill="#FFC93C"/><rect x="200" y="-138" width="58" height="34" rx="6" fill="#BFE3F5" class="ks"/><rect x="0" y="-52" width="290" height="16" fill="#22252C"/>${wh(60, 26) + wh(140, 26) + wh(230, 26)}</g>` };
      const coachCol = kind => kind === "diesel" ? "#E8453C" : "#F2C98A";
      const roll = (ws, dist) => ws.forEach(w => w.setAttribute("transform", `rotate(${(dist / w.dataset.r * 57.3) % 360})`));
      const tp = $("#tpath"), TL = tp.getTotalLength();
      // a train on the loop path: s = distance of the engine; it stays upright in both directions
      function pathTrain(sel, kind, k, coaches, s) {
        const g = $(sel), gap = [0]; for (let i = 1; i <= coaches; i++) gap.push(gap[i - 1] + (i === 1 ? 258 : 238) * k);
        g.innerHTML = gap.map((_, i) => `<g>${i ? CAR.coach(coachCol(kind)) : CAR[kind]()}</g>`).join("");
        const cars = Array.from(g.children), o = { s }, ws = g.querySelectorAll(".wh");
        const ap = () => { cars.forEach((c, i) => { const d = Math.max(1, Math.min(TL - 1, o.s - gap[i])), a = tp.getPointAtLength(d - 1), b = tp.getPointAtLength(d + 1);
            const an = Math.atan2(b.y - a.y, b.x - a.x) * 180 / Math.PI, left = b.x < a.x;
            c.setAttribute("transform", `translate(${(a.x + b.x) / 2} ${(a.y + b.y) / 2 - 5}) rotate(${left ? an - 180 : an}) scale(${left ? -k : k} ${k})`); }); roll(ws, o.s / k); };
        ap(); return { o, ap };
      }
      // a train on a straight line inside an already placed group
      function lineTrain(sel, kind, k, coaches, x0, y) {
        const g = $(sel); let x = 0; const parts = [`<g>${CAR[kind]()}</g>`];
        for (let i = 1; i <= coaches; i++) { x -= i === 1 ? 258 : 238; parts.unshift(`<g transform="translate(${x} 0)">${CAR.coach(coachCol(kind))}</g>`); }
        g.innerHTML = parts.join(""); const o = { x: x0 }, ws = g.querySelectorAll(".wh");
        const ap = () => { g.setAttribute("transform", `translate(${o.x} ${y}) scale(${k})`); roll(ws, o.x / k); };
        ap(); return { o, ap };
      }
      const START = 1400, A = pathTrain("#atrain", "steam", .52, 2, START), B = pathTrain("#btrain", "steam", .52, 2, START), C = pathTrain("#ctrain", "diesel", .52, 3, 900);
      const t3 = lineTrain("#t3", "steam", .55, 1, -60, 585), t4 = lineTrain("#t4", "steam", .42, 1, 110, -11), t4b = lineTrain("#t4b", "steam", .5, 1, 420, -11), dt = lineTrain("#deeptrain", "diesel", .85, 3, -300, 1607);

      const R = window.Rig, person = (p, o, gy) => { const c = R.make($(p), Object.assign({ y: 800 }, o)); c.o.y = gy - c.feet * c.o.s; c.apply(); return c; };
      const kid = { age: "kid", top: "tshirt", bottom: "shorts", shirt: "#FFC93C", pants: "#3D8BD9", hair: "short", flip: true };
      const engi = { top: "tie", bottom: "trousers", shirt: "#FFFDF7", pants: "#5A4632", trim: "#3D8BD9", hair: "short", glasses: true, mustache: true };
      const d2 = person("#dn2", Object.assign({ x: 720, s: 1.2 }, kid), 1080), dn = person("#dn", Object.assign({ x: 800, s: 1.2 }, kid), 1070);
      const e7 = person("#en7", Object.assign({ x: 280, s: 1.55 }, engi), 1058), e8 = person("#en8", Object.assign({ x: 215, s: 1.25 }, engi), 1060);
      const k8 = person("#kk8", { x: 590, s: 1.5, top: "shirt", bottom: "sarong", shirt: "#FFFDF7", pants: "#3D8BD9", hair: "elder", hairCol: "#5B616C", mustache: true, shoes: "slippers", skin: "#9A6238" }, 1062);
      // turban: three wraps on the head, in screen space (he stands still while it happens)
      const hx = 590, hy = k8.o.y - 168 * 1.5;   // head centre
      $("#kk8").insertAdjacentHTML("beforeend", `<g id="wr0"><ellipse cx="${hx}" cy="${hy - 48}" rx="92" ry="32" fill="#E8453C" class="k"/></g><g id="wr1"><ellipse cx="${hx + 4}" cy="${hy - 76}" rx="84" ry="32" fill="#E8453C" class="k" transform="rotate(-6 ${hx} ${hy - 76})"/></g><g id="wr2"><ellipse cx="${hx - 2}" cy="${hy - 104}" rx="62" ry="28" fill="#E8453C" class="k"/><path d="M${hx - 60} ${hy - 50} Q${hx} ${hy - 30} ${hx + 64} ${hy - 56}" stroke="#FFFDF7" stroke-width="6" fill="none"/></g>`);
      const cl = { u: 0 };  // the cloth: 0 = a bundle at the head, 1 = long, held out to the right
      const cloth = () => { const u = cl.u, x0 = hx + 80, y0 = hy - 50 + 130 * u, w = 250 * u + 2, d = `M${x0} ${y0} q${w * .3} ${-60 * u} ${w * .5} ${10 * u} t${w * .5} ${30 * u}`; ["#clo0", "#clo1", "#clo2"].forEach(s => $(s).setAttribute("d", d)); };
      cloth();

      const tl = gsap.timeline({ paused: true });
      const go = (T, v, t, d, ease = "none") => tl.to(T.o, Object.assign({ duration: d, ease, onUpdate: T.ap }, v), t);
      const popIn = (sel, t, d = .35) => tl.fromTo(sel, { scale: 0, opacity: 0, transformOrigin: "50% 50%" }, { scale: 1, opacity: 1, duration: d, ease: "back.out(2.2)", immediateRender: false }, t);
      const show = (sel, t, d = .2) => tl.fromTo(sel, { opacity: 0 }, { opacity: 1, duration: d, immediateRender: false }, t);
      const hide = (sel, t, d = .15) => tl.to(sel, { opacity: 0, duration: d }, t);
      const stamp = (sel, t) => tl.fromTo(sel, { opacity: 0, scale: 1.9, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: .22, ease: "power3.in", immediateRender: false }, t);
      const shake = t => [14, -11, 8, -5, 3, 0].forEach((x, i) => tl.to("#cam", { x, y: -x * .5, duration: .04, ease: "none" }, t + i * .04));
      const flow = (sel, t, d, v = 160) => tl.fromTo(sel, { strokeDashoffset: 0 }, { strokeDashoffset: -v * d, duration: d, ease: "none", immediateRender: false }, t);
      const swap = (a, b, t) => { tl.to(a, { x: -260, opacity: 0, duration: .22, ease: "power2.in" }, t - .12);
        tl.fromTo(b, { x: 260, opacity: 0 }, { x: 0, opacity: 1, duration: .3, ease: "back.out(1.4)", immediateRender: false }, t + .06); };
      const draw = (sel, t, d) => { const L = $(sel).getTotalLength(); gsap.set(sel, { strokeDasharray: L + 4, strokeDashoffset: L + 4 }); tl.fromTo(sel, { strokeDashoffset: L + 4 }, { strokeDashoffset: 0, duration: d, ease: "power1.inOut", immediateRender: false }, t); };
      const zoomer = sel => { const o = { k: 1, x: 480, y: 760 }; return { o, ap: () => $(sel).setAttribute("transform", `translate(${480 - o.k * o.x} ${760 - o.k * o.y}) scale(${o.k})`) }; };
      const cuts = [0, 5.56, 9.11, 12.3, 17.79, 20.51, 24.25, 26.07, 31.86, 33.87, 37.31, 41.2, END];
      cuts.slice(0, -1).forEach((a, i) => tl.fromTo("#cam", { scale: 1 }, { scale: 1.035, svgOrigin: "480 760", duration: cuts[i + 1] - a, ease: "none", immediateRender: false }, a));
      for (let i = 0; i < 4; i++) tl.fromTo(dt.o, { x: -300 }, { x: 2200, duration: 7, ease: "none", immediateRender: false, onUpdate: dt.ap }, 1.5 + i * 10);
      gsap.set("#prog b", { scaleX: 0 });
      $$("#prog b").forEach((b, i) => tl.fromTo(b, { scaleX: 0 }, { scaleX: 1, duration: .4, ease: "power2.out", immediateRender: false }, [9.11, 12.3, 17.79, 26.07][i]));

      // 1 hook: leaves the station, goes round, passes right under it
      go(A, { s: 3010 }, .15, 4.1, "power1.inOut"); flow("#aroute", 0, 5.5);
      { const z = zoomer("#zoom1"); go(z, { k: 1.35, x: 420, y: 790 }, 2.6, .5, "power2.inOut"); go(z, { k: 1, x: 480, y: 760 }, 4.4, .4, "power2.out");
        shake(3.55); tl.fromTo("#ast", { scale: 1 }, { scale: 1.1, svgOrigin: "407 650", duration: .18, yoyo: true, repeat: 3, immediateRender: false }, 4.5); }
      hide("#p1", 2.6, .2);
      // 2 the promise
      swap("#s1", "#s2", 5.56);
      [1, 2, 3].forEach(n => popIn("#bd" + n, 5.5 + n * .26));
      R.breathe(tl, d2, 5.6, 3.4); stamp("#mys", 6.9); shake(7.12); R.pose(tl, d2, "point", 7.2); R.face(tl, d2, "wow", 7.2);
      tl.fromTo("#mys", { rotation: -2.5 }, { rotation: 2.5, transformOrigin: "50% 50%", duration: .35, yoyo: true, repeat: 3, ease: "sine.inOut", immediateRender: false }, 7.6);
      // 3 step one: too big a drop between the hills
      swap("#s2", "#s3", 9.11);
      go(t3, { x: 290 }, 9.2, 1.3, "power2.out"); tl.fromTo("#gap", { opacity: 0, scaleY: .01 }, { opacity: 1, scaleY: 1, svgOrigin: "640 606", duration: .4, ease: "back.out(1.6)", immediateRender: false }, 10.65);
      popIn("#tg3", 11.0); go(t3, { x: 276 }, 11.4, .12, "power1.out"); go(t3, { x: 290 }, 11.55, .2);
      // 4 step two: only 1 m up in 44 m
      swap("#s3", "#s4", 12.3);
      go(t4, { x: 600 }, 12.4, 4.3); popIn("#m44", 13.0); popIn("#m1", 15.3); show("#m1l", 15.4); popIn("#rt", 15.9);
      tl.to("#gentle", { opacity: 0, duration: .12 }, 16.78); show("#steep", 16.82, .12); go(t4b, { x: 230 }, 16.95, .8, "power2.in"); stamp("#x4", 16.95); popIn("#no4", 17.05, .25); shake(17.15);
      // 5 step three: so bend it into a ring (seen from above)
      swap("#s4", "#s5", 17.79);
      draw("#lp0", 18.1, 1.3); draw("#lp1", 18.1, 1.3); popIn("#st5", 18.0); show("#over5", 19.0, .05); popIn("#tl5", 19.2);
      { const p = $("#lp1"), L = p.getTotalLength(), o = { s: 60 }; const ap = () => { const a = p.getPointAtLength(o.s), b = p.getPointAtLength(o.s + 2); $("#dot5").setAttribute("transform", `translate(${a.x} ${a.y}) rotate(${Math.atan2(b.y - a.y, b.x - a.x) * 57.3})`); };
        ap(); tl.to("#dot5", { attr: { opacity: 1 }, duration: .05 }, 18.5); tl.to(o, { s: L * .9, duration: 1.95, ease: "none", onUpdate: ap }, 18.5); }
      // 6 round the hill and under the station
      swap("#s5", "#s6", 20.51);
      go(B, { s: 2900 }, 20.4, 3.0); go(B, { s: 3250 }, 23.4, .8); flow("#broute", 20.4, 4);
      { const z = zoomer("#zoom6"); go(z, { k: 1.35, x: 440, y: 780 }, 22.0, .5, "power2.inOut"); }
      popIn("#ar6", 22.6); tl.fromTo("#ar6", { y: -8 }, { y: 12, duration: .22, yoyo: true, repeat: 5, ease: "sine.inOut", immediateRender: false }, 22.95); stamp("#un6", 22.85); shake(23.07);
      // 7 who thought of it?
      swap("#s6", "#s7", 24.25);
      R.breathe(tl, e7, 24.3, 1.8); R.pose(tl, e7, "think", 24.3); R.face(tl, e7, "flat", 24.3); R.look(tl, e7, 1, 24.5); popIn("#q7", 24.5);
      tl.fromTo("#q7", { rotation: -7 }, { rotation: 7, transformOrigin: "50% 60%", duration: .35, yoyo: true, repeat: 3, ease: "sine.inOut", immediateRender: false }, 24.9);
      // 8 the folk tale: the turban comes off, then winds round again
      swap("#s7", "#s8", 26.07);
      popIn("#fk", 26.25); R.breathe(tl, e8, 26.1, 5.7); R.look(tl, e8, 1, 26.3); R.pose(tl, e8, "think", 26.6);
      tl.fromTo("#kk8", { y: 0 }, { y: -6, duration: .4, yoyo: true, repeat: 3, ease: "sine.inOut", immediateRender: false }, 26.4);
      R.pose(tl, k8, { shR: 150, elR: 20 }, 28.2, .35);
      ["#wr2", "#wr1", "#wr0"].forEach((s, i) => tl.to(s, { opacity: 0, x: 60, duration: .2 }, 28.8 + i * .25));
      show("#cloth", 28.8, .1); tl.to(cl, { u: 1, duration: .8, ease: "power2.out", onUpdate: cloth }, 28.8); R.pose(tl, k8, { shR: 66, elR: 10 }, 28.9, .6);
      R.face(tl, e8, "wow", 29.2);
      { const z = zoomer("#zoom8"); go(z, { k: 1.3, x: 500 }, 28.0, .4, "power3.out"); go(z, { k: 1, x: 480 }, 30.0, .3, "power2.inOut"); go(z, { k: 1.3, x: 420 }, 31.0, .35, "power3.out"); }
      tl.to(cl, { u: 0, duration: 1.1, ease: "power1.in", onUpdate: cloth }, 30.1); R.pose(tl, k8, { shR: 150, elR: 20 }, 30.1, .6); hide("#cloth", 31.15, .08);
      ["#wr0", "#wr1", "#wr2"].forEach((s, i) => tl.fromTo(s, { opacity: 0, x: 0, scaleX: .2, transformOrigin: "100% 50%" }, { opacity: 1, scaleX: 1, duration: .32, ease: "power2.out", immediateRender: false }, 30.25 + i * .32));
      R.pose(tl, k8, "hips", 31.25); R.pose(tl, e8, "pointUp", 31.2);
      // 9 aha: turban = track
      swap("#s8", "#s9", 31.86);
      popIn("#ta9", 31.95); popIn("#eq9", 32.35, .25); popIn("#bu9", 32.2); popIn("#lo9", 32.6); popIn("#tb9", 32.8); shake(32.95);
      // 10 a hundred years on
      swap("#s9", "#s10", 33.87);
      go(C, { s: 3500 }, 33.8, 3.5); flow("#croute", 33.8, 3.5); popIn("#h100", 34.1);
      // 11 the ask
      swap("#s10", "#s11", 37.31);
      show("#p11", 37.4); { const o = { a: 0 }, ap = () => $("#dot11").setAttribute("transform", `translate(${180 * Math.cos(o.a)} ${92 * Math.sin(o.a)}) rotate(${Math.atan2(92 * Math.cos(o.a), -180 * Math.sin(o.a)) * 57.3})`); ap(); tl.to(o, { a: 9, duration: 3.9, ease: "none", onUpdate: ap }, 37.31); }
      R.breathe(tl, dn, 37.4, 3.7); R.pose(tl, dn, "think", 37.5); R.face(tl, dn, "o", 37.5); popIn("#abA", 39.42); popIn("#abB", 40.38); R.pose(tl, dn, "point", 39.5); R.look(tl, dn, -1, 39.5); R.face(tl, dn, "grin", 39.5);
      // loop: the first picture again
      hide("#p11, #abA, #abB", 41.1); go(A, { s: START }, 41, .02);
      swap("#s11", "#s1", 41.2); show("#p1", 41.25); tl.to("#prog b", { scaleX: 0, duration: .2 }, 41.2);

/*CAPTIONS*/
      tl.set({}, {}, END);
      window.__timelines = window.__timelines || {};
      window.__timelines["main"] = tl;
