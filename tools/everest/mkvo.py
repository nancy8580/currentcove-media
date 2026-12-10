import sys,json,wave,subprocess,numpy as np,os
sys.path.insert(0,'/home/claude/currentcove-media/tools'); from tight import load,tighten
ids=['hook','kang','peak15','sikdar','feet','name','end']
txt=["In 1852, an Indian found the tallest mountain on Earth, without ever *climbing* it.",
"Back then, the world believed the highest peak was this one. *Kangchenjunga.*",
"But British surveyors had spotted a mystery summit, Peak Fifteen, from 190 kilometres *away.*",
"A Bengali mathematician, Radhanath Sikdar, crunched their numbers. Peak Fifteen was *higher.*",
"His answer was exactly 29,000 feet. His boss added two, so it wouldn't look *rounded.*",
"In 1865, it got a name. Not his. *Everest,* after a former British Surveyor General.",
"Even Everest objected, saying Indians couldn't pronounce it. So whose name should it carry? His, or *Sikdar's?*"]
SPS=[float(x) for x in os.environ.get('SPS','1.15,1.14,1.16,1.16,1.16,1.16,1.15').split(',')]
out=[];SC=[];t=0.0;lead=.05
for i,(k,s) in enumerate(zip(ids,txt)):
    a,sr=load(f'vo/b{i}.wav'); a=tighten(a,sr,cap=.2)
    w=wave.open('vo/_t.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes(a.clip(-32768,32767).astype(np.int16).tobytes());w.close()
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i','vo/_t.wav','-filter:a',f'atempo={SPS[i]}','vo/_t2.wav']);a,sr=load('vo/_t2.wav')
    vd=len(a)/sr
    d=lead+vd+(.12 if i==0 else .3)+(1.3 if i==len(ids)-1 else 0)
    if i==0: d=max(d,3.2)
    seg=np.zeros(int(d*sr)); seg[int(lead*sr):int(lead*sr)+len(a)]=a; out.append(seg)
    SC.append([k,round(t,3),round(t+d,3),round(t+lead,3),round(vd,3),s]); t+=d
y=np.concatenate(out).clip(-32768,32767).astype(np.int16)
w=wave.open('vo/voice.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes(y.tobytes())
json.dump({'SC':SC,'TOTAL':round(t,3)},open('vo/timing.json','w'));[print(s[:5]) for s in SC];print(t)
