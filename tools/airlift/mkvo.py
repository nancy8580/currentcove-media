import sys,json,wave,subprocess,numpy as np,os
sys.path.insert(0,'/root/ccm/tools'); from tight import load,tighten
ids=['hook','trap','road','fly','jets','record','loop']
txt=["In 1990, India rescued a whole city of its people from a *war.*",
"Iraq had invaded Kuwait overnight. More than 1.7 lakh Indians were trapped, and no civilian flight could *leave.*",
"So the escape began by road. Buses rolled across Iraq, through Basra and Baghdad, to Amman in *Jordan.*",
"From Amman, Air India flew them 4,117 kilometres home to *Bombay.*",
"It started with a few military planes. Then passenger jets took over. 488 flights, in just 63 *days.*",
"It entered the Guinness Book, for the most people ever evacuated by a civil *airliner.*",
"Bollywood turned it into a film in 2016. But the real numbers? Even bigger than the *movie.*"]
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
