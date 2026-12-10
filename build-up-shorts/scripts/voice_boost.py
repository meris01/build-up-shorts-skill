"""Make the narration louder in a finished video WITHOUT re-rendering and WITHOUT turning the music/SFX down.
It layers the voiceover track again on top of the existing mix, then a peak limiter stops clipping.
The video stream is copied untouched.

usage: python voice_boost.py in.mp4 voiceover.wav out.mp4 [--gain 2.6]
  --gain 1.75 ~ +5 dB voice, 2.6 ~ +7 dB voice (what creators usually end up wanting)
needs: ffmpeg on PATH. Keep the original file as a backup; always boost from the ORIGINAL, never stack boosts.
"""
import argparse, subprocess

ap = argparse.ArgumentParser()
ap.add_argument("src"); ap.add_argument("voice"); ap.add_argument("dst")
ap.add_argument("--gain", type=float, default=2.6)
a = ap.parse_args()
fc = (f"[1:a]aresample=48000,pan=stereo|c0=c0|c1=c1,volume={a.gain}[v];[0:a]aresample=48000[m];"
      "[m][v]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.8:attack=3:release=60:level=disabled[a]")
subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", a.src, "-i", a.voice, "-filter_complex", fc,
                "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                "-movflags", "+faststart", a.dst], check=True)
r = subprocess.run(["ffmpeg", "-hide_banner", "-i", a.dst, "-af", "loudnorm=print_format=summary", "-f", "null", "-"], capture_output=True, text=True).stderr
print("\n".join(l for l in r.splitlines() if "Input Integrated" in l or "Input True Peak" in l))
