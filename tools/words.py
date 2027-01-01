import sherpa_onnx,wave,numpy as np,sys,glob
d=glob.glob('models/sherpa-onnx-nemo-parakeet*')[0]+'/'
r=sherpa_onnx.OfflineRecognizer.from_transducer(encoder=d+'encoder.int8.onnx',decoder=d+'decoder.int8.onnx',joiner=d+'joiner.int8.onnx',tokens=d+'tokens.txt',num_threads=3,model_type='nemo_transducer')
for x in 'abc':
  w=wave.open(f'wav/{x}.wav');a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
  s=r.create_stream();s.accept_waveform(16000,a);r.decode_stream(s)
  out=[]
  for t,ts in zip(s.result.tokens,s.result.timestamps):
    if t.startswith(' ') or not out: out.append([ts,t.strip()])
    else: out[-1][1]+=t
  print(x,' '.join(f'{t:.2f}:{k}' for t,k in out))
