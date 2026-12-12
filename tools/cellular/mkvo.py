import sys,json,wave,subprocess,numpy as np,os
sys.path.insert(0,'/home/claude/currentcove-media/tools'); from tight import load,tighten
ids=['hook','island','wheel','cells','strike','twist','end']
txt=["Britain built a prison where no prisoner could ever see another *face.*",
"Andaman Islands, 1906. Indians called it Kala Pani. The black *water.*",
"Seven wings spread out from one watchtower, like the spokes of a *wheel.*",
"Nearly seven hundred cells, each facing the back wall of the next wing. Every prisoner was *alone.*",
"It was designed to stop them sharing ideas. They answered with mass hunger *strikes.*",
"Then in 1942, Japan seized the islands. And British prisoners of war were locked inside the same *cells.*",
"Today only three wings still stand. A memorial to a prison built so no one could see a *face.*"]
SPS=[float(x) for x in os.environ.get('SPS','1.15,1.18,1.18,1.2,1.2,1.2,1.15').split(',')]
out=[];SC=[];t=0.0;lead=.05
for i,(k,s) in enumerate(zip(ids,txt)):
    a,sr=load(f'vo/b{i}.wav'); a=tighten(a,sr,cap=.2)
    w=wave.open('vo/_t.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes(a.clip(-32768,32767).astype(np.int16).tobytes());w.close()
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i','vo/_t.wav','-filter:a',f'atempo={SPS[i]}','vo/_t2.wav']);a,sr=load('vo/_t2.wav')
    vd=len(a)/sr
    d=lead+vd+(.12 if i==0 else .22)+(1.2 if i==len(ids)-1 else 0)
    if i==0: d=max(d,3.4)
    seg=np.zeros(int(d*sr)); seg[int(lead*sr):int(lead*sr)+len(a)]=a; out.append(seg)
    SC.append([k,round(t,3),round(t+d,3),round(t+lead,3),round(vd,3),s]); t+=d
y=np.concatenate(out).clip(-32768,32767).astype(np.int16)
w=wave.open('vo/voice.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes(y.tobytes())
json.dump({'SC':SC,'TOTAL':round(t,3)},open('vo/timing.json','w'));[print(s[:5]) for s in SC];print(t)
