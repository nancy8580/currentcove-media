import sys,json,wave,subprocess,numpy as np,os
sys.path.insert(0,'/home/claude/currentcove-media/tools'); from tight import load,tighten
ids=['hook','sub','letters','pockets','spies','sicily','end']
txt=["In 1943, a dead man *fooled* Hitler.",
"A British submarine slipped a body into the sea off Spain. Major William Martin, with a *briefcase* chained to his coat.",
"Inside were top secret letters. The Allies would invade *Greece,* not Sicily.",
"His pockets held love letters, theatre tickets, even an overdue bank notice. Every single detail was *fake.*",
"Spain passed copies to German spies. Hitler moved a *Panzer* division all the way to Greece.",
"In July 1943, the Allies stormed *Sicily.*",
"And Major Martin? He *never* existed. He was a homeless Welshman, Glyndwr Michael. His real name reached his grave more than fifty years later."]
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
