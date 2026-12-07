import sys,json,wave,subprocess,numpy as np,os
sys.path.insert(0,'/home/claude/currentcove-media/tools'); from tight import load,tighten
ids=['hook','deep','power','lab','ghost','first','shut']
txt=["The real KGF was a gold mine three kilometres deep. And it caught *ghosts.*",
"Its Champion Reef shaft went 3,200 metres down. One of the deepest on *Earth.*",
"In 1902, a waterfall 130 kilometres away powered it. Before Bengaluru even had *streetlights.*",
"In the 1960s, scientists hauled detectors 2.3 kilometres *underground.*",
"They were hunting neutrinos. Ghost particles that fly straight through the whole *planet.*",
"In 1965, they caught the first neutrinos born in Earth's sky. A world *first.*",
"In 2001, the mines shut. So, gold mine, or ghost *trap?*"]
SPS=[float(x) for x in os.environ.get('SPS','1.22,1.2,1.2,1.2,1.2,1.2,1.16').split(',')]
out=[];SC=[];t=0.0;lead=.05
for i,(k,s) in enumerate(zip(ids,txt)):
    a,sr=load(f'vo/b{i}.wav'); a=tighten(a,sr,cap=.2)
    w=wave.open('vo/_t.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes(a.clip(-32768,32767).astype(np.int16).tobytes());w.close()
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i','vo/_t.wav','-filter:a',f'atempo={SPS[i]}','vo/_t2.wav']);a,sr=load('vo/_t2.wav')
    vd=len(a)/sr
    d=lead+vd+(.12 if i==0 else .3)+(1.6 if i==len(ids)-1 else 0)
    if i==0: d=max(d,3.2)
    seg=np.zeros(int(d*sr)); seg[int(lead*sr):int(lead*sr)+len(a)]=a; out.append(seg)
    SC.append([k,round(t,3),round(t+d,3),round(t+lead,3),round(vd,3),s]); t+=d
y=np.concatenate(out).clip(-32768,32767).astype(np.int16)
w=wave.open('vo/voice.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes(y.tobytes())
json.dump({'SC':SC,'TOTAL':round(t,3)},open('vo/timing.json','w'));[print(s[:5]) for s in SC];print(t)
