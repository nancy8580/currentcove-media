import sys,json,wave,subprocess,numpy as np,os
sys.path.insert(0,'/home/claude/currentcove-media/tools'); from tight import load,tighten
ids=['hook','charter','plant','fire','dead','twist','end']
txt=["In 1955, a bomb meant for China's Premier was hidden on an Air India *plane.*",
"The Kashmir Princess was flying delegates and journalists from Hong Kong to a summit in *Indonesia.*",
"Premier Zhou Enlai was meant to be on board. An airport cleaner was offered 600,000 Hong Kong dollars to plant a time *bomb.*",
"Hours later, over the sea near Indonesia's Natuna Islands, the wing caught *fire.*",
"Sixteen people died. Only three Indian crew members *survived.*",
"But Zhou was never on board. An appendix operation had held him back. And some historians say he knew about the *plot.*",
"The cleaner fled to Taiwan, on a plane owned by the *CIA.* How much America knew is still debated."]
SPS=[float(x) for x in os.environ.get('SPS','1.3,1.26,1.26,1.24,1.2,1.26,1.22').split(',')]
out=[];SC=[];t=0.0;lead=.05
for i,(k,s) in enumerate(zip(ids,txt)):
    a,sr=load(f'vo/b{i}.wav'); a=tighten(a,sr,cap=.2)
    w=wave.open('vo/_t.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes(a.clip(-32768,32767).astype(np.int16).tobytes());w.close()
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i','vo/_t.wav','-filter:a',f'atempo={SPS[i]}','vo/_t2.wav']);a,sr=load('vo/_t2.wav')
    vd=len(a)/sr
    d=lead+vd+(.15 if i==0 else .22)+(1.4 if i==len(ids)-1 else 0)
    seg=np.zeros(int(d*sr)); seg[int(lead*sr):int(lead*sr)+len(a)]=a; out.append(seg)
    SC.append([k,round(t,3),round(t+d,3),round(t+lead,3),round(vd,3),s]); t+=d
y=np.concatenate(out).clip(-32768,32767).astype(np.int16)
w=wave.open('vo/voice.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes(y.tobytes())
json.dump({'SC':SC,'TOTAL':round(t,3)},open('vo/timing.json','w'));[print(s[:5]) for s in SC];print(t)
