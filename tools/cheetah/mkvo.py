import sys,json,wave,subprocess,numpy as np,os
sys.path.insert(0,'/home/claude/currentcove-media/tools'); from tight import load,tighten
ids=['hook','akbar','extinct','jet','kuno','cubs','end']
txt=["A prince shot India's last three *cheetahs*, from a car, at night.",
"Once, cheetahs hunted for kings. Emperor Akbar kept a *thousand* of them in his stables.",
"Then came the guns. Trapped and shot for sport, the cheetah vanished. In 1952, India declared it *extinct.*",
"Seventy years later, a jumbo jet flew to Namibia to bring back *eight* cheetahs.",
"September 2022. They walked into *Kuno* National Park. Twelve more followed from South Africa.",
"Then, in March 2023, one of them gave birth to four *cubs.* The first born in India in over seventy years.",
"The cat India lost was born again on Indian soil. And it all began with three shots in the *dark.*"]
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
