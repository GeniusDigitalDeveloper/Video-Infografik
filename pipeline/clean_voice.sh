#!/usr/bin/env bash
# Light clean-up that keeps the voice natural: rumble high-pass, gentle denoise, 2.5:1 compression,
# loudness to -16 LUFS / -1.5 dBTP. Writes a 48 kHz WAV, an MP3 for the project and a 16 kHz copy for whisper.
# Usage: clean_voice.sh <in.wav> <out_basename>
set -euo pipefail
in="$1"; out="$2"
ffmpeg -v error -y -i "$in" -af "highpass=f=70,afftdn=nr=10:nf=-44,acompressor=threshold=-22dB:ratio=2.5:attack=8:release=120:makeup=2,loudnorm=I=-16:TP=-1.5:LRA=9" -ar 48000 -ac 2 -c:a pcm_s16le "$out.wav"
ffmpeg -v error -y -i "$out.wav" -c:a libmp3lame -b:a 192k "$out.mp3"
ffmpeg -v error -y -i "$out.wav" -ac 1 -ar 16000 "${out}_16k.wav"
