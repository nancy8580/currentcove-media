import sys,json,wave,subprocess,numpy as np,os
sys.path.insert(0,'/root/ccm/tools'); from tight import load,tighten
ids=['hook','lic','deal','how','speech','probe','end']
txt=["In 1957, the Prime Minister's own son-in-law stood up in Parliament, and exposed his *government*.",
"LIC was barely a year old, guarding the savings of *millions* of Indians.",
"Then it quietly bought one Calcutta businessman's shares. About 1.25 *crore* rupees, in six shaky companies.",
"Above the market *price*. Skipping its own investment *committee*.",
"On December 16th, Feroze Gandhi read out the deals in the Lok Sabha, one by *one*.",
"A judge held public hearings, and finished in just 24 days. The Finance Minister *resigned*.",
"The businessman got 22 years in jail. He was out in about *three*. And it all began with one man, standing up in *Parliament*."]
SPS=[float(x) for x in os.environ.get('SPS','1.28,1.25,1.3,1.22,1.27,1.27,1.27').split(',')]
out=[];SC=[];t=0.0;lead=.05
for i,(k,s) in enumerate(zip(ids,txt)):
    a,sr=load(f'vo/b{i}.wav'); a=tighten(a,sr,cap=.2)
    w=wave.open('vo/_t.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes(a.clip(-32768,32767).astype(np.int16).tobytes());w.close()
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i','vo/_t.wav','-filter:a',f'atempo={SPS[i]}','vo/_t2.wav']);a,sr=load('vo/_t2.wav')
    vd=len(a)/sr
    d=lead+vd+(.1 if i==0 else .16)+(.8 if i==len(ids)-1 else 0)
    if i==0: d=max(d,3.4)
    seg=np.zeros(int(d*sr)); seg[int(lead*sr):int(lead*sr)+len(a)]=a; out.append(seg)
    SC.append([k,round(t,3),round(t+d,3),round(t+lead,3),round(vd,3),s]); t+=d
y=np.concatenate(out).clip(-32768,32767).astype(np.int16)
w=wave.open('vo/voice.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes(y.tobytes())
json.dump({'SC':SC,'TOTAL':round(t,3)},open('vo/timing.json','w'));[print(s[:5]) for s in SC];print(t)
