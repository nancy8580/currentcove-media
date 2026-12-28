import sys,json,wave,subprocess,numpy as np,os
sys.path.insert(0,'/root/ccm/tools'); from tight import load,tighten
ids=['hook','fence','fire','hit','high','guns','cease','count','end']
txt=["Ever heard how India beat *China* in 1967?",
"September 1967. Nathu La, a pass on the Sikkim border, 14,200 feet up. Indian soldiers are laying a wire *fence*.",
"A Chinese officer orders them to stop. A scuffle. Then a whistle, and Chinese machine guns open up on men standing in the *open*.",
"Dozens are hit in minutes. Five years after 1962, it looks like *defeat* again.",
"But India held the *high* ground. From Sebu La and Camel's Back, Indian spotters could see the Chinese bunkers below.",
"Indian guns fired for three days and nights. The Chinese guns sat lower, and fired almost *blind*.",
"September 15: ceasefire. Two weeks later at Cho La, Indian troops pushed the Chinese back nearly three *kilometres*.",
"India's count: 88 Indian soldiers killed. About *340* Chinese. China claims far fewer.",
"So, should every Indian know the name Nathu La? Yes, or *no*?"]
SPS=[float(x) for x in os.environ.get('SPS','1.0,1.06,1.06,1.04,1.06,1.06,1.06,1.06,1.0').split(',')]
out=[];SC=[];t=0.0;lead=.03
for i,(k,s) in enumerate(zip(ids,txt)):
    a,sr=load(f'vo/b{i}.wav'); a=tighten(a,sr,cap=.22)
    w=wave.open('vo/_t.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes(a.clip(-32768,32767).astype(np.int16).tobytes());w.close()
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i','vo/_t.wav','-filter:a',f'atempo={SPS[i]}','vo/_t2.wav']);a,sr=load('vo/_t2.wav')
    vd=len(a)/sr
    d=lead+vd+(.15 if i==0 else .3)+(1.4 if i==len(ids)-1 else 0)
    seg=np.zeros(int(d*sr)); seg[int(lead*sr):int(lead*sr)+len(a)]=a; out.append(seg)
    SC.append([k,round(t,3),round(t+d,3),round(t+lead,3),round(vd,3),s]); t+=d
y=np.concatenate(out).clip(-32768,32767).astype(np.int16)
w=wave.open('vo/voice.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes(y.tobytes());w.close()
json.dump({'SC':SC,'TOTAL':round(t,3)},open('vo/timing.json','w'));[print(s[:5]) for s in SC];print(t)
