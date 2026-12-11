# Cartoon kit (people, animals, objects, drawn in code)

`rig.js` draws jointed people and `props.js` draws animals and objects, all in SVG. No images, no AI image API, free, and they render on CPU.
- v2 showcase (Dec 2026): `../characters-v2.mp4`, built from `showcase/index.html`. It is the best example of every option.
- Old v1 test page: `index.html` (its clip was removed; render it again if needed).

## Use in a video
1. Copy `rig.js` and `props.js` into the video's `assets/`. Load them after GSAP: `<script src="assets/rig.js"></script><script src="assets/props.js"></script>`.
2. Put empty `<g>` layers in the scene SVG (back to front), then build:
```js
const ch = Rig.make(cast, { x: 300, y: 1300, top: 'shirt', bottom: 'sarong', shirt: '#FFFDF7', pants: '#3D8BD9', hair: 'short' });
ch.o.y = 1500 - ch.feet * ch.o.s; ch.apply();   // stand the feet on the y=1500 ground line
Rig.walk(tl, ch, 0, 1.6, 250);   // walk 250 px right in 1.6 s
Rig.pose(tl, ch, 'point', 2.0);  // stand point pointUp shrug think cheer hips scared sad crouch hold holdBoth facepalm, or {shR: 90, ...}
Rig.talk(tl, ch, 2.1, 1.2);      // mouth flaps
Rig.face(tl, ch, 'wow', 4);      // smile open grin o wow flat sad cry angry (the brows move with it)
Rig.look(tl, ch, 1, 5);          // eyes look right (-1 = left)
Rig.breathe(tl, ch, 0, 10);      // tiny idle bob, so nobody stands frozen
Rig.wave / jump / blink
```
`(x, y)` is the hip. `ch.feet` is how far below the hip the feet are, before scaling: 118 for an adult, about 92 for a kid.

### Something in a hand
Make the prop inside `ch.hand.R` (or `.L`) at `y: ch.hand.y`, and it moves with the hand.
In the `hold` pose, counter-rotate the prop by 105° so it stays upright:
```js
const ph = Props.make(ch.hand.R, 'phone', { y: ch.hand.y + 10, s: .32 }); ph.a.rot = 105; ph.apply(); Rig.pose(tl, ch, 'hold', 1);
```

## People options (`Rig.make`)
- **Body:** `type: 'toon' | 'stick'`, `age: 'adult' | 'kid'`, `s` (size), `flip` (face left), `skin`.
- **Top:** `top: tshirt | shirt | tie | banian | robe`, colour `shirt`, with `trim` for the tie, saree border and slippers.
- **Bottom:** `bottom: trousers | shorts | sarong | dress | saree`, colour `pants` (for a saree, `pants` is the saree colour).
- **Hair:** `hair: short | long | bun | ponytail | curly | elder | cap | none`. Set `hairCol` (grey is `#C9CCD3`) and `capCol`.
- **Feet:** `shoes` is a colour, or `'slippers'` / `'none'` for bare feet.
- **Extras:** `glasses`, `mustache`, `beard`, `crown`, `necklace`, `earrings`, `cane`, `shadow` (on by default).

Ready-made people in the showcase:
- Office worker: white shirt, red tie, glasses, phone.
- Saree lady: green blouse, red saree, gold border, bun, earrings, oil lamp.
- Village elder: banian, blue sarong, grey hair, mustache, cane, slippers.
- Schoolboy Denu: yellow t-shirt, shorts.
- Schoolgirl: white dress, ponytail.
- King: red robe, crown, beard, bare feet.
- Woman: curly hair, purple top.

## Animals and objects (`Props.make(group, kind, {x, y, s, flip, col})`)
`(x, y)` is where the thing stands on the ground. Fish, phone, coin, cloud and sun use their centre instead. Animals face right; `flip: true` faces left.

| Kind | Moving parts | Typical motion |
|---|---|---|
| `elephant` | `head trunk ear tail` + 4 legs | `Props.walk`, swing `ear` and `trunk`, `pose {trunk:-55}` raises the trunk |
| `dog` (`tongue:false` hides the tongue) | `head ear tail` + legs | `swing 'tail' 28 period .25` (happy wag) |
| `cat` | `head tail` + legs | slow `tail` swing |
| `cow` (`spot` = patch colour) | `head tail` + legs | `tail` swing |
| `crow` | `head wing` | `swing 'wing' 25 period .4 mid -20` |
| `fish` | `tail` | `tail` swing while it moves |
| `palm`, `tree` | `crown` | slow sway, 2–5°, period 2 s+ |
| `house` (`col` wall, `roof`) | none | static |
| `tuktuk` (`col`, `trim`) | `w1 w2` wheels | `Props.drive(tl, tk, t, dur, toX)` |
| `laptop`, `phone` | `lid` (laptop); `e.screen` to draw on | `pose {lidY:0}` then back to 1 opens the lid |
| `pot`, `coin`, `coins` (`n`), `lamp` (`flame`), `bush`, `rock`, `cloud`, `sun` (`rays`) | as listed | `Props.flicker(tl, lamp, 'flame', t, dur)`, `Props.spin(tl, sun, 'rays', .25, t, dur)` |

Helpers:
- `Props.pose(tl, e, {name: deg}, t, d)`, `Props.swing(tl, e, name, amp, t, dur, period, mid)`, `Props.spin`, `Props.flicker`, `Props.blink`, `Props.walk`, `Props.drive`.
- Every joint also has `<name>S` (scale) and `<name>Y` (vertical scale).
- `Props.drive` measures the distance from where the vehicle is at build time, so make it the vehicle's first move.

The stickman (`type:'stick'`) is for tips/humour and light "what if" only. Never use it for History, Science diagrams or horror.
