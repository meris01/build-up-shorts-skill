# Build-Up Shorts: a Claude skill for viral 3D "build-up" explainer Reels

A Claude skill that makes complete 100–150 s vertical 3D-animated Reels/Shorts in the "build-up" format: a creature starts with the dumbest possible setup, each visual failure forces one smart fix added to **one continuous toon-outlined 3D world**, with no cuts, chunky pop-in labels, ✕/✓ icons, stamps, time skips, and a twist ending.

Claude does the whole pipeline: idea scoring → fact-check → script → **voice (automatic with the ElevenLabs connector)** → gap cutting → transcript → Three.js world inside [HyperFrames](https://hyperframes.heygen.com) → camera direction → graphics → Epidemic Sound SFX → snapshot review → render → final MP4 + caption.

## What's inside
```
build-up-shorts/
  SKILL.md                         # the workflow Claude follows
  references/
    story-formula.md               # script engine (problem → why → fix → name, false finish, myth flip)
    camera-direction.md            # one continuous camera: shot grammar, 9 move types, placement rules
    graphics-library.md            # overlay kit (labels, ✕/✓, stamps, cards, meters) + 3D graphics
    visual-system.md               # toon look, set that grows, text, sound
    voice.md                       # ElevenLabs connector (auto) or Google AI Studio (manual)
    engine-map.md                  # how to reuse the engine for a new reel
  assets/
    example-baby-bird/             # a complete shipped 125 s reel: scene_template.html + build.py + beats/facts/script
    engine/                        # hyperframes.json + package.json
  scripts/                         # cut_gaps.py, voice_boost.py, render_progress.sh
  research/                        # format analysis + idea playbook
```

## Install
**Claude Code:** copy the `build-up-shorts` folder into `~/.claude/skills/` (all projects) or `<your-project>/.claude/skills/` (one project).
```bash
git clone https://github.com/meris01/build-up-shorts-skill
cp -r build-up-shorts-skill/build-up-shorts ~/.claude/skills/
```
**Claude app (claude.ai / desktop):** download `build-up-shorts.zip` from this repo, then upload it under Settings → Capabilities → Skills.

## Requirements
- Node 18+ (for `npx hyperframes`), Python 3, ffmpeg on PATH
- **Epidemic Sound** connector, for sound effects
- Voice: the **ElevenLabs** connector (Claude generates the narration itself), or Google AI Studio (you paste the script and send Claude the WAV)

## Use
Just ask, e.g.:
> Make a build-up reel: "Never put a baby turtle in a fish bowl"

> Write a codebruh-style script about raising ducklings, then make the video

Claude scores the idea, writes and fact-checks the script, makes the voice, builds the 3D world, reviews snapshots of every beat (cameras, graphics, labels), and renders `<Title>.mp4` + `caption.txt`.

## Example output
`assets/example-baby-bird/` is the full source of "Never take a baby bird home before you look up" (125 s, 1080×1920, ~75 graphics events, one continuous camera).
