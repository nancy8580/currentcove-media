import sys,json,wave,subprocess,numpy as np,os
sys.path.insert(0,'/root/ccm/tools'); from tight import load,tighten
ids=['hook','durbar','secret','stun','stone','moved','end']
txt=["In 1911, a king moved India's capital, and almost nobody knew it was *coming*.",
"Delhi, December 12th. Tents over 40 square kilometres. 562 princes. 80,000 *troops*.",
"The decision was a closely guarded *secret*. Then King George V announced it. The capital would leave Calcutta, for *Delhi*.",
"Princes and officials were *stunned*. The show alone had a budget of six hundred thousand *pounds*.",
"Then the Queen laid a foundation stone, right on the Durbar ground. One problem. It sat in the Yamuna's *flood* zone.",
"So the stone was shifted 12 kilometres south, to *Raisina* Hill. New Delhi took twenty years, and opened in *1931*.",
"And the Durbar ground? It's a quiet, half-empty park now, where a marble king still stands, guarding the *secret* he revealed."]
SPS=[float(x) for x in os.environ.get('SPS','1.12,1.22,1.24,1.2,1.24,1.24,1.14').split(',')]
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
