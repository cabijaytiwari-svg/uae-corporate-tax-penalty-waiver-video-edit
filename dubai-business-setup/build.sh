#!/bin/bash
# Rebuilds the video. Needs: ffmpeg, Node with Playwright Chromium, Inter Display, Python 3 with numpy and "sherpa-onnx<2",
# and the Kokoro voice model unpacked at models/kokoro-en-v0_19 (see README).
set -e
cd "$(dirname "$0")"
mkdir -p out
(python3 tools/voice.py && python3 tools/music.py && bash tools/mix.sh) & a=$!
bash tools/fetch_stock.sh & b=$!
wait $a; wait $b
node tools/render.js . all
ffmpeg -v error -y -framerate 30 -i out/%04d.jpg -i mix.wav -vf "scale=in_range=pc:out_range=tv:out_color_matrix=bt709,format=yuv420p" -c:v libx264 -preset medium -crf 18 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -c:a aac -b:a 192k -movflags +faststart -t 30 "${1:-../output/Dubai_Free_Zone_vs_Mainland.mp4}"
