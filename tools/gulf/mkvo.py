import sys,json,wave,subprocess,numpy as np,os
sys.path.insert(0,'/home/claude/currentcove-media/tools'); from tight import load,tighten
ids=['hook','gulf','smug','drain','zrupee','deval','end']
txt=["In 1959, India printed rupees that were never meant to be spent in *India.*",
"Back then, the Indian rupee was everyday cash across the Gulf, from Kuwait to Dubai to *Oman.*",
"Smugglers found a loophole. They ran gold into India, and carried *rupees* back out.",
"In the Gulf, they swapped those rupees for pounds and dollars, bought more gold, and drained India's *reserves.*",
"So on 1 May 1959, India struck back. A separate Gulf rupee, in red and orange, every serial number starting with *Z.*",
"For seven years, it held. Then in June 1966, India devalued the rupee, and the Gulf walked *away.*",
"Qatar and Dubai launched their own riyal. So, was India's trick *genius,* or did it cost India the Gulf?"]
SPS=[float(x) for x in os.environ.get('SPS','1.16,1.16,1.16,1.17,1.18,1.17,1.16').split(',')]
out=[];SC=[];t=0.0;lead=.05
for i,(k,s) in enumerate(zip(ids,txt)):
    a,sr=load(f'vo/b{i}.wav'); a=tighten(a,sr,cap=.2)
    w=wave.open('vo/_t.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes(a.clip(-32768,32767).astype(np.int16).tobytes());w.close()
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i','vo/_t.wav','-filter:a',f'atempo={SPS[i]}','vo/_t2.wav']);a,sr=load('vo/_t2.wav')
    vd=len(a)/sr
    d=lead+vd+(.12 if i==0 else .22)+(1.2 if i==len(ids)-1 else 0)
    if i==0: d=max(d,3.2)
    seg=np.zeros(int(d*sr)); seg[int(lead*sr):int(lead*sr)+len(a)]=a; out.append(seg)
    SC.append([k,round(t,3),round(t+d,3),round(t+lead,3),round(vd,3),s]); t+=d
y=np.concatenate(out).clip(-32768,32767).astype(np.int16)
w=wave.open('vo/voice.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes(y.tobytes())
json.dump({'SC':SC,'TOTAL':round(t,3)},open('vo/timing.json','w'));[print(s[:5]) for s in SC];print(t)
