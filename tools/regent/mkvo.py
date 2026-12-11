import sys,json,wave,subprocess,numpy as np,os
sys.path.insert(0,'/home/claude/currentcove-media/tools'); from tight import load,tighten
ids=['hook','mine','shoe','regent','stolen','sword','end']
txt=["In 2025, Louvre thieves walked right past a 140-carat diamond from *India.*",
"It was dug from the Kollur mine, near the Krishna river, around 1698. Over 400 carats, *rough.*",
"The British governor of Madras bought it, and sent it to London hidden in his son's *shoe.*",
"After two years of cutting, France's Regent paid 135,000 pounds for it, and gave it his *name.*",
"In 1792, it was stolen with the French crown jewels, and later found hidden in an attic *roof.*",
"France pawned it twice to raise cash. Napoleon bought it back, and put it on his *sword.*",
"Then in 2025, robbers grabbed eight crown jewels in minutes, and left it behind. Even the prosecutor couldn't explain *why.*"]
SPS=[float(x) for x in os.environ.get('SPS','1.16,1.16,1.16,1.17,1.18,1.17,1.16').split(',')]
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
