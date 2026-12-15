import sys,json,wave,subprocess,numpy as np,os
sys.path.insert(0,'/home/claude/currentcove-media/tools'); from tight import load,tighten
ids=['hook','invent','how','ww1','dday','today','end']
txt=["On D-Day, the beaches were blasted open by a weapon named after *Bangalore.*",
"1912, Bangalore. A British officer of the Madras Sappers needed a way through deadly wire and *booby traps.*",
"The answer was brutally simple. Steel pipes packed with *explosive,* screwed together, and pushed under the wire.",
"By 1916, Indian sappers were carrying it into the *First World War.*",
"June 6th, 1944. On *Omaha Beach,* American engineers slid these tubes under German wire and blew a path.",
"More than a hundred years later, armies still use it. And its name is still *Bangalore.*",
"Today, Bengaluru is known for software. Its first global export was a *weapon.*"]
SPS=[float(x) for x in os.environ.get('SPS','1.24,1.2,1.2,1.15,1.2,1.18,1.14').split(',')]
out=[];SC=[];t=0.0;lead=.05
for i,(k,s) in enumerate(zip(ids,txt)):
    a,sr=load(f'vo/b{i}.wav'); a=tighten(a,sr,cap=.2)
    w=wave.open('vo/_t.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes(a.clip(-32768,32767).astype(np.int16).tobytes());w.close()
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i','vo/_t.wav','-filter:a',f'atempo={SPS[i]}','vo/_t2.wav']);a,sr=load('vo/_t2.wav')
    vd=len(a)/sr
    d=lead+vd+(.1 if i==0 else .16)+(.9 if i==len(ids)-1 else 0)
    if i==0: d=max(d,3.0)
    seg=np.zeros(int(d*sr)); seg[int(lead*sr):int(lead*sr)+len(a)]=a; out.append(seg)
    SC.append([k,round(t,3),round(t+d,3),round(t+lead,3),round(vd,3),s]); t+=d
y=np.concatenate(out).clip(-32768,32767).astype(np.int16)
w=wave.open('vo/voice.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes(y.tobytes())
json.dump({'SC':SC,'TOTAL':round(t,3)},open('vo/timing.json','w'));[print(s[:5]) for s in SC];print(t)
