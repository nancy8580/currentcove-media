import sys,json,wave,subprocess,numpy as np,os
sys.path.insert(0,'/root/ccm/tools'); from tight import load,tighten
ids=['hook','gem','sikh','auction','pawn','vault','loop']
txt=["The Kohinoor's sister has been locked in a bank vault for 117 *years.*",
"It's the Daria-i-Noor, a 26 carat diamond dug from the *Golconda* mines of India.",
"It sat in Maharaja Ranjit Singh's treasury, until the British seized it in *1849.*",
"Queen Victoria didn't want it. So in 1852, a Nawab of Dhaka bought it at an auction in *Kolkata.*",
"In 1908, his debt-ridden heir *pawned* it, with over a hundred jewels, for fourteen lakh rupees.",
"The sealed box went into a bank *vault* in Dhaka. The last reported look inside was in 1985.",
"In 2025, officials set a date to open it. Then they called it *off.* Is the diamond still inside? Nobody *knows.*"]
SPS=[float(x) for x in os.environ.get('SPS','1.22,1.2,1.2,1.2,1.2,1.2,1.16').split(',')]
out=[];SC=[];t=0.0;lead=.05
for i,(k,s) in enumerate(zip(ids,txt)):
    a,sr=load(f'vo/b{i}.wav'); a=tighten(a,sr,cap=.2)
    w=wave.open('vo/_t.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes(a.clip(-32768,32767).astype(np.int16).tobytes());w.close()
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i','vo/_t.wav','-filter:a',f'atempo={SPS[i]}','vo/_t2.wav']);a,sr=load('vo/_t2.wav')
    vd=len(a)/sr
    d=lead+vd+(.12 if i==0 else .3)+(1.6 if i==len(ids)-1 else 0)
    if i==0: d=max(d,3.2)
    seg=np.zeros(int(d*sr)); seg[int(lead*sr):int(lead*sr)+len(a)]=a; out.append(seg)
    SC.append([k,round(t,3),round(t+d,3),round(t+lead,3),round(vd,3),s]); t+=d
y=np.concatenate(out).clip(-32768,32767).astype(np.int16)
w=wave.open('vo/voice.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes(y.tobytes())
json.dump({'SC':SC,'TOTAL':round(t,3)},open('vo/timing.json','w'));[print(s[:5]) for s in SC];print(t)
