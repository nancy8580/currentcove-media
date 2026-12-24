import sys,json,wave,subprocess,numpy as np,os
sys.path.insert(0,'/root/ccm/tools'); from tight import load,tighten
ids=['hook','house','bombs','jam','leaf','stay','end']
txt=["In 1929, two men bombed India's Parliament building, and made sure nobody *died*.",
"April 8th. Delhi's new Council House. The Assembly is about to pass a hated Public Safety *Bill*.",
"From the visitors' gallery, two bombs drop onto the government benches. Benches nobody was sitting *on*.",
"Police called them jam tins full of dynamite. Built to be loud, not *lethal*. No one was *killed*.",
"Then leaflets flutter down. It takes a loud voice, they said, to make the deaf *hear*.",
"They didn't even try to run. Bhagat Singh and Batukeshwar Dutt stood there, and waited to be *arrested*.",
"They got life for it. And that building still stands. It's India's old Parliament *House*."]
SPS=[float(x) for x in os.environ.get('SPS','1.2,1.25,1.25,1.25,1.2,1.25,1.18').split(',')]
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
