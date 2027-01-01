#!/bin/bash
# Rebuilds the video. Put the three source takes at src/a.mp4, src/b.mp4, src/c.mp4 first (see README).
set -e
cd "$(dirname "$0")"
for x in a b c; do [ -f src/$x.mp4 ] || { echo "missing src/$x.mp4"; exit 1; }; done
mkdir -p fr out output
bash tools/fetch_stock.sh
python3 tools/edit.py
ffmpeg -v error -y -i voice_raw.wav -af "equalizer=f=250:t=q:w=1:g=-2,equalizer=f=3500:t=q:w=1:g=2,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120,loudnorm=I=-16:TP=-1.5:LRA=7" -ar 48000 voice.wav
python3 tools/music.py
bash tools/mix.sh
bash tools/frames.sh
node tools/render.js "$PWD" all
bash tools/enc.sh "${1:-output/UAE_Corporate_Tax_Penalty_Waiver.mp4}"
