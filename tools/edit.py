import json,subprocess,numpy as np,wave
# (clip,in,out)
S=[('a',5.36,12.62),('a',13.20,13.98),('a',14.42,15.20),('a',15.62,18.58),('a',19.16,22.24),('a',22.96,27.06),
('b',19.96,23.76),('b',24.14,25.40),('b',25.84,27.11),('b',27.37,27.84),('c',0.80,6.60),('c',20.66,23.40)]
S=[(c,round(i*30)/30,round(o*30)/30) for c,i,o in S]
sr=48000;A={}
for x in 'abc':
  p=subprocess.run(['ffmpeg','-v','error','-i',f'src/{x}.mp4','-af','highpass=f=75,afftdn=nr=8:nf=-45','-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout
  A[x]=np.frombuffer(p,np.float32)
out=[];t=0;m=[]
gaps={0:.12,5:.1,6:.1,9:.15,10:.2}
for k,(c,i,o) in enumerate(S):
  n=round((o-i)*sr);a=A[c][round(i*sr):round(i*sr)+n].copy();a=np.pad(a,(0,n-len(a)));f=int(.008*sr)
  a[:f]*=np.linspace(0,1,f);a[-f:]*=np.linspace(1,0,f);out.append(a)
  m.append(dict(clip=c,src=i,start=t,dur=o-i));t+=o-i
v=np.concatenate(out);json.dump(m,open('edl.json','w'));print('dur',t);[print(k,d) for k,d in enumerate(m)]
w=wave.open('voice_raw.wav','wb');w.setparams((1,2,sr,0,'NONE',''));w.writeframes((np.clip(v,-1,1)*32767).astype(np.int16).tobytes());w.close()
