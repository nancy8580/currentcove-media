import subprocess,numpy as np
from faster_whisper import WhisperModel
raw=subprocess.run(["ffmpeg","-v","error","-i","vo/raw.wav","-ac","1","-ar","16000","-f","f32le","-"],capture_output=True).stdout
a=np.frombuffer(raw,np.float32)
m=WhisperModel("small.en",device="cpu",compute_type="int8")
segs,_=m.transcribe(a,word_timestamps=True,initial_prompt="In 1971, Indian pilots hit one meeting room in Dacca using a tourist map. Four MiG-21s.")
with open('vo/words_raw.txt','w') as f:
  for s in segs:
    for w in s.words: f.write(f"{w.word.strip()} {int(w.start*1000)} {int(w.end*1000)}\n")
