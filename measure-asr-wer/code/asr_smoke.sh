#!/usr/bin/env bash
# Free local ASR check: macOS `say` makes a clip, whisper-cli transcribes it, wer.py scores it.
set -euo pipefail
M=${WHISPER_MODEL:-$HOME/.cache/whisper-models/ggml-medium.bin}
T="please hold while we connect your call to the delivery team"
W=$(mktemp -d)
say -o "$W/a.aiff" "$T"
afconvert -f WAVE -d LEI16@16000 -c 1 "$W/a.aiff" "$W/a.wav"
whisper-cli -m "$M" -f "$W/a.wav" -l en -nt -np 2>/dev/null > "$W/hyp.txt"
echo "hyp: $(tr -s ' \n' ' ' < "$W/hyp.txt")"
python3 "$(dirname "$0")/wer.py" "$T" "@$W/hyp.txt" --max 0.2
