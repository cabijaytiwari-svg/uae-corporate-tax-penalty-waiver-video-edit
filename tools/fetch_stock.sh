#!/bin/bash
# Downloads the supporting footage. It is not committed: the licences cover use in a video, not re-hosting the files.
set -e
mkdir -p stock br/notice br/months br/credit br/sign
for n in 4533 42629 308 241; do curl -fsS -o stock/s_$n.mp4 https://assets.mixkit.co/videos/$n/$n-720.mp4; done
curl -fsS -o city.jpg "https://images.unsplash.com/photo-1512453979798-5ea266f8880c?w=3400&q=88&fm=jpg"
b(){ ffmpeg -nostdin -v error -y -ss $2 -i stock/s_$3.mp4 -t $4 -vf "fps=30,$5" -q:v 2 br/$1/%04d.jpg; }
b notice 2.5 4533 2.9 "scale=1260:-2:flags=lanczos,crop=1080:708:150:0"
b months 3 42629 4.7 "scale=1260:-2:flags=lanczos,crop=1080:708:90:0,eq=brightness=0.05:contrast=1.1"
b credit 2 308 5.1 "scale=1260:-2:flags=lanczos,crop=1080:708:60:0"
b sign 3 241 3.5 "crop=560:720:330:0,scale=620:-2"
