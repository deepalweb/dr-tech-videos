# 2D cartoon style (our own, drawn in code)
Used by DR TECH and the Vishwa Denuma series. Its sister style is `cartoon-3d/` (3D look); keep the two apart.
Same genre as popular Sinhala explainer pages (flat cartoon, local hook), but our own identity: no copied characters, colours or covers.

## Look
- Flat 2D cartoon, drawn in SVG. Outline `#22252C`, 6 px (5 px small parts), round joins. No gradients except a soft sky.
- Palette: sky `#CFEAF7`, sea `#4FA3D9` / deep `#2F7FB8`, sand `#F2C98A`, grass `#7CC36B`, red `#E8453C`, yellow `#FFC93C`, blue `#3D8BD9`, green `#4CB86A`, skin `#C98B5E`, paper `#FFFDF7`.
- **Our marker colour is yellow `#FFC93C`**: the key word in captions and titles sits on a yellow marker band; the "force" or "path" in a diagram is a yellow arrow.
- Mascot **Denu**: a friendly kid narrator (yellow shirt, dark hair). He points, waves and reacts; he is the series' face.

## Characters and props: use the kit, don't redraw
- People come from `characters/rig.js` (v2). Animals and objects come from `characters/props.js`. The guide is `characters/README.md`, and every option is shown in `characters-v2.mp4`.
- Faces have eye whites, pupils, brows that move with the expression, a nose and ears. Every part has one flat shade on its right side and a soft ground shadow.
- Dress people for the story: sarong and banian for village elders, saree for women, white school uniform for kids, shirt and tie for office workers, robe and crown for kings.
- Keep everyone alive: `Rig.breathe` all scene long, a blink every 2–4 s, eyes turned toward whoever is speaking (`Rig.look`). Animals wag, flap or sway.

## Type
- Archivo Black for titles and captions (Sinhala later: Noto Sans Sinhala Black).
- Captions: centred, 2–3 words, 72–80 px black, key word on a yellow marker; bottom edge at y 1208, inside x 120–780.
- Title card at the top of the hook frame: small black pill "VISHWA DENUMA · 01", then a big two-line question.

## Motion
- Bouncy and friendly: `back.out` pops, small squash on landings, the camera pushes into the important part.
- Scenes change with a quick whip slide; idle things keep moving a little (waves, the mascot breathing, fish).

## Sound
- Pops, whooshes and clicks from the bundled library; music later.
