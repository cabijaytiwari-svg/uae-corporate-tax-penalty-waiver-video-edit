# Narration: synthesises each line with Kokoro (sherpa-onnx<2, model in models/kokoro-en-v0_19) and places it on a 30 s track.
import sherpa_onnx as so,numpy as np,wave
d='models/kokoro-en-v0_19/';SID,SPEED,D=6,1.05,30.0
L=[(.2,"Opening a business in Dubai? First, decide: free zone, or mainland?"),
(4.7,"It depends on your activity, and where you want to operate."),
(7.87,"In a free zone, a qualifying company pays zero percent tax on qualifying income,"),
(13.26,"and nine percent on non-qualifying income."),
(16.3,"On the mainland, you pay zero percent on your first three hundred and seventy-five thousand dirhams of taxable income."),
(23.75,"Above that, you pay nine percent."),
(25.94,"So check your activity, before you choose your zone.")]
t=so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(kokoro=so.OfflineTtsKokoroModelConfig(model=d+'model.onnx',voices=d+'voices.bin',tokens=d+'tokens.txt',data_dir=d+'espeak-ng-data'),num_threads=4)))
sr=t.sample_rate;out=np.zeros(int(D*sr));end=0
for s,x in L:
  a=np.array(t.generate(x,sid=SID,speed=SPEED).samples);k=np.where(abs(a)>.008)[0];a=a[max(0,k[0]-400):k[-1]+1500]
  a[-600:]*=np.linspace(1,0,600);i=int(s*sr);assert s>=end,(s,end);out[i:i+len(a)]+=a;end=s+len(a)/sr;print(s,round(end,2),x)
w=wave.open('voice_raw.wav','wb');w.setparams((1,2,sr,0,'NONE',''));w.writeframes((np.clip(out,-1,1)*32767).astype('<i2').tobytes());w.close()
