# Graphics library (overlay + 3D graphic kit)

Target density: **one new graphic every 1.5–3 s**, so the screen is never just "3D + caption" for more than 3 seconds. The baby-bird example has ~75 overlay events in 125 s, plus props that pop on words. All of these are already implemented in `assets/example-baby-bird/scene_template.html`. Copy them.

## 1. The overlay system
```js
O(html, startT, endT, posFn, {slam, rot, wob, upd})
```
- `posFn` returns `[x, y]` in 1080×1920 px each frame. `FX(540, 330)` = fixed. `A(() => worldVec3, dy, dx)` = **projected from a 3D anchor**, so the label rides on the object through camera moves (clamped to x 150–930 and y 170–1020, so it never hits the captions).
- Built-in animation: back-out pop over 0.26 s, fade-out over 0.2 s; `slam:1` = scale 2.3→1 (stamps); `rot` = a fixed tilt; `wob:1` = a shake (panic); `upd(d, t)` = a custom per-frame update (meters, bars).
- Card rows with `data-t` tick on at their word (`.row.on`).

## 2. Kit (CSS classes in the template)
| Graphic | Use for | Code |
|---|---|---|
| **Label** `.lab` (white / `.red` / `.blue` / `.green` / `.yel`) | short facts on objects | `lab("BRRR…","blue")` |
| **✕ / ✓ marker row** | wrong vs right | `mx("WON'T EAT","red")`, `mk("AIR HOLES")` |
| **Big name** `.lab.big` + `<small>` | the 3–5 "That's the ___" moments | `<div class="lab big"><small>THAT'S THE</small>WARM BOX</div>` |
| **Stamp** `.stamp` (+ slam, rot, white flash) | mistake calls, myth flip, the twist word | BIG MISTAKE / WRONG AGAIN / KIDNAPPED / MYTH |
| **Pill** `.pill` | stacked attributes | ☀️ WARM, 🌙 DARK, 🤫 QUIET, popping one per word |
| **Time-skip tag** `.pill.tag` | every time jump | ⏩ EVERY 10 MIN, ⏱️ UP TO 2 HOURS, 🌸 NEXT SPRING |
| **Checklist card** `.card` + rows | ID checks, step lists | LOOK AGAIN: Feathers / Stubby tail / Hops / Grips |
| **Meter card** `.bar` + `upd` | "barely uses its sense of smell", levels, progress | the bar drains from 100% to 12% |
| **SVG diagram card** | inside-the-body / x-ray / mechanism | throat-pouch cut-away with bread inside |
| **Floating emoji particles** | germs, hearts, Zzz, sweat | 🦠 drifting up from the cat's mouth |
| **"!!" / "?" bubbles** | reactions over heads (projected, wob) | parents screaming |
| **White flash** (`#flash`, 0.3–0.55 for 0.4 s) | under every stamp | |

## 3. 3D graphics (inside the world, not overlays)
These make it feel premium. Use at least 6 per reel:
- **Prop pops on its word**: back-out scale 0→1 (bread, milk, dropper, pencil, heating pad, basket).
- **State change on the prop**: the towel tints red when overheating; an orange glow plane on the warm half; the LED screen texture reads "LOW".
- **Mechanism animation**: lid flips on, opens on each peek; air holes punch in one by one with the pencil; the pad slides under one half.
- **Particle bursts**: falling crumbs, water drops, panic feathers, blossoms popping on trees (InstancedMesh).
- **Physical comedy**: the nest falls and bounces; the cat licks its paw; the bird shivers (high-frequency x jitter).
- **Environment change**: a day/night flicker for time skips (sky tint + light intensity), a spring blossom pop-in.
- **Canvas textures** (`ctex`) for any readable text in 3D: box labels ("SIZE 9"), cartons ("MILK"), screens, the channel logo.
- **Easter egg**: the channel logo on a fridge magnet and a mailbox.

## 4. Style rules
- Font: Nunito/Fredoka 900, white fill, 11–15 px `#1d1a1f` stroke with `paint-order: stroke fill`, and a hard 7 px drop shadow. Never thin type.
- Colors: red `#ff6161` danger, green `#38c172` ✓, yellow `#ffd84a` names, blue `#8fdcff` cold/neutral.
- Max **2 overlays on screen** at once (plus the caption). Stagger new ones by ≥ 0.4 s.
- Overlays enter **on the exact word** (`E.anchor`), never early.
- Every overlay gets an SFX (pop / click / ding / wrong / stamp).
