import sherpa_onnx,wave,numpy as np,sys
x=sys.argv[1];d='models/sherpa-onnx-whisper-medium.en/medium.en-'
r=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=d+'encoder.int8.onnx',decoder=d+'decoder.int8.onnx',tokens=d+'tokens.txt',num_threads=1)
w=wave.open(f'wav/{x}.wav');a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
s=r.create_stream();s.accept_waveform(16000,a);r.decode_stream(s);print(x,'WHISPER:',s.result.text)
