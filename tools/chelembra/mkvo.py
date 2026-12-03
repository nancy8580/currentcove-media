import sys,json,wave,subprocess,numpy as np,os
sys.path.insert(0,'/home/claude/currentcove-media/tools'); from tight import load,tighten
ids=['hook','below','drill','loot','trail','calls','end']
txt=["In 2007, thieves robbed a bank in Kerala, from the restaurant *downstairs.*",
"The bank sat on the first floor at Chelembra. The gang rented the empty restaurant below it, and hung up a sign: under *renovation.*",
"Over the New Year weekend, they cut up through the ceiling into the strong room, and gas-cut the *safes.*",
"They walked out with 80 kilos of gold, worth about 8 crore *rupees.*",
"To fool the police, they scrawled a Naxal slogan, and left gold in a Hyderabad hotel as a false *trail.*",
"So police sifted through more than two million phone calls, and found one secret *number.*",
"Two months later, four were arrested. And the leader admitted he'd copied the plan from a Bollywood film: *Dhoom.*"]
SPS=[float(x) for x in os.environ.get('SPS','1.15,1.2,1.2,1.12,1.2,1.18,1.15').split(',')]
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
