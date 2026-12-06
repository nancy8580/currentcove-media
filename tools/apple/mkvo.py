import sys,json,wave,subprocess,numpy as np,os
sys.path.insert(0,'/root/ccm/tools'); from tight import load,tighten
ids=['hook','apple','cart','launch','panel','save','loop']
txt=["In 1981, India tested a satellite on a bullock *cart.*",
"It was called APPLE. India's first satellite built to hang over one spot on Earth. And it had a *glitch.*",
"Its radio link kept failing. To test the antenna, engineers needed open ground with no *metal* anywhere near it. So they wheeled it out on a wooden bullock cart.",
"On June 19th, 1981, it flew to space as a *passenger* on Europe's Ariane rocket, from South America.",
"Then, in orbit, one of its two solar panels refused to *open.*",
"Running on one wing, APPLE still reached its spot, and relayed TV and radio for more than *two years.*",
"Today, ISRO lands on the Moon. So was that bullock cart genius, or pure *jugaad?*"]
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
