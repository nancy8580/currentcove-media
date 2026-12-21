import sys,json,wave,subprocess,numpy as np,os
sys.path.insert(0,'/root/ccm/tools'); from tight import load,tighten
ids=['hook','desc','roof','count','match','doc','calm','end']
txt=["In 2001, Delhi Police offered fifty thousand rupees to catch a *monster*.",
"People said it came at night. Four feet tall. Metal claws. Glowing red *eyes*.",
"It was peak summer. Families were sleeping on their roofs. In the panic, at least two people *fell* to their deaths.",
"Over three hundred and fifty *sightings*. Around sixty people hurt. Police tripled the force, and released sketches.",
"But the stories didn't *match*. Some saw a helmet. Some saw springs on its feet. One woman said it was the size of a *cat*.",
"Then doctors examined the victims. The attacks came mostly during *power cuts*. And the injuries looked *accidental*.",
"Their study called it mass *hysteria*. Officials kept the power on. Hoax callers were threatened with jail.",
"And the monster simply vanished. A whole city had been hunting its own *fear*."]
SPS=[float(x) for x in os.environ.get('SPS','1.3,1.3,1.36,1.38,1.36,1.34,1.36,1.24').split(',')]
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
