import sys,json,wave,subprocess,numpy as np,os
sys.path.insert(0,'/home/claude/currentcove-media/tools'); from tight import load,tighten
ids=['hook','fort','cell','claim','plassey','twist','end']
txt=["A tiny prison cell in Calcutta helped Britain *conquer* India.",
"In June 1756, the Nawab of Bengal seized the British fort in *Calcutta*.",
"That night, British prisoners were shoved into the fort's lock-up. 14 feet by 18. The *Black Hole*.",
"A survivor, John Holwell, wrote that 146 went in, and only *23* came out alive.",
"Britain was furious. Robert Clive retook Calcutta, and at Plassey in 1757, the Nawab lost *Bengal*.",
"But historians later estimated about 64 prisoners, not 146. The horror story may have been *inflated*.",
"In 1940, protesters forced its monument off the square. And the cell itself? Its site hides beside Kolkata's *post office*."]
SPS=[float(x) for x in os.environ.get('SPS','1.22,1.27,1.27,1.27,1.28,1.28,1.25').split(',')]
out=[];SC=[];t=0.0;lead=.05
for i,(k,s) in enumerate(zip(ids,txt)):
    a,sr=load(f'vo/b{i}.wav'); a=tighten(a,sr,cap=.2)
    w=wave.open('vo/_t.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes(a.clip(-32768,32767).astype(np.int16).tobytes());w.close()
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i','vo/_t.wav','-filter:a',f'atempo={SPS[i]}','vo/_t2.wav']);a,sr=load('vo/_t2.wav')
    vd=len(a)/sr
    d=lead+vd+(.1 if i==0 else .16)+(.8 if i==len(ids)-1 else 0)
    if i==0: d=max(d,3.2)
    seg=np.zeros(int(d*sr)); seg[int(lead*sr):int(lead*sr)+len(a)]=a; out.append(seg)
    SC.append([k,round(t,3),round(t+d,3),round(t+lead,3),round(vd,3),s]); t+=d
y=np.concatenate(out).clip(-32768,32767).astype(np.int16)
w=wave.open('vo/voice.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes(y.tobytes())
json.dump({'SC':SC,'TOTAL':round(t,3)},open('vo/timing.json','w'));[print(s[:5]) for s in SC];print(t)
