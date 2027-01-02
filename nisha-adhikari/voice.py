"""Nepali narration (Piper ne_NP-google-medium). Usage: voice.py <dir with the voice model>
Writes build/voice_raw.wav and build/timing.json (line and caption times)."""
import sys,json,wave,os,numpy as np
from piper_tts import PiperVoice,SynthesisConfig
SPK=2;SR=48000
# (scene, pause after in s, caption with | between chunks and *highlight*, spoken text if it differs)
LINES=[
(1,.25,"एउटा नियुक्तिले अहिले|*सत्तारूढ दलभित्रै*|विवाद निम्त्याएको छ।",None),
(1,.45,"*कुरा के हो?*",None),
(2,.3,"सरकारले अभिनेत्री|*निशा अधिकारीलाई*|नेपाल आरोग्य पर्यटन वर्ष|*२०२७* को राष्ट्रिय संयोजक|*नियुक्त* गरेको छ।","सरकारले अभिनेत्री|निशा अधिकारीलाई|नेपाल आरोग्य पर्यटन वर्ष|दुई हजार सत्ताइसको राष्ट्रिय संयोजक|नियुक्त गरेको छ।"),
(2,.45,"सुविधा पर्यटन बोर्डको|*निर्देशक सरह* हुनेछ।",None),
(3,.3,"उनी गत चुनावमा|*काठमाडौँ–५* बाट|उम्मेदवार थिइन् र|*९१ मत* पाएकी थिइन्।","उनी गत चुनावमा|काठमाडौँ पाँचबाट|उम्मेदवार थिइन् र|एकानब्बे मत पाएकी थिइन्।"),
(3,.3,"अहिले उनको *योग्यता*|र *छनोट प्रक्रियामाथि*|प्रश्न उठेको छ।",None),
(3,.5,"रास्वपाकै सांसद|*ज्वाला संग्रौलाले*|नियुक्ति *खारेज* गर्न|माग गरेकी छन्।",None),
(4,.3,"समर्थकहरू भने उनको|*सगरमाथा आरोहण,*|*योग* र *मिडियाको* अनुभव|यो कामका लागि|*उपयोगी* भएको बताउँछन्।",None),
(4,.5,"उनी आफू अहिले|*कुनै दलको सदस्य नभएको*|बताउँछिन्।",None),
(5,.3,"हाम्रो विरोध|*व्यक्तिसँग होइन,*|*प्रक्रियासँग* हो।",None),
(5,.22,"सरकार, छनोटको मापदण्ड|*सार्वजनिक गर।*",None),
(5,.22,"नियुक्तिमाथि|*पुनर्विचार गर।*",None),
(5,.22,"*खुला प्रतिस्पर्धाबाट*|योग्य व्यक्ति छान।","खुला प्रतिस्पर्धाबाट|योग्य व्यक्ति छानऽ।"),
(5,1.4,"*जनताको आवाजको*|सम्मान गर।",None),
(6,.3,"*तपाईंलाई के लाग्छ?*",None),
(6,0,"कमेन्टमा आफ्नो|*विचार लेख्नुहोस्।*",None)]
if __name__=='__main__':
  os.makedirs('build',exist_ok=True)
  v=PiperVoice.load(sys.argv[1]+'/ne_NP-google-medium.onnx')
  n=lambda s:sum(1 for p in v.phonemize(s) for c in p if c not in 'ˈˌː ̃')
  out=[np.zeros(int(.3*SR))];t=.3;J=[]
  for sc,gap,cap,spk in LINES:
    parts=(spk or cap).replace('*','').split('|')
    x=np.concatenate([c.audio_float_array for c in v.synthesize(' '.join(parts),SynthesisConfig(speaker_id=SPK,length_scale=.89,noise_scale=.5,noise_w_scale=.6))])
    k=np.flatnonzero(abs(x)>.012);x=x[max(0,k[0]-400):k[-1]+1500]
    x[-600:]*=np.linspace(1,0,600)
    x=np.interp(np.arange(int(len(x)*SR/22050))*22050/SR,np.arange(len(x)),x);x*=.11/np.sqrt((x**2).mean())
    d=len(x)/SR;w=np.cumsum([0]+[n(p) for p in parts]);w=w/w[-1]*d
    J.append(dict(scene=sc,a=round(t,3),b=round(t+d,3),cap=[[round(t+w[i],3),round(t+w[i+1],3),c] for i,c in enumerate(cap.split('|'))]))
    out+=[x,np.zeros(int(gap*SR))];t+=d+gap
  end=round(t+1.6,2);y=np.concatenate(out+[np.zeros(int(1.6*SR))])
  with wave.open('build/voice_raw.wav','wb') as f:f.setparams((1,2,SR,0,'NONE',''));f.writeframes((np.clip(y,-1,1)*32767).astype('<i2').tobytes())
  json.dump(dict(end=end,lines=J),open('build/timing.json','w'),ensure_ascii=False,indent=0)
  print('length',end)
  for j in J:print(j['scene'],j['a'],j['b'],j['cap'][0][2])
