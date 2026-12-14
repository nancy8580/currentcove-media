import sys,json,wave,subprocess,numpy as np,os
sys.path.insert(0,'/home/claude/currentcove-media/tools'); from tight import load,tighten
ids=['hook','talwar','spread','flags','guns','fate','end']
txt=["In 1946, Indian sailors seized Britain's *warships.*",
"Bombay, February 18th. Rotten food, racist insults, and a sailor arrested over *Quit India* slogans.",
"Within days, 78 ships and *20,000* sailors joined in, from Karachi to Calcutta.",
"They pulled down the Union Jack and raised three flags side by side: Congress, Muslim League and *Communist.*",
"Ship guns were trained on the Gateway of India. Britain told the RAF to prepare for *air strikes.*",
"On February 23rd, they surrendered. 476 were dismissed, and free India *never* took them back.",
"Weeks later, Britain sent a Cabinet Mission to plan its exit. Did this forgotten revolt end the *Empire?*"]
SPS=[float(x) for x in os.environ.get('SPS','1.22,1.3,1.25,1.2,1.25,1.3,1.18').split(',')]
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
