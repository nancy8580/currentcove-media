import sys,json,wave,subprocess,numpy as np,os
sys.path.insert(0,'/home/claude/currentcove-media/tools'); from tight import load,tighten
ids=['hook','plan','huts','good','spy','lake','end']
txt=["Hitler's secret weapon against Britain was fake *money*.",
"In 1939, Nazi officials proposed forging British pounds, and dropping them over Britain to wreck its *economy*.",
"The printers were prisoners. About 140 of them, locked inside two huts at Sachsenhausen camp, working twelve-hour *shifts*.",
"Their notes were so good, a Bank of England official called them the most dangerous ever *seen*.",
"Over 132 million pounds were printed. The fake cash even paid a spy who stole secrets from Britain's embassy in *Turkey*.",
"As Germany collapsed, crates of the notes were sunk in an Austrian mountain lake. Lake *Toplitz*.",
"Divers were still pulling boxes out in 2000. And before the end, the forgers had been ordered to fake the US *dollar*."]
SPS=[float(x) for x in os.environ.get('SPS','1.2,1.3,1.32,1.28,1.32,1.28,1.28').split(',')]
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
