# Engine map: reuse the baby-bird engine for any new reel

`assets/example-baby-bird/` is a complete, shipped 125 s reel (toon Three.js world inside HyperFrames). Copy both files into a new production folder and replace only the scene-specific parts.

## build.py (Python)
| Section | Reuse? | What to change |
|---|---|---|
| transcript load + `FIX` ASR slips + `find()` / `at()` | reuse | the `FIX` dict |
| `P = dict(key="phrase", ...)` → `E` anchor times | **rewrite** | one key per beat word |
| captions (1–2 words, 62 px, y 1130) | reuse | nothing |
| `tr(name, start, dur, vol, ms, fin, fout, lane)` audio helper | reuse | |
| SFX timeline | **rewrite** | one SFX per visual event, keyed on `e["..."]` |
| template fill (`__END__`, `__DATA__`, `__AUDIO__`, `__RW__`, `__RH__`) | reuse | |
It prints `MISSING SFX: [...]`. Download those from Epidemic Sound before rendering.

## scene_template.html (JS module)
| Block | Reuse? | Notes |
|---|---|---|
| HyperFrames clock + `host.render(t)` + `buildReady` | reuse | everything is a pure function of `t` |
| Toon `M(color)` (MeshToonMaterial + 3-step gradient), NoToneMapping | reuse | |
| **Screen-space outline** `OLM` shader + `onorm()` smoothed normals + `addOutlines()` | reuse | 3 px at 810 wide; flag meshes with `userData.ol` |
| Builders: `mesh`, `box` (rounded `rbox`), `sph`, `limb`, `ctex`/`redraw`, `blob` shadows | reuse | |
| Lights + vertex-color sky dome + fog | reuse | sky tint drives the day/night flicker |
| Ground, sidewalk, street, instanced grass/flowers, bg trees, hills, clouds | reuse/adapt | outdoor sets |
| `human()` rig + `expr()` faces (smile, grin, o, scream, worry) + `walk()`/`idle()` | reuse | change the colors/outfit only |
| `bird()` rig + `bpose()` (hop, flap, gape, shiver, tail wag, head look) | reuse | a template for any small creature: change the parts |
| Cat (sit, tail swish, paw lick) | reuse/adapt | |
| PATH waypoints `[t, x, z, ry?, back?]` + smoothed facing + distance-based walk phase | reuse | rewrite the waypoints |
| Per-character pose windows (`bump(t,a,b)` blends) | **rewrite** | crouch / carry / reach / hold / phone |
| Props + their `update*()` timelines | **rewrite** | |
| Camera `KF` + recursive `camK` blend | reuse system, **rewrite keys** | read `camera-direction.md` |
| Overlay kit `O()`, `A()`, `FX()`, `lab/mx/mk/card/tag`, stamps, flash, grain, vignette | reuse | read `graphics-library.md` |
| `host.render` order: world → `updateMatrixWorld` → dependent objects → camera → render → overlays | reuse | children that read world positions must update after their parents |

## Gotchas found in production
- Call `scene.updateMatrixWorld(true)` between updates that read another object's world position (box → bird → props).
- Canvas textures must be re-flagged `needsUpdate` on the first frames (`host.__n` trick), or they render blank in the renderer.
- `three@0.184.0/+esm` from jsdelivr works; keep the import pinned.
- Render: `python build.py 810 1440` then `npx hyperframes render --fps 30 --workers 2 -o ../raw.mp4` (≈18 min for 3,763 frames). A "lint issues" line in the log is not an error.
- Epidemic Sound signed URLs expire within minutes: curl them right after `DownloadSoundEffect` (`--ssl-no-revoke --retry 5 -C -` on Windows), then verify the length with `ffmpeg -i f -f null -`.
