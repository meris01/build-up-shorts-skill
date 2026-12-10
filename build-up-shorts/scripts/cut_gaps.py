"""Tighten a generated narration: shorten every silence longer than --min-gap to --keep seconds,
trim leading silence, then speed the whole read up (default 1.3x). Output is 48 kHz stereo WAV.

usage: python cut_gaps.py voice_raw.wav voiceover.wav [--speed 1.3] [--keep 0.22] [--min-gap 0.3] [--noise -40]
needs: ffmpeg + ffprobe on PATH
"""
import argparse, re, subprocess

ap = argparse.ArgumentParser()
ap.add_argument("src"); ap.add_argument("dst")
ap.add_argument("--speed", type=float, default=1.3, help="atempo factor (0.5-2.0)")
ap.add_argument("--keep", type=float, default=0.22, help="seconds of silence to leave in each gap")
ap.add_argument("--min-gap", type=float, default=0.3, help="only gaps longer than this are shortened")
ap.add_argument("--noise", type=float, default=-40, help="silence threshold in dB")
a = ap.parse_args()

out = subprocess.run(["ffmpeg", "-hide_banner", "-i", a.src, "-af", f"silencedetect=noise={a.noise}dB:d={a.min_gap}", "-f", "null", "-"],
                     capture_output=True, text=True).stderr
st = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", out)]
en = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", out)]
dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", a.src],
                           capture_output=True, text=True).stdout)
keep, cur = [], 0.0
for s, e in zip(st, en):
    if s < 0.05: cur = max(0, e - 0.08); continue          # leading silence
    keep.append((cur, s + a.keep / 2)); cur = e - a.keep / 2
end = st[-1] + 0.3 if len(st) > len(en) else dur          # trailing silence
keep.append((cur, end))
parts = "".join(f"[0:a]atrim={x:.3f}:{y:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.01,afade=t=out:st={max(0, y - x - 0.012):.3f}:d=0.012[s{i}];"
                for i, (x, y) in enumerate(keep))
fc = parts + "".join(f"[s{i}]" for i in range(len(keep))) + f"concat=n={len(keep)}:v=0:a=1[c];[c]atempo={a.speed},aresample=48000[o]"
subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", a.src, "-filter_complex", fc, "-map", "[o]", "-ac", "2", a.dst], check=True)
new = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", a.dst], capture_output=True, text=True).stdout)
print(f"{len(keep)} pieces, {dur:.1f}s -> {new:.1f}s")
