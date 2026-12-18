import sys,json,wave,subprocess,numpy as np,os
sys.path.insert(0,'/home/claude/currentcove-media/tools'); from tight import load,tighten
ids=['hook','parson','strike','orb','king','why']
txt=["In 1671, a man stole England's *Crown* Jewels. And the King rewarded him.",
"He walked into the Tower of London dressed as a *parson*, and befriended the 77-year-old jewel keeper. He even offered his nephew as a husband for the keeper's daughter.",
"On 9 May, at 7 in the morning, the gang struck. They flattened the crown with a *mallet*, and tried to saw the sceptre in half.",
"One of them stuffed the royal orb down his *trousers*. Then the keeper's son came home, and the alarm went up.",
"Caught, he said he would answer to no one but the *King*. Charles II pardoned him, and gave him Irish land worth £500 a year.",
"Why reward the man who robbed the crown? Historians still *argue*. Some think it was an inside job."]
SPS=[float(x) for x in os.environ.get('SPS','1.2,1.24,1.22,1.2,1.22,1.18').split(',')]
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
