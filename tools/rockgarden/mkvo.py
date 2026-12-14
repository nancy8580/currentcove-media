import sys,json,wave,subprocess,numpy as np,os
sys.path.insert(0,'/home/claude/currentcove-media/tools'); from tight import load,tighten
ids=['hook','gorge','forest','secret','found','twist','end']
txt=["An Indian inspector secretly built an illegal *kingdom* in a forest.",
"Chandigarh, 1957. Road inspector Nek Chand starts carrying city *rubble* by bicycle into a hidden gorge.",
"The catch? Since 1902, that land was a protected *forest.* Nothing could be built there.",
"So he built in *secret.* Broken bangles, smashed crockery, old sinks, turned into thousands of figures.",
"In 1975, officials finally found it. Twelve acres of illegal art, facing *demolition.*",
"But the public took his side. The city gave him a *salary,* a title, and fifty workers.",
"Today: forty acres, five thousand sculptures, all built from *garbage,* and hidden for eighteen years."]
SPS=[float(x) for x in os.environ.get('SPS','1.18,1.28,1.26,1.28,1.26,1.25,1.18').split(',')]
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
