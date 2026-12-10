# Voice: ElevenLabs connector (automatic) or Google AI Studio (manual)

## Option A: ElevenLabs connector (preferred when connected)
If the **ElevenLabs connector** is connected in Claude (tools named like `creative_generate_speech`, `creative_list_voices`, `creative_design_voice`), Claude generates the voice itself. The user does **not** need to make the voice separately.

1. Check the connector: search the tools for "elevenlabs" / "generate_speech". If they exist, use this path.
2. Pick a voice: list voices and choose a calm, friendly, matter-of-fact storyteller (warm male or female, American English unless asked). If nothing fits, design one ("friendly documentary narrator, warm, clear, brisk pace").
3. Generate the narration **paragraph by paragraph** (one call per paragraph keeps the pacing even and lets you redo one line), or in one call if the text is short. Plain text only: no stage directions or tags in the text.
4. Save the files to `productions/<slug>/voice/part_XX.mp3`, then join them with ffmpeg into `voice_raw.wav`:
   `ffmpeg -f concat -safe 0 -i parts.txt -ar 48000 -ac 1 voice_raw.wav`
5. Continue with the normal pipeline: `cut_gaps.py` → transcribe → build.

Tell the user which voice you used, so the next episodes sound the same. Note the voice id in `narration.md`.

## Option B: Google AI Studio (when no voice connector is connected)
Give the user the narration as plain text (**no bracket tags**: AI Studio sometimes reads tags aloud, even `[whispering]`) plus a style prompt:
> Calm, friendly, matter-of-fact storyteller. Brisk, even pace with no dramatic pauses. Slight deadpan on short lines like "Big mistake." Warm and soft on the last line.

The user pastes it, generates the WAV and gives you the file.

## After either option
- `python scripts/cut_gaps.py voice_raw.wav video/assets/voiceover.wav --speed 1.2 --keep 0.18`
  - `--speed 1.0` if the user asks to keep the original speed.
- Scan the transcript for spoken tags or slips, and fix the anchor words (ASR mistakes) in `build.py` (`FIX = {...}`).
