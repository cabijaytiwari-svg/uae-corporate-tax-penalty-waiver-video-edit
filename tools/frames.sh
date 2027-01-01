G="zscale=tin=bt709:t=linear,format=gbrpf32le,zscale=p=bt709,zscale=t=bt709:m=bt709:r=tv,format=yuv420p,eq=contrast=1.06:saturation=1.05:brightness=0.01,zscale=w=1080:h=1920:f=lanczos,unsharp=5:5:0.4"
python3 -c "
import json
for s in json.load(open('edl.json')):print(s['clip'],s['src'],s['dur'],round(s['start']*30),round(s['dur']*30))" | xargs -P4 -L1 bash -c 'ffmpeg -nostdin -v error -y -threads 2 -ss $1 -i src/$0.mp4 -vf "fps=30,'"$G"'" -frames:v $4 -q:v 2 -start_number $3 fr/%04d.jpg'
ls fr | wc -l
