import sys,json,wave,subprocess,numpy as np,os
sys.path.insert(0,'/root/ccm/tools'); from tight import load,tighten
ids=['hook','kashmir','firm','upfront','arrive','deal2','end']
txt=["In 1948, India paid for two thousand army *jeeps*. Only 155 ever showed up.",
"A war was raging in Kashmir, and the army needed jeeps, *fast*.",
"So India's High Commissioner in London signed with an unknown firm. Its capital? Just 605 *pounds*.",
"India paid 65 percent upfront, without a single inspection *certificate*.",
"155 jeeps arrived. Not one could be put into *service*.",
"A second deal, for over a thousand jeeps, delivered just *49* in two years.",
"In 1955, the case was closed. Nothing found against anyone. Four months later, the man who signed it joined the *cabinet*."]
SPS=[float(x) for x in os.environ.get('SPS','1.22,1.2,1.22,1.2,1.15,1.2,1.18').split(',')]
out=[];SC=[];t=0.0;lead=.05
for i,(k,s) in enumerate(zip(ids,txt)):
    a,sr=load(f'vo/b{i}.wav'); a=tighten(a,sr,cap=.2)
    w=wave.open('vo/_t.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes(a.clip(-32768,32767).astype(np.int16).tobytes());w.close()
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i','vo/_t.wav','-filter:a',f'atempo={SPS[i]}','vo/_t2.wav']);a,sr=load('vo/_t2.wav')
    vd=len(a)/sr
    d=lead+vd+(.1 if i==0 else .2)+(2.0 if i==len(ids)-1 else 0)
    if i==0: d=max(d,4.4)
    seg=np.zeros(int(d*sr)); seg[int(lead*sr):int(lead*sr)+len(a)]=a; out.append(seg)
    SC.append([k,round(t,3),round(t+d,3),round(t+lead,3),round(vd,3),s]); t+=d
y=np.concatenate(out).clip(-32768,32767).astype(np.int16)
w=wave.open('vo/voice.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes(y.tobytes())
json.dump({'SC':SC,'TOTAL':round(t,3)},open('vo/timing.json','w'));[print(s[:5]) for s in SC];print(t)
