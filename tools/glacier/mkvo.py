import sys,json,wave,subprocess,numpy as np,os
sys.path.insert(0,'/root/ccm/tools'); from tight import load,tighten
ids=['hook','gems','crash','ice','police','split','loop']
txt=["In 2013, a climber found a box of jewels lying on a French *glacier.*",
"Inside: emeralds, rubies and sapphires, worth up to 332,000 *dollars.*",
"In 1966, an Air India Boeing from Mumbai hit Mont Blanc. All 117 on board *died.*",
"The glacier swallowed the wreck, and for decades, slowly carried it *downhill.*",
"The climber handed the jewels to police. Six people claimed them. No one could *prove* it.",
"So in 2021, France split the gems: half for the climber, half for the town of *Chamonix.*",
"And the ice still hasn't given back everything it took. Like the box that turned up..."]
FILES=[0,1,2,3,5,6,7]
SPS=[float(x) for x in os.environ.get('SPS','1.25,1.22,1.2,1.2,1.15,1.22,1.15').split(',')]
out=[];SC=[];t=0.0;lead=.05
for i,(k,s) in enumerate(zip(ids,txt)):
    a,sr=load(f'vo/b{FILES[i]}.wav'); a=tighten(a,sr,cap=.2)
    w=wave.open('vo/_t.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes(a.clip(-32768,32767).astype(np.int16).tobytes());w.close()
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i','vo/_t.wav','-filter:a',f'atempo={SPS[i]}','vo/_t2.wav']);a,sr=load('vo/_t2.wav')
    vd=len(a)/sr
    d=lead+vd+(.12 if i==0 else .2)+(1.0 if i==len(ids)-1 else 0)
    seg=np.zeros(int(d*sr)); seg[int(lead*sr):int(lead*sr)+len(a)]=a; out.append(seg)
    SC.append([k,round(t,3),round(t+d,3),round(t+lead,3),round(vd,3),s]); t+=d
y=np.concatenate(out).clip(-32768,32767).astype(np.int16)
w=wave.open('vo/voice.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes(y.tobytes())
json.dump({'SC':SC,'TOTAL':round(t,3)},open('vo/timing.json','w'));[print(s[:5]) for s in SC];print(t)
