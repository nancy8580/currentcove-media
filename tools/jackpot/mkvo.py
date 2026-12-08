import sys,json,wave,subprocess,numpy as np,os
sys.path.insert(0,'/home/claude/currentcove-media/tools'); from tight import load,tighten
ids=['hook','sub','camp','radio','swim','sink','end']
txt=["In 1971, a Bengali song on Indian radio was a secret order to *attack.*",
"Months earlier, Bengali sailors had escaped a Pakistani submarine in *France,* and reached India.",
"At a secret Indian Navy camp in *Plassey,* hundreds trained to swim with limpet mines.",
"Then Kolkata's Akashvani played two songs. The second meant: strike *tonight.*",
"Swimmers with fins, a knife and one mine each hit four ports in the same *night.*",
"In Chittagong, ships carrying thousands of tons of arms went *down.* Pakistan never imagined swimmers could do this.",
"Codename: Operation *Jackpot.* Would you have caught the signal hidden in a song?"]
SPS=[float(x) for x in os.environ.get('SPS','1.06,1.06,1.06,1.05,1.06,1.07,1.03').split(',')]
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
