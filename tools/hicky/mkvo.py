import sys,json,wave,subprocess,numpy as np,os
sys.path.insert(0,'/home/claude/currentcove-media/tools'); from tight import load,tighten
ids=['hook','first','accuse','ban','jail','seize','end']
txt=["India's first newspaper was *shut down* by the man it exposed.",
"Calcutta, 1780. An Irishman, James Hicky, prints a weekly paper, the first newspaper printed in *Asia.*",
"It accused the Governor-General, Warren Hastings, of *corruption,* and the Chief Justice of taking bribes.",
"So Hastings' council *banned* it from the post office. A rival paper, backed by the Company, got free postage.",
"In June 1781, Hicky was convicted of *libel* and jailed. He kept printing from his cell.",
"Then, on 30 March 1782, the court *seized* his printing type. The paper was dead.",
"But the story didn't end there. A few years later, Hastings himself was *impeached* in London."]
SPS=[float(x) for x in os.environ.get('SPS','1.12,1.22,1.18,1.2,1.15,1.15,1.12').split(',')]
out=[];SC=[];t=0.0;lead=.05
for i,(k,s) in enumerate(zip(ids,txt)):
    a,sr=load(f'vo/b{i}.wav'); a=tighten(a,sr,cap=.2)
    w=wave.open('vo/_t.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes(a.clip(-32768,32767).astype(np.int16).tobytes());w.close()
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i','vo/_t.wav','-filter:a',f'atempo={SPS[i]}','vo/_t2.wav']);a,sr=load('vo/_t2.wav')
    vd=len(a)/sr
    d=lead+vd+(.1 if i==0 else .16)+(.9 if i==len(ids)-1 else 0)
    if i==0: d=max(d,3.0)
    seg=np.zeros(int(d*sr)); seg[int(lead*sr):int(lead*sr)+len(a)]=a; out.append(seg)
    SC.append([k,round(t,3),round(t+d,3),round(t+lead,3),round(vd,3),s]); t+=d
y=np.concatenate(out).clip(-32768,32767).astype(np.int16)
w=wave.open('vo/voice.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes(y.tobytes())
json.dump({'SC':SC,'TOTAL':round(t,3)},open('vo/timing.json','w'));[print(s[:5]) for s in SC];print(t)
