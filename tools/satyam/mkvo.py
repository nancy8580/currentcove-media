import sys,json,wave,subprocess,numpy as np,os
sys.path.insert(0,'/home/claude/currentcove-media/tools'); from tight import load,tighten
ids=['hook','firm','inflate','deal','letter','crash','end']
txt=["In 2009, an Indian CEO confessed that five thousand crore rupees of his company's cash never *existed.*",
"His company, Satyam, was India's fourth-largest IT firm. Fifty-three thousand *staff.*",
"For years, its profits were inflated. The gap was hidden as fake *cash.*",
"Then, a 1.6 billion dollar deal with his family's firms. Investors revolted. Cancelled the same *day.*",
"Weeks later, he wrote: it was like riding a tiger, not knowing how to get off without being *eaten.*",
"The share price crashed seventy-seven percent in one day. They called it India's *Enron.*",
"In 2015, he and nine others got seven years in jail. So who was checking the *books?*"]
SPS=[float(x) for x in os.environ.get('SPS','1.22,1.18,1.18,1.2,1.16,1.18,1.18').split(',')]
out=[];SC=[];t=0.0;lead=.05
for i,(k,s) in enumerate(zip(ids,txt)):
    a,sr=load(f'vo/b{i}.wav'); a=tighten(a,sr,cap=.2)
    w=wave.open('vo/_t.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes(a.clip(-32768,32767).astype(np.int16).tobytes());w.close()
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i','vo/_t.wav','-filter:a',f'atempo={SPS[i]}','vo/_t2.wav']);a,sr=load('vo/_t2.wav')
    vd=len(a)/sr
    d=lead+vd+(.12 if i==0 else .22)+(1.2 if i==len(ids)-1 else 0)
    if i==0: d=max(d,3.4)
    seg=np.zeros(int(d*sr)); seg[int(lead*sr):int(lead*sr)+len(a)]=a; out.append(seg)
    SC.append([k,round(t,3),round(t+d,3),round(t+lead,3),round(vd,3),s]); t+=d
y=np.concatenate(out).clip(-32768,32767).astype(np.int16)
w=wave.open('vo/voice.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes(y.tobytes())
json.dump({'SC':SC,'TOTAL':round(t,3)},open('vo/timing.json','w'));[print(s[:5]) for s in SC];print(t)
