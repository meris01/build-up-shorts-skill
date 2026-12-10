# Camera direction (one continuous camera, no cuts)

The camera is the editor. With zero cuts, every "shot change" is a glide, so camera work carries the pacing that cuts would normally give. These rules come from building and reviewing a full 125 s reel (the baby-bird example in `assets/example-baby-bird/`) frame by frame.

## 1. The keyframe system (as built in the engine)
```js
const KF = [
  { t, p, l, f, g },   // time, camera position, look-at, fov, glide seconds
  ...
];
```
- `p` / `l` / `f` can be a **Vector3/number or a function of t**. Use functions to follow a moving subject (`t => charP(t).add(V(1.25,1.45,2.0))`) or for slow orbits/dollies inside a hold.
- The blend is recursive: keyframe *i* smoothsteps from the **live** value of keyframe *i-1* over `g` seconds, so a glide that starts mid-glide never pops.
- Put each keyframe at `E.<anchor> - 0.1…0.3`, so the camera *arrives* as the word lands, not after it.
- `g`: 0.6–0.9 s for punch-ins on a problem, 1.0–1.3 s for re-framing to a new place, 0.3 s for an emphasis "snap" (KIDNAPPED, MYTH).
- Add a tiny always-on drift (`sin(t*.37)*.012`), so no frame is ever dead-still.

## 2. Shot grammar per beat type
| Beat | Camera move | Example |
|---|---|---|
| Hook (0–2 s) | **Crane down** from a high wide (the whole world + the twist hidden in plain sight) into the subject | high over the tree, parents visible, down to the bird on the sidewalk |
| Problem ("But it won't eat") | **Push in** to fov 28–34, subject fills ~50% of the frame | over-the-rim view into the box |
| Mistake call ("Big mistake.") | hold + **slam stamp** overlay + white flash 0.35, no camera move (the stillness sells it) | |
| Fix appears | **Pull back** a little so the new prop sits in context | top-down on the warm/cool halves |
| "That's the ___" | slow **orbit** (±0.15 m sine) around the finished part | warm box orbit |
| Time skip | camera holds, **light changes** (day↔night flicker) under a ⏩ tag | "3 days later" |
| Reveal / false finish ("Until…") | **follow the character**, then **tilt up** to the reveal | walk back → look up → parents screaming |
| Reaction | **close-up on the face** (rel to the head: 0.85–1.0 m in front, slightly to the side) | "You kidnapped it." |
| Two-place beat (inside ↔ outside) | glide **through a window/opening**, never through a wall | watching mom feed through the kitchen window |
| Ending | **long pull-out / crane-up** over the last 8–12 s showing the whole finished world | the final street pull-out |

Aim for a **new framing every 2–4 s**. Never hold the same framing over two beats. Alternate tight ↔ wide so the rhythm breathes (tight problem → wide fix → tight reaction).

## 3. Placement rules (each of these broke a real frame)
1. **Never put the camera inside geometry.** Before writing a keyframe, check it against every wall, counter, prop and character bounding box. A camera 1 cm inside a wall renders a **black or flat-color frame** (the inside faces are culled). Interior rooms: the camera must stay inside the room volume (e.g. x > wall + 0.05).
2. **Check the glide path too, not just the endpoints.** A straight lerp between two good spots can pass through a mailbox or a trunk. Sample the midpoint (`lerp(a, b, .5)`) and move props or add a mid keyframe if it collides.
3. **Never let the character stand between the camera and the subject.** For "hands working on a prop" beats, shoot from the **opposite side or from above the shoulder**, with the character at the frame edge. The camera in front of the character's chest = a frame of hoodie.
4. **Arms cross the lens.** Reaching poses sweep the arm across the subject. Keep reach poses low (shoulder ~-0.85 rad, not -1.2) and shoot from the side the arm comes from.
5. **Small subjects need small distances, but not too small.** A 0.22-scale bird reads well at 0.6–1.0 m with fov 30–36. Under 0.5 m it fills the frame and the outline gets chunky. Over 1.5 m it's a speck.
6. **Close-up on a held subject:** position relative to the character's facing (`rel(h, base, fwd, side, up)`), with `side ≥ 0.6` so the subject and the face are both readable instead of overlapping.
7. **Labels need sky.** Leave the top 35% of the frame quieter (sky, wall, foliage), so overlays don't sit on the subject's face. Projected labels go 120–200 px above the anchor.
8. **Captions live at y≈1130 px (59%).** Keep the subject's face above that line.

## 4. Movement vocabulary (mix at least 5 per reel)
- **Crane** (y + look-at change together): opening and ending.
- **Push-in / pull-out** (move along the view axis + fov change): problems and fixes.
- **Follow** (function of the character's position): walks.
- **Orbit** (sine on x/z around a fixed look-at): naming a finished part.
- **Tilt-up reveal** (look-at rises while the position stays): "and look up".
- **Whip-to-face** (0.3 s glide): emphasis and reactions.
- **Through-the-window**: crossing inside ↔ outside.
- **Track the flyer** (look-at = moving bird): fly-off and launches.
- **Dutch hint** (camera.up slightly tilted, 3–5°): panic moments. Optional.

## 5. Review loop (mandatory)
After every camera change: `python build.py && npx hyperframes snapshot video --at <beat times> --no-end -o ../snapsN`, then open the contact sheet and check each frame for:
- black / flat single-color frames → camera inside geometry
- a frame full of one color/body part → the character is blocking, or the camera is too close
- the subject cut by the frame edge, or hidden behind a prop
- a label on top of a face or eye
Do 3–4 rounds; the first pass always has 4–6 bad cameras.
