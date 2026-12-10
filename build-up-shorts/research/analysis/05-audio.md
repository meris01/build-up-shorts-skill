# @codebruh_ — Audio

Measured from the audio track of all 18 reels (loudness every 0.25 s in `raw/visual_audio_stats.json`, word timing in `raw/transcripts/*.words.json`). These are measurements, not a listen-through, so the instrument and SFX details below are inferences.

## Voice
- **One narrator, the same voice in every reel**: calm, friendly, matter-of-fact male storyteller. No character voices.
- **Wall-to-wall narration.** The first word starts at 0.00 s and the last word ends on the final frame. Only 0.3–3% of each reel is quiet (below -40 dB).
- **~200 words per minute** with very short pauses (≥ 0.5 s only every 6–10 s). The speed is what makes 2–3 minutes feel short.
- **Steady level.** Speech peaks sit at about -17 dB in every reel (they're mixed the same way).
- Delivery: the voice drops and slows a little on "That's the ___" and punchlines ("Big mistake.", "Wrong."), then speeds back up on "But…".

## Bed under the voice
- In the gaps between words the level is **-32 to -36 dB**, about **15–18 dB under the voice**. True silence would be around -60 dB, so there's always a **quiet, continuous background bed** (soft music and/or room ambience) that never competes with the words.
- The bed doesn't drop out or build into a "drop". There are no music-driven moments. The story drives the pacing, not the soundtrack.

## Sound effects (inferred from the visuals and short transient peaks)
- Small, soft "foley" hits sync to on-screen actions: a prop snapping into place, a puppy tumbling, water splashing, the ✕ / ✓ icons popping, a label popping in.
- They're quiet and short. Nothing loud, no meme sounds.

## How to copy it (for our pipeline)
- Generate the voice first, keep it continuous, and speed to taste (our default is 1.2×, which already gives about 190–210 wpm for this kind of script).
- Music: one soft, warm, low-key track at **-16 dB under the voice** for the whole reel (Epidemic Sound: "playful", "curious", "documentary light", "lo-fi acoustic").
- SFX (Epidemic Sound): a soft pop/whoosh for every label and every prop that appears, a gentle thud or slide for each mistake, a soft "ding" on each ✓, and a "boing"/"splat" only for comedy beats in the absurd reels.
