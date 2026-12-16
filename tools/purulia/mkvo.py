import sys,json,wave,subprocess,numpy as np,os
sys.path.insert(0,'/home/claude/currentcove-media/tools'); from tight import load,tighten
ids=['hook','plane','drop','dawn','back','mig','end']
txt=["In 1995, guns fell from the *sky* over an Indian village.",
"Night of December seventeenth. A Soviet-built cargo plane flies low over *Purulia*, in West Bengal.",
"Parachutes drift down, carrying crates of AK-47 rifles, over sixteen thousand bullets, and rocket *launchers.*",
"At dawn, a villager spots a parachute caught in a tree. Police recover over two hundred *rifles.*",
"Then the crew did something *unbelievable.* Days later, they flew back into Indian airspace.",
"An Air Force MiG-21 forced the plane down in *Mumbai.* Five Latvian crew and a British arms dealer were arrested.",
"But the man behind it all slipped out of the airport. And Denmark still refuses to send him *back.*"]
SPS=[float(x) for x in os.environ.get('SPS','1.25,1.25,1.25,1.25,1.25,1.25,1.2').split(',')]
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
