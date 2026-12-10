---
name: build-up-shorts
description: Make "build-up" 3D explainer Reels/Shorts in the style reverse-engineered from @codebruh_ (85M plays in 16 days) — a creature or machine starts with the dumbest possible setup ("If you put your X in a box, it already has a home. But…"), every specific visual failure forces one smart fix that is added to ONE continuous toon-outlined 3D world (no cuts), with chunky pop-in labels, ✕/✓ icons, time-skip tags, and an ending that reverses, loops or closes the system. 100–150 s, ~200 wpm, wall-to-wall narration. Covers idea scoring, the script (problem → why → fix → name chain, false finish, mistake calls, myth flip, role-swap twists), narration voiced automatically through the ElevenLabs connector (or Google AI Studio), the Three.js/HyperFrames scene with a single gliding camera and a set that grows, captions, Epidemic Sound bed + SFX, and render. Use whenever the user wants a pet-care / "never do X to your pet" reel, a "how to raise / keep / build" explainer, a role-swap "alien keeps a human pet" style story, a "why does a grill need two holes" object build-up, a codebruh-style or "build-up" video, or a script in this format, even if they don't name the skill.
---

# Build-Up Shorts (@codebruh_ format)

Turn a subject ("baby squirrel", "dragon", "elevator") into a finished 1080×1920 vertical reel, **100–150 s**, in the format that took @codebruh_ from 0 to 85M plays in 16 days.

Research notes (if present, in `research/` next to this skill or `codebruh/` at the project root). Read them when you need evidence or examples:
- `analysis/03-script-formula.md`: the script engine with measured numbers
- `analysis/04-reel-breakdowns.md`: all 18 reels beat by beat, plus the pattern matrix
- `analysis/02-visual-language.md`: camera, art style, text and icon system
- `analysis/05-audio.md`: voice and sound measurements
- `strategy/playbook.md`: idea scoring, 20 pre-scored original ideas, titles, what not to copy

## The format in one sentence
A creature (or machine) starts with the **dumbest possible setup**, each **specific, visual failure** forces **one smart fix** that's **added to one continuous 3D world**, until it's complete, and the ending **reverses, loops or closes the system**.

## What actually wins (from 18 reels)
- **Living subjects with a face beat objects.** Top 6 = puppies, a human "pet", found kittens, ducks, an alien, hamster babies (5.6M–17M). Objects (grill, vending machine, ATM) top out around 2M.
- **Story beats beat checklists.** The top 6 average **3 "That's the ___" labels**; the bottom 6 average **6**. Use **3–5 named parts max**. Everything else moves as a story: time skips, the creature reacting, mistakes, a twist.
- **Role swap = the multiplier.** An unusual keeper describing normal habits as strange animal behavior ("he's leaking water from his skin… you think he's melting") got the most comments on the page.
- **Title = one "Never ___" beat placed at ~50%**, delivered as a false finish: "Now they have everything. **Until**…". Too late (the last 10 s) = the 1M tier.
- **Endings:** a reversal punchline > circular (the last line recreates the first situation) > closed system > "If you're ever [X], [title rule]. And that's how—" (the loop cut is what every weak reel used).
- **Zero cuts.** 14 of 18 reels are one continuous camera move. The weakest reel had 3 cuts.

## Requirements
Node + `npx hyperframes`, Python 3, ffmpeg, the **Epidemic Sound** connector (SFX/music), and a voice source: the **ElevenLabs connector** (Claude makes the voice itself) or Google AI Studio (the user makes it). Load the `hyperframes` and `hyperframes-cli` skills for CLI details before the first render.

Everything ships inside this skill:
- `assets/example-baby-bird/`: a complete shipped reel (scene_template.html + build.py + beats/facts/narration). **This is the engine: copy it and replace the scene-specific parts** (`references/engine-map.md`).
- `assets/engine/`: hyperframes.json + package.json for the `video/` folder.
- `scripts/`: `cut_gaps.py` (remove silences, optional speed-up), `voice_boost.py` (voice over the mix + limiter), `render_progress.sh`.
- `references/`: `story-formula.md` (script), `visual-system.md` (look), **`camera-direction.md`** (camera angles + moves + placement rules), **`graphics-library.md`** (overlay + 3D graphic kit), **`voice.md`** (ElevenLabs / AI Studio), `engine-map.md`.

## Pipeline
1. **Pick and score the idea** (≥ 9/12, see `references/story-formula.md` §1). Pick the sub-format: role-swap keeper / babies arc / self-sustaining system / object build-up.
2. **Fact-check first.** Pet and safety facts get shared as advice. Check every number and claim against a vet or reputable care source, and list the sources in the production folder (`facts.md`). Never ship advice you couldn't verify; cut the beat instead.
3. **Write the script** → `productions/<date>-<slug>/narration.md`, following `references/story-formula.md`: title, caption, narration (plain text, **no bracket tags**), and a voice style line.
4. **Voice** (`references/voice.md`): if the **ElevenLabs connector** is connected, generate the narration yourself (pick or design a calm storyteller voice, generate per paragraph, join to `voice_raw.wav`), so the user doesn't have to do anything. Otherwise give the user the text + style prompt for Google AI Studio and wait for their WAV.
5. **Tighten the voice:** `python scripts/cut_gaps.py voice_raw.wav video/assets/voiceover.wav --speed 1.2 --keep 0.18` (`--speed 1.0` if the user wants the original speed). Target ≈ 200 wpm. Check: words ÷ minutes.
6. **Transcribe:** `npx hyperframes transcribe video/assets/voiceover.wav` → `video/assets/transcript.json`.
7. **Beat sheet → world plan** (`references/visual-system.md` §1): one set, a list of props that appear on named words, camera waypoints on word anchors, labels, icons, and time-skip tags.
8. **Build the scene** from `assets/example-baby-bird/` (`references/engine-map.md`): the toon look and outlines, characters/creatures, props that pop on their words, then the **camera plan** (`references/camera-direction.md`: a new framing every 2–4 s, ≥5 move types, crane-in hook, pull-out ending) and the **graphics pass** (`references/graphics-library.md`: one new graphic every 1.5–3 s, ≥6 in-world 3D graphics, stamps on mistake calls).
9. **Sound:** a quiet Epidemic Sound bed + soft SFX on every prop pop, label and ✕/✓ (`references/visual-system.md` §7). Epidemic Sound only.
10. **Check by looking:** `python build.py`, then `npx hyperframes snapshot video --at <every beat midpoint> --no-end -o ../snapsN`. Read every contact sheet and fix black frames (camera inside a wall), body-filled frames (character blocking), arms over the subject and labels on faces. **Expect 3–4 rounds**; the first pass always has bad cameras.
11. **Render once** with fast settings: GPU auto, `--workers 2`, 75% internal resolution, no anti-aliasing (`python build.py 810 1440` then `npx hyperframes render video --fps 30 --workers 2 -o raw.mp4`, ≈18 min for 125 s). Run it in the background and report progress every 20% if the user asks.
12. **Deliver:** `python scripts/voice_boost.py raw.mp4 video/assets/voiceover.wav "<Title>.mp4" --gain 1.75`, plus `caption.txt` (caption + a pinned-comment question). For phone sharing, also make a smaller copy under 50 MB (`-b:v 2600k`).

Production folder:
```
productions/<date>-<slug>/
  facts.md                       # every claim + source
  narration.md                   # title, caption, narration, voice style
  beats.md                       # beat sheet: problem / why / fix / name / prop / camera / label
  scene_template.html  build.py  video/  <Title>.mp4  caption.txt
```

## Review checklist (run on the snapshots before rendering)
- [ ] Line 1 is a naive setup that's obviously not enough, and the first "But…" lands by ~4 s
- [ ] Every problem is a *picture* (you can freeze-frame it), and every fix *appears in the world* on its word
- [ ] Each next problem is caused or revealed by the last fix wherever possible
- [ ] 3–5 "That's the ___" labels max; 1 false finish ("Now… everything. Until…") at ~45–60% = the title beat
- [ ] At least 1 mistake call ("Big mistake." / "Wrong."), 1 myth flip, and 2+ time skips
- [ ] Ending is a reversal, circular or closed system (or a strong title recap + loop cut back to line 1)
- [ ] **No hard cuts.** The camera glides between waypoints; a new framing every 2–4 s; ≥5 move types (crane, push-in, pull-out, follow, orbit, tilt-up reveal, whip-to-face, through-window); the last 8–12 s pull out to the finished world
- [ ] No black or flat frames, no character blocking the subject, no arm over the subject (snapshot every beat)
- [ ] Graphics density: a new overlay or 3D graphic every 1.5–3 s; stamps + flash on mistake calls; checklist cards tick on their words; max 2 overlays at once
- [ ] Toon look: flat colors, thick black outlines, pastel set, one saturated hero color, paper grain
- [ ] Every frame has motion (breathing, wiggles, ripples, drifting smoke)
- [ ] Captions small and one word at ~60% height; labels chunky and on the object; numbers show both units (85°F / 29°C)
- [ ] 1–2 hidden easter-egg props with our logo; no watermark overlay
- [ ] Voice from 0.00 s to the last frame; music bed ~16 dB under the voice; SFX on every pop
