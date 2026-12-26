import sys,json,wave,subprocess,numpy as np,os
sys.path.insert(0,'/root/ccm/tools'); from tight import load,tighten
ids=['hook','boston','sea','calcutta','burn','house','end']
txt=["In 1833, America shipped *ice* to India. Across the equator, in a wooden ship.",
"Boston, May 1833. The ship Tuscany loaded *180* tons of frozen lake ice, packed tight into her hold.",
"Four months at sea. The captain wrote it was the first ice that ever crossed the *equator*.",
"September, Calcutta. About one hundred tons were still *frozen*.",
"One man touched a block, thought it had *burned* him, and ran.",
"Within three days, the British raised money to build an ice *house*.",
"American ice cooled India for forty-five years, until a Calcutta ice factory opened in 1878. One ice house still stands, in *Chennai*. Built for ice that crossed the equator."]
SPS=[float(x) for x in os.environ.get('SPS','1.2,1.2,1.2,1.15,1.15,1.15,1.2').split(',')]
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
