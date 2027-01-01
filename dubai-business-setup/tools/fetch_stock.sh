#!/bin/bash
# Downloads the supporting footage (Mixkit Stock Video Free License clips and one Unsplash photo). Not committed: see README.
set -e
mkdir -p stock br
for n in 4813 914 307; do [ -f stock/$n.mp4 ] || curl -fsS -o stock/$n.mp4 https://assets.mixkit.co/videos/$n/$n-720.mp4; done
[ -f city.jpg ] || curl -fsS -o city.jpg "https://images.unsplash.com/photo-1512453979798-5ea266f8880c?w=3400&q=88&fm=jpg"
b(){ mkdir -p br/$1; ffmpeg -nostdin -v error -y -ss $2 -i stock/$3.mp4 -t $4 -vf "fps=30,scale=1260:-2:flags=lanczos,crop=1080:708:$5:0" -q:v 2 br/$1/%04d.jpg; }
b decide 2 4813 3.8 90 & b free 1 914 9.2 90 & b main 1 307 10.5 90 & wait
