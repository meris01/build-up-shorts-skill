#!/usr/bin/env bash
# Emit one line every time a HyperFrames render crosses another 20% of frames, then DONE / ERROR.
# Use as the command of a background monitor while `npx hyperframes render ... > render.log 2>&1` runs.
# usage: bash render_progress.sh render.log
L="$1"; step=20; next=$step
while true; do
  done_f=$(grep -oE '"framesCompleted":[0-9]+' "$L" 2>/dev/null | tail -1 | cut -d: -f2)
  total=$(grep -oE '"totalFrames":[0-9]+' "$L" 2>/dev/null | tail -1 | cut -d: -f2)
  if [ -n "$done_f" ] && [ -n "$total" ] && [ "$total" -gt 0 ]; then
    pct=$(( done_f * 100 / total ))
    while [ "$pct" -ge "$next" ] && [ "$next" -lt 100 ]; do echo "RENDER ${next}% ($done_f/$total frames)"; next=$(( next + step )); done
  fi
  if grep -qE "Render complete" "$L" 2>/dev/null; then echo "RENDER DONE 100%"; exit 0; fi
  if grep -qiE "Render failed|FATAL|Error: " "$L" 2>/dev/null; then echo "RENDER ERROR: $(grep -iE 'Render failed|FATAL|Error: ' "$L" | tail -1 | cut -c1-160)"; exit 1; fi
  sleep 20
done
