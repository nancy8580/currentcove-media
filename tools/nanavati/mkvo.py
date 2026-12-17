import sys,json,wave,subprocess,numpy as np,os
sys.path.insert(0,'/home/claude/currentcove-media/tools'); from tight import load,tighten
ids=['hook','gun','flat','blitz','jury','court','end']
txt=["In 1959, a Bombay jury *freed* a man who had confessed.",
"Navy Commander Kawas Nanavati found out his wife loved another man. He took a *pistol* from navy stores, on a false excuse.",
"He went to the man's flat. Three shots. Then he turned himself *in.*",
"A tabloid called Blitz made him a national *hero.* Its price jumped eight times over.",
"The jury voted eight to one: *not guilty.* The judge called it perverse.",
"The High Court gave him *life.* The Supreme Court agreed.",
"Soon after, India phased out *jury* trials. Nanavati was pardoned after three years, and moved to Canada."]
SPS=[float(x) for x in os.environ.get('SPS','1.15,1.15,1.12,1.15,1.12,1.1,1.12').split(',')]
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
