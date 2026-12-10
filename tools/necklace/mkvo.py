import sys,json,wave,subprocess,numpy as np,os
sys.path.insert(0,'/home/claude/currentcove-media/tools'); from tight import load,tighten
ids=['hook','city','delhi','rule','pair','cut','end']
txt=["After Partition, India and Pakistan cut a 4,500-year-old necklace in *half.*",
"It came from Mohenjo-daro, one of the world's first great cities. Jade beads, gold discs and agate *pendants.*",
"In 1947, about 12,000 Mohenjo-daro treasures were sitting in Delhi. Both new nations wanted *them.*",
"So in 1949, a museum committee agreed on a simple rule. Split everything, fifty-*fifty.*",
"The famous Dancing Girl stayed in *India.* The Priest-King went to *Pakistan.*",
"And the finest necklace was cut right down the middle. Even a carnelian girdle was *divided.*",
"Today, there isn't even a colour photo of it complete. Should the two halves finally be *reunited?*"]
SPS=[float(x) for x in os.environ.get('SPS','1.14,1.14,1.14,1.12,1.12,1.12,1.1').split(',')]
out=[];SC=[];t=0.0;lead=.05
for i,(k,s) in enumerate(zip(ids,txt)):
    a,sr=load(f'vo/b{i}.wav'); a=tighten(a,sr,cap=.2)
    w=wave.open('vo/_t.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes(a.clip(-32768,32767).astype(np.int16).tobytes());w.close()
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i','vo/_t.wav','-filter:a',f'atempo={SPS[i]}','vo/_t2.wav']);a,sr=load('vo/_t2.wav')
    vd=len(a)/sr
    d=lead+vd+(.1 if i==0 else .2)+(1.4 if i==len(ids)-1 else 0)
    if i==0: d=max(d,3.2)
    seg=np.zeros(int(d*sr)); seg[int(lead*sr):int(lead*sr)+len(a)]=a; out.append(seg)
    SC.append([k,round(t,3),round(t+d,3),round(t+lead,3),round(vd,3),s]); t+=d
y=np.concatenate(out).clip(-32768,32767).astype(np.int16)
w=wave.open('vo/voice.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes(y.tobytes())
json.dump({'SC':SC,'TOTAL':round(t,3)},open('vo/timing.json','w'));[print(s[:5]) for s in SC];print(t)

