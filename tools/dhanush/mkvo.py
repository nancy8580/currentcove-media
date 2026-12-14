import sys,json,wave,subprocess,numpy as np,os
sys.path.insert(0,'/home/claude/currentcove-media/tools'); from tight import load,tighten
ids=['hook','train','wave','gone','ghost','twist','end']
txt=["In 1964, the sea *swallowed* an entire passenger train in India.",
"December 22nd, night. Train 653 leaves Pamban for *Dhanushkodi*, the port where boats left for Ceylon.",
"Near the end of the line, a cyclone hits. A wall of water, *seven metres* high.",
"The train overturns. More than a hundred people were on board. *No one* survived.",
"By morning, Dhanushkodi was gone. The government declared it a *ghost town,* unfit for living.",
"The bridge to the mainland was wrecked too. Six months to rebuild, they said. A young engineer, E. Sreedharan, did it in *45 days.*",
"Sixty years later, the station still stands in the sand. And the tracks still end at the *sea.*"]
SPS=[float(x) for x in os.environ.get('SPS','1.22,1.3,1.25,1.2,1.25,1.3,1.18').split(',')]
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
