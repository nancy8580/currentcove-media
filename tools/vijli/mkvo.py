import sys,json,wave,subprocess,numpy as np,os
sys.path.insert(0,'/home/claude/currentcove-media/tools'); from tight import load,tighten
ids=['hook','vijli','sail','storm','gone','end']
txt=["In 1888, a ship carrying 746 people vanished off Gujarat. Not one piece was ever *found.*",
"Her name was Vaitarna, but people called her Vijli, electricity, because she glowed with electric *bulbs.*",
"On 8 November, she sailed from Mandvi for Bombay, with 13 wedding parties, and students going to sit their *exams.*",
"That night, a cyclone hit the Arabian Sea. She was last seen near the Saurashtra *coast.*",
"No bodies. No wreck. An inquiry found she had too few lifeboats, and her sister ships carried faulty *barometers.*",
"24 years before the Titanic, Gujarat lost its own. And the sea has never given her *back.*"]
SPS=[float(x) for x in os.environ.get('SPS','1.2,1.2,1.22,1.18,1.22,1.12').split(',')]
out=[];SC=[];t=0.0;lead=.05
for i,(k,s) in enumerate(zip(ids,txt)):
    a,sr=load(f'vo/b{i}.wav'); a=tighten(a,sr,cap=.2)
    w=wave.open('vo/_t.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes(a.clip(-32768,32767).astype(np.int16).tobytes());w.close()
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i','vo/_t.wav','-filter:a',f'atempo={SPS[i]}','vo/_t2.wav']);a,sr=load('vo/_t2.wav')
    vd=len(a)/sr
    d=lead+vd+(.15 if i==0 else .22)+(1.25 if i==len(ids)-1 else 0)
    seg=np.zeros(int(d*sr)); seg[int(lead*sr):int(lead*sr)+len(a)]=a; out.append(seg)
    SC.append([k,round(t,3),round(t+d,3),round(t+lead,3),round(vd,3),s]); t+=d
y=np.concatenate(out).clip(-32768,32767).astype(np.int16)
w=wave.open('vo/voice.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes(y.tobytes())
json.dump({'SC':SC,'TOTAL':round(t,3)},open('vo/timing.json','w'));[print(s[:5]) for s in SC];print(t)
