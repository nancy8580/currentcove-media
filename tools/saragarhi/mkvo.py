import sys,json,wave,subprocess,numpy as np,os
sys.path.insert(0,'/root/ccm/tools'); from tight import load,tighten
ids=['hook','post','siege','stand','twist','last','end']
txt=["In 1897, twenty-one soldiers stood against ten *thousand*.",
"Saragarhi was a tiny signal post on the frontier, flashing *mirror* messages between two forts that couldn't see each other.",
"On September 12th, thousands of tribesmen surrounded it. The fort's reply: help can't *come*.",
"Led by Havildar Ishar Singh, the twenty-one refused to leave, and held out for nearly *seven* hours.",
"Here's the twist. We know every minute, because their signaller, Gurmukh Singh, flashed the battle *live* to Fort Lockhart.",
"His last message: may I stop signalling, and pick up my *rifle*? Permission given. He fought on, *alone*.",
"All twenty-one won the Indian Order of Merit, and every September twelfth, the Army still salutes them. Twenty-one men, against ten *thousand*."]
SPS=[float(x) for x in os.environ.get('SPS','1.15,1.25,1.22,1.22,1.25,1.2,1.25').split(',')]
out=[];SC=[];t=0.0;lead=.05
for i,(k,s) in enumerate(zip(ids,txt)):
    a,sr=load(f'vo/b{i}.wav'); a=tighten(a,sr,cap=.2)
    w=wave.open('vo/_t.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes(a.clip(-32768,32767).astype(np.int16).tobytes());w.close()
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i','vo/_t.wav','-filter:a',f'atempo={SPS[i]}','vo/_t2.wav']);a,sr=load('vo/_t2.wav')
    vd=len(a)/sr
    d=lead+vd+(.1 if i==0 else .16)+(.8 if i==len(ids)-1 else 0)
    if i==0: d=max(d,3.4)
    seg=np.zeros(int(d*sr)); seg[int(lead*sr):int(lead*sr)+len(a)]=a; out.append(seg)
    SC.append([k,round(t,3),round(t+d,3),round(t+lead,3),round(vd,3),s]); t+=d
y=np.concatenate(out).clip(-32768,32767).astype(np.int16)
w=wave.open('vo/voice.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes(y.tobytes())
json.dump({'SC':SC,'TOTAL':round(t,3)},open('vo/timing.json','w'));[print(s[:5]) for s in SC];print(t)
