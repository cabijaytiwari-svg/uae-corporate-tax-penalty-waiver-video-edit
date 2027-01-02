#!/bin/bash
# Rebuilds the video. Usage: ./build.sh <dir with ne_NP-google-medium.onnx and its .json>
set -e
cd "$(dirname "$0")"; mkdir -p build img ../output
g(){ [ -f img/$1.jpg ] || curl -fsS -o img/$1.jpg "https://images.unsplash.com/photo-$2?w=$3&q=85&fm=jpg"; }
g ktm 1605640840605-14ac1855827b 2800; g stupa 1558799401-1dcba79834c2 2400; g everest 1544735716-392fe2489ffa 2800; g ballot 1540910419892-4a36d2c3266c 2400
g yoga 1506126613408-eca07ce68773 2400; g sign 1450101499163-c8848c66ca85 2400; g flags 1571401835393-8c5f35328320 2400; g wheels 1526712318848-5f38e2740d44 2400
[ -n "$1" ] && python3 voice.py "$1"
python3 music.py
E=$(python3 -c "import json;print(json.load(open('build/timing.json'))['end'])")
ffmpeg -v error -y -i build/voice_raw.wav -i build/music.wav -i build/sfx.wav -filter_complex "[0]highpass=f=80,equalizer=f=3200:t=q:w=1:g=2,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120,loudnorm=I=-16:TP=-1.5:LRA=7,aresample=48000,aformat=channel_layouts=stereo,asplit[v][k];[1]volume=0.32[m];[m][k]sidechaincompress=threshold=0.03:ratio=5:attack=25:release=380[d];[v][d][2]amix=3:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=8" -ar 48000 -t $E build/mix.wav
node render.js all
ffmpeg -v error -y -framerate 30 -i build/fr/%04d.jpg -i build/mix.wav -vf "scale=in_range=pc:out_range=tv:out_color_matrix=bt709,format=yuv420p" -c:v libx264 -preset medium -crf 22 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -c:a aac -b:a 192k -movflags +faststart -t $E ../output/Nisha_Adhikari_Niyukti_Vivad.mp4
echo done
