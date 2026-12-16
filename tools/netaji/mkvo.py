import sys,json,wave,subprocess,numpy as np,os
sys.path.insert(0,'/home/claude/currentcove-media/tools'); from tight import load,tighten
ids=['hook','arrest','disg','car','kabul','pass','end']
txt=["In 1941, India's most watched man vanished from his own house, and turned up in Berlin as an *Italian.*",
"January 1941. Subhas Chandra Bose is under house arrest in Calcutta, with police watching his every *move.*",
"On the night of the sixteenth, he walks out in a long coat, disguised as a Pathan insurance agent named *Ziauddin.*",
"His nephew drives him through the night in a German Wanderer sedan, to a quiet railway station called *Gomoh.*",
"A train to Peshawar. Then, with a guide, he slips across the border into *Kabul.*",
"In Kabul, Italian diplomats hand him a new passport. His name is now Orlando *Mazzotta.*",
"Through Moscow, he reaches Berlin by April. And the getaway car? It still stands at his Calcutta *home.*"]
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
