import sys,json,wave,subprocess,numpy as np,os
sys.path.insert(0,'/root/ccm/tools'); from tight import load,tighten
ids=['hook','jute','islands','people','chess','swap','end']
txt=["Until 2015, one farm was India, inside Bangladesh, inside India, inside *Bangladesh*.",
"It was a jute field of about 7,000 square metres. Nowhere else on Earth had a border like *it*.",
"And it wasn't alone. India and Bangladesh had 162 of these islands, stuck inside each *other*.",
"More than 50,000 people lived in them, with no police, no schools, and often no *papers*.",
"Legend says kings lost these villages over games of *chess*. Historians blame a messy treaty from 1713.",
"Then, at midnight on 31 July 2015, the two countries simply *swapped* them all. 989 people moved to India.",
"If your village changed countries overnight, would you move? Yes or *no*?"]
SPS=[float(x) for x in os.environ.get('SPS','1.14,1.14,1.14,1.14,1.14,1.14,1.1').split(',')]
out=[];SC=[];t=0.0;lead=.05
for i,(k,s) in enumerate(zip(ids,txt)):
    a,sr=load(f'vo/b{i}.wav'); a=tighten(a,sr,cap=.2)
    w=wave.open('vo/_t.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes(a.clip(-32768,32767).astype(np.int16).tobytes());w.close()
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i','vo/_t.wav','-filter:a',f'atempo={SPS[i]}','vo/_t2.wav']);a,sr=load('vo/_t2.wav')
    vd=len(a)/sr
    d=lead+vd+(.1 if i==0 else .2)+(1.3 if i==len(ids)-1 else 0)
    if i==0: d=max(d,4.4)
    seg=np.zeros(int(d*sr)); seg[int(lead*sr):int(lead*sr)+len(a)]=a; out.append(seg)
    SC.append([k,round(t,3),round(t+d,3),round(t+lead,3),round(vd,3),s]); t+=d
y=np.concatenate(out).clip(-32768,32767).astype(np.int16)
w=wave.open('vo/voice.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes(y.tobytes())
json.dump({'SC':SC,'TOTAL':round(t,3)},open('vo/timing.json','w'));[print(s[:5]) for s in SC];print(t)
