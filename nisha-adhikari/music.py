"""Original background music and sound effects, timed from build/timing.json."""
import json,wave,numpy as np
T=json.load(open('build/timing.json'));J=T['lines'];END=T['end'];sr=48000;N=int(END*sr);rng=np.random.default_rng(7)
M=np.zeros((N,2));X=np.zeros((N,2));hz=lambda m:440*2**((m-69)/12)
def add(B,s,t,g,p=.5):
  i=int(t*sr)
  if i<0 or i>=N:return
  s=s[:N-i];B[i:i+len(s),0]+=s*g*np.cos(p*np.pi/2);B[i:i+len(s),1]+=s*g*np.sin(p*np.pi/2)
def pad(m,d):
  t=np.arange(int(d*sr))/sr;e=np.minimum(1,t/.5)*np.clip((d-t)/.7,0,1);f=hz(m);return sum(np.sin(2*np.pi*f*r*t)+.25*np.sin(4*np.pi*f*r*t) for r in(.997,1.003))*e
def pluck(m):
  t=np.arange(int(.7*sr))/sr;f=hz(m);return (np.sin(2*np.pi*f*t)+.4*np.sin(4*np.pi*f*t)*np.exp(-9*t))*np.exp(-7*t)*np.minimum(1,t/.004)
def kick():
  x=np.arange(int(.3*sr))/sr;return np.sin(2*np.pi*(46*x+4*(1-np.exp(-28*x))))*np.exp(-11*x)
def noise(d,k):
  n=int(d*sr);return np.diff(rng.standard_normal(n+1))*np.exp(-np.arange(n)/sr*k)
b=60/96;bar=4*b;s5=next(l['a'] for l in J if l['scene']==5);s6=next(l['a'] for l in J if l['scene']==6)
ch=[(45,[57,60,64]),(41,[57,60,65]),(48,[55,60,64]),(43,[55,59,62])]
for k in range(int(END/bar)+1):
  t=k*bar;r,c=ch[k%4];hot=s5-.5<t<s6
  for j,m in enumerate(c):add(M,pad(m,bar+.6),t,.05,.25+.25*j)
  add(M,pad(r-12,bar+.3),t,.1)
  for s in range(8):add(M,pluck(c[[0,1,2,1,0,2,1,2][s]]+12),t+s*b/2,.075,.3+.4*(s%2))
  if k>=1 and t<s6:
    for s in range(4):
      if s%2==0 or hot:add(M,kick(),t+s*b,.3)
      add(M,noise(.05,80),t+(s+.5)*b,.02,.62)
      if hot and s%2:add(M,noise(.16,26),t+s*b,.05,.45)
t=np.arange(N)/sr;M*=(np.minimum(1,t/.3)*np.clip((END-t)/1.6,0,1))[:,None];M/=abs(M).max()/.7
def whoosh(t0):
  n=int(.5*sr);x=np.fft.rfft(rng.standard_normal(n));f=np.fft.rfftfreq(n,1/sr);x*=np.exp(-((np.log2(f+1)-9.8)**2)/1.2);s=np.fft.irfft(x,n);add(X,s/abs(s).max()*np.sin(np.linspace(0,np.pi,n))**2,t0-.25,.15)
def hit(t0,g=.3):add(X,kick(),t0,g);add(X,noise(.12,40),t0,g*.12)
for i in(2,3,4,5,6,7,8,9,14):whoosh(J[i]['a']-.15)
hit(J[4]['cap'][3][0],.4)
for i in(10,11,12,13):hit(J[i]['a'])
hit(J[9]['cap'][1][0]+.5,.3)
for n,B in(('music',M),('sfx',X)):
  with wave.open(f'build/{n}.wav','wb') as w:w.setparams((2,2,sr,0,'NONE',''));w.writeframes((np.clip(B,-1,1)*32767).astype('<i2').tobytes())
