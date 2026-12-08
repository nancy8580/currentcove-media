import sys,json,wave,subprocess,numpy as np,os
sys.path.insert(0,'/home/claude/currentcove-media/tools'); from tight import load,tighten
ids=['hook','durbar','build','bill','head','memo','end']
txt=["India paid for a crown with six thousand *diamonds.* It's still locked in London.",
"In 1911, Britain's King was crowned Emperor of India in Delhi. But the Crown Jewels could not leave *England.*",
"So jewellers built a brand new crown. Over six thousand diamonds, and a thirty-two carat *emerald.*",
"The bill, sixty thousand pounds, was charged to the India *Office.*",
"The King wore it at the Durbar. Three and a half hours later, he wrote: it hurt my *head.*",
"Then it sailed back to London. In 1947, a royal note admitted it was bought with Indian *funds.*",
"It was never worn again. Today it sits in the Tower of London. Should it come *home?*"]
SPS=[float(x) for x in os.environ.get('SPS','1.08,1.08,1.08,1.08,1.08,1.08,1.06').split(',')]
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
