import sys,json,wave,subprocess,numpy as np,os
sys.path.insert(0,'/home/claude/currentcove-media/tools'); from tight import load,tighten
ids=['hook','rule','army','odds','order','refuse','end']
txt=["In 1961, Portugal ordered its soldiers in Goa to fight to the *death.*",
"For over 450 years, Goa had been Portugal's. India asked for it back. Lisbon *refused.*",
"In December, more than 30,000 Indian troops moved in, by land, sea and *air.*",
"Facing them were about 3,500 poorly armed Portuguese *soldiers.*",
"Lisbon's order was brutal. Only victorious or dead soldiers. No *surrender.*",
"But on 19 December, Portugal's governor disobeyed, and signed the *surrender.* In about 36 hours, it was over.",
"Lisbon punished him, and refused to accept losing Goa until 1974. So was he a traitor, or a *hero?*"]
SPS=[float(x) for x in os.environ.get('SPS','1.28,1.24,1.22,1.2,1.15,1.24,1.2').split(',')]
out=[];SC=[];t=0.0;lead=.05
for i,(k,s) in enumerate(zip(ids,txt)):
    a,sr=load(f'vo/b{i}.wav'); a=tighten(a,sr,cap=.2)
    w=wave.open('vo/_t.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes(a.clip(-32768,32767).astype(np.int16).tobytes());w.close()
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i','vo/_t.wav','-filter:a',f'atempo={SPS[i]}','vo/_t2.wav']);a,sr=load('vo/_t2.wav')
    vd=len(a)/sr
    d=lead+vd+(.15 if i==0 else .22)+(1.25 if i==len(ids)-1 else 0)
    seg=np.zeros(int(d*sr)); seg[int(lead*sr):int(lead*sr)+len(a)]=a; out.append(seg)
    SC.append([k,round(t,3),round(t+d,3),round(t+lead,3),round(vd,3),s]); t+=d
y=np.concatenate(out).clip(-32768,32767).astype(np.int16)
w=wave.open('vo/voice.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes(y.tobytes())
json.dump({'SC':SC,'TOTAL':round(t,3)},open('vo/timing.json','w'));[print(s[:5]) for s in SC];print(t)
