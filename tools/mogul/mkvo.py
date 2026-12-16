import sys,json,wave,subprocess,numpy as np,os
sys.path.insert(0,'/home/claude/currentcove-media/tools'); from tight import load,tighten
ids=['hook','mine','gift','cut','tav','loot','end']
txt=["India's biggest diamond ever found simply vanished, and it may be hiding in *Russia.*",
"Around 1650, miners near Golconda dug up a monster. 787 *carats.*",
"It was gifted to Emperor Shah Jahan, who handed it to a Venetian cutter named *Borgio.*",
"Borgio ground most of it away. The furious emperor fined him 10,000 rupees, everything he *had.*",
"Around 1665, a French traveller weighed what was left. 280 carats, shaped like half an *egg.*",
"Then in 1739, Nadir Shah of Persia looted Delhi. The Great Mogul was never seen *again.*",
"Today, many experts believe it sits in a Russian royal sceptre, in the Kremlin, under another *name.*"]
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
