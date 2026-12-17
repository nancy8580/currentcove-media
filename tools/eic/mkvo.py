import sys,json,wave,subprocess,numpy as np,os
sys.path.insert(0,'/home/claude/currentcove-media/tools'); from tight import load,tighten
ids=['hook','charter','diwani','army','crown','twist','end']
txt=["A company once *ruled* India, with an army bigger than Britain's.",
"London, the last day of 1600. Queen Elizabeth signs a charter for merchants chasing one thing: *spices.*",
"In 1765, the Mughal emperor hands the Company the right to collect *taxes* in Bengal, Bihar and Orissa.",
"Indian money now pays for its soldiers. At its peak, the Company army has *280,000* men.",
"Then came 1857. The British Crown took India from the Company, and in 1874, Parliament *dissolved* it.",
"But here's the twist. In 2005, a Mumbai-born businessman bought the *name.*",
"Today, the East India Company sells *tea* in London. Once, it sold an empire."]
SPS=[float(x) for x in os.environ.get('SPS','1.12,1.22,1.2,1.2,1.2,1.15,1.12').split(',')]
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
