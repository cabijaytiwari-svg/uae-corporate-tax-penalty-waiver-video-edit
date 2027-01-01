import numpy as np,wave
sr=48000;D=38.0;N=int(D*sr);L=np.zeros((N,2));bpm=104;b=60/bpm;rng=np.random.default_rng(4)
def hz(m):return 440*2**((m-69)/12)
def add(s,t,g=1,p=.5):
  i=int(t*sr)
  if i>=N:return
  s=s[:N-i];L[i:i+len(s),0]+=s*g*np.cos(p*np.pi/2);L[i:i+len(s),1]+=s*g*np.sin(p*np.pi/2)
def tone(f,d,a,r,h):
  t=np.arange(int(d*sr))/sr;e=np.minimum(1,t/a)*np.minimum(1,(d-t)/r);return sum(k*np.sin(2*np.pi*f*n*t) for n,k in h)*e
def pluck(f):
  t=np.arange(int(.9*sr))/sr;return (np.sin(2*np.pi*f*t)+.35*np.sin(4*np.pi*f*t)*np.exp(-9*t)+.12*np.sin(6*np.pi*f*t)*np.exp(-16*t))*np.exp(-5.5*t)*np.minimum(1,t/.004)
ch=[(48,[60,64,67,71]),(43,[59,62,67,74]),(45,[60,64,69,72]),(41,[60,65,69,72])]
bar=4*b;nb=int(34.4/bar)
for k in range(nb+1):
  r,c=ch[k%4] if k<nb else ch[0];t=k*bar;d=bar+.5 if k<nb else 4
  if t>=D:break
  for j,m in enumerate(c):
    for det,p in((.997,.2),(1.003,.8)):add(tone(hz(m)*det,d,.35,.6,[(1,1),(2,.25),(3,.08)]),t,.035,p)
  add(tone(hz(r),d-.3,.03,.3,[(1,1),(2,.3)]),t,.11)
  if k==nb:break
  for s in range(8):
    m=c[[0,2,1,3,2,1,3,2][s]]+12;q=pluck(hz(m));add(q,t+s*b/2,.085,.3+.4*(s%2));add(q,t+s*b/2+.75*b,.025,.75-.5*(s%2))
  if k>=3:
    for s in range(4):
      x=np.arange(int(.25*sr))/sr
      if s%2==0:add(np.sin(2*np.pi*(48*x+ 9*(1-np.exp(-30*x))/3))*np.exp(-14*x),t+s*b,.26)
      n=np.diff(rng.standard_normal(int(.06*sr)+1));add(n*np.exp(-np.arange(len(n))/sr*70),t+(s+.5)*b,.022,.6)
t=np.arange(N)/sr;L*=(np.minimum(1,t/.5)*np.clip((37.6-t)/2,0,1))[:,None];L/=abs(L).max()/.7
def save(f,x):
  w=wave.open(f,'wb');w.setparams((2,2,sr,0,'NONE',''));w.writeframes((np.clip(x,-1,1)*32767).astype(np.int16).tobytes());w.close()
save('music.wav',L)
# soft whoosh/tick effects
L[:]=0
def whoosh(t0):
  n=int(.5*sr);x=np.fft.rfft(rng.standard_normal(n));f=np.fft.rfftfreq(n,1/sr);x*=np.exp(-((np.log2(f+1)-np.log2(900))**2)/1.2);s=np.fft.irfft(x,n);s/=abs(s).max();add(s*np.sin(np.linspace(0,np.pi,n))**2,t0-.2,.16)
def tick(t0):
  x=np.arange(int(.2*sr))/sr;add((np.sin(2*np.pi*1320*x)+.5*np.sin(2*np.pi*1980*x))*np.exp(-28*x)*np.minimum(1,x/.002),t0,.06)
for q in (2.6,4.85,8.8,11.73,14.8,18.9,27.05,31.5,34.2):whoosh(q)
for q in (7.6,12.9,21.6,24.9,28.0,30.0,32.3,33.5):tick(q)
save('sfx.wav',L)
