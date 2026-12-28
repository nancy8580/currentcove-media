import subprocess,numpy as np,wave,json,sys
SR=48000;KEEP=float(sys.argv[1]);TEMPO=float(sys.argv[2]);LEAD=.12
raw=subprocess.run(["ffmpeg","-v","error","-i","vo/raw.wav","-ac","1","-ar",str(SR),"-f","s16le","-"],capture_output=True).stdout
x=np.frombuffer(raw,np.int16).astype(np.float32)/32768
h=SR//100;n=len(x)//h;r=np.array([np.sqrt(np.mean(x[i*h:(i+1)*h]**2)) for i in range(n)]);sil=r<0.008;runs=[];i=0
while i<n:
    if sil[i]:
        j=i
        while j<n and sil[j]:j+=1
        if j-i>=int(KEEP*100)+6:runs.append((i/100,j/100))
        i=j
    else:i+=1
cut=0;pts=[(0,0)];out=[];last=0
for a,b in runs:
    a2=a+KEEP/2;b2=b-KEEP/2;out.append(x[int(last*SR):int(a2*SR)]);pts.append((a2,a2-cut));cut+=b2-a2;last=b2;pts.append((b2,b2-cut))
out.append(x[int(last*SR):]);y=np.concatenate(out);pts.append((len(x)/SR,len(x)/SR-cut));P=np.array(pts);m=lambda t:float(np.interp(t,P[:,0],P[:,1]))
w=wave.open('vo/tight.wav','w');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((y*32767).astype(np.int16).tobytes());w.close()
subprocess.run(["ffmpeg","-y","-v","error","-i","vo/tight.wav","-af",f"atempo={TEMPO},adelay={int(LEAD*1000)}","-ar","48000","vo/voice.wav"])
W=[l.split() for l in open('vo/words_raw.txt') if l.strip()]
words=[dict(w=a,s=round(LEAD+m(int(s)/1000)/TEMPO,3),e=round(LEAD+m(int(e)/1000)/TEMPO,3)) for a,s,e in W]
d=float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0","vo/voice.wav"],capture_output=True,text=True).stdout)
json.dump(dict(W=words,TOTAL=round(d+1.0,2)),open('vo/timing.json','w'))
print(d);print(' '.join(f"{i}:{w['w']}@{w['s']}" for i,w in enumerate(words)))
