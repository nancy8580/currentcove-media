import sys,json,wave,subprocess,numpy as np,os
sys.path.insert(0,'/root/ccm/tools'); from tight import load,tighten
ids=['hook','letter','wait','floor','drain','reward','end']
txt=["In 1836, a sewer worker broke into the Bank of England's *gold* vault.",
"Then he wrote to the directors: meet me inside your own vault, at *midnight*.",
"They thought it was a hoax. But they locked themselves in, lanterns lit, and *waited*.",
"At the hour, the floorboards moved. A man climbed up from the *drain* below.",
"An old drain ran right under the bullion room. And not one bar was *missing*.",
"The Bank gave him eight hundred pounds, for being *honest*.",
"Victorian newspapers told this story for decades. His name? Nobody ever *found* out. He's the sewer worker who broke into the Bank of England."]
SPS=[float(x) for x in os.environ.get('SPS','1.18,1.18,1.18,1.18,1.18,1.15,1.18').split(',')]
out=[];SC=[];t=0.0;lead=.05
for i,(k,s) in enumerate(zip(ids,txt)):
    a,sr=load(f'vo/b{i}.wav'); a=tighten(a,sr,cap=.2)
    w=wave.open('vo/_t.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes(a.clip(-32768,32767).astype(np.int16).tobytes());w.close()
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i','vo/_t.wav','-filter:a',f'atempo={SPS[i]}','vo/_t2.wav']);a,sr=load('vo/_t2.wav')
    vd=len(a)/sr
    d=lead+vd+(.1 if i==0 else .2)+(1.3 if i==len(ids)-1 else 0)
    if i==0: d=max(d,4.6)
    seg=np.zeros(int(d*sr)); seg[int(lead*sr):int(lead*sr)+len(a)]=a; out.append(seg)
    SC.append([k,round(t,3),round(t+d,3),round(t+lead,3),round(vd,3),s]); t+=d
y=np.concatenate(out).clip(-32768,32767).astype(np.int16)
w=wave.open('vo/voice.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes(y.tobytes())
json.dump({'SC':SC,'TOTAL':round(t,3)},open('vo/timing.json','w'));[print(s[:5]) for s in SC];print(t)
