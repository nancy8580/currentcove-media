import sys,json,wave,subprocess,numpy as np,os
sys.path.insert(0,'/home/claude/currentcove-media/tools'); from tight import load,tighten
ids=['hook','signal','bags','farm','prints','jail','end']
txt=["In 1963, fifteen men stole £2.6 million from a train. And a *board game* caught them.",
"3 a.m., 8 August. A glove over the green signal. A battery lighting the red. The Glasgow mail train *stopped.*",
"Within minutes, they hauled 120 mailbags off the train. Two and a half tonnes of *cash.*",
"They hid at a lonely farm. And to kill time, they played Monopoly, with *real banknotes.*",
"Then they fled. But police found the farm, and on the Monopoly board, their *fingerprints.*",
"Most got thirty years. One escaped from prison just fifteen months later, in a *furniture van.*",
"The crime of the century, undone by a game anyone could *buy.*"]
SPS=[float(x) for x in os.environ.get('SPS','1.2,1.2,1.2,1.2,1.2,1.2,1.15').split(',')]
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
