import sys,json,wave,subprocess,numpy as np,os
sys.path.insert(0,'/root/ccm/tools'); from tight import load,tighten
ids=['hook','move','road','empty','coins','buyback','end']
txt=["A Sultan once ordered an entire *city* to move.",
"In 1327, Muhammad bin Tughluq shifted his capital from Delhi to Daulatabad, nearly a thousand kilometres *south*.",
"He built a broad road lined with shady trees, with halting stations every two *miles*.",
"Delhi *emptied*. One chronicler wrote that not a dog or cat was left.",
"Then he made brass and copper coins worth silver. Soon, every house became a *mint*.",
"So he bought back every coin, fake or real, with real *silver* and gold.",
"By 1335, he gave up, and marched the city back to Delhi. That is how one Sultan moved an entire city. *Twice*."]
SPS=[float(x) for x in os.environ.get('SPS','1.22,1.22,1.22,1.22,1.22,1.22,1.22').split(',')]
out=[];SC=[];t=0.0;lead=.05
for i,(k,s) in enumerate(zip(ids,txt)):
    a,sr=load(f'vo/b{i}.wav'); a=tighten(a,sr,cap=.2)
    w=wave.open('vo/_t.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes(a.clip(-32768,32767).astype(np.int16).tobytes());w.close()
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i','vo/_t.wav','-filter:a',f'atempo={SPS[i]}','vo/_t2.wav']);a,sr=load('vo/_t2.wav')
    vd=len(a)/sr
    d=lead+vd+(.1 if i==0 else .2)+(1.3 if i==len(ids)-1 else 0)
    if i==0: d=max(d,4.6)
    seg=np.zeros(int(d*sr)); seg[int(lead*sr):int(lead*sr)+len(a)]=a; out.append(seg)
    SC.append([k,round(t,3),round(t+d,3),round(t+lead,3),round(vd,3),s]); t+=d
y=np.concatenate(out).clip(-32768,32767).astype(np.int16)
w=wave.open('vo/voice.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes(y.tobytes())
json.dump({'SC':SC,'TOTAL':round(t,3)},open('vo/timing.json','w'));[print(s[:5]) for s in SC];print(t)
