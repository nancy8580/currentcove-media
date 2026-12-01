import sys,json,wave,subprocess,numpy as np,os
sys.path.insert(0,'/home/claude/currentcove-media/tools'); from tight import load,tighten
ids=['hook','broke','pawn','boxes','van','loan','end']
txt=["In 1991, India secretly sent its gold abroad, to stop the country going *broke.*",
"Its foreign money had almost run out. Enough for barely three weeks of *imports.*",
"So the Reserve Bank pawned the nation's gold. Forty-seven tonnes, to the Bank of *England.*",
"India didn't even have the right boxes. The Bank of England had to lend it empty *ones.*",
"Then, on a busy Bombay street, a van carrying the gold broke *down.*",
"It was rescued. The loan came through, about 400 million dollars, and India avoided *default.*",
"In 2024, India quietly brought over 100 tonnes of its gold home from Britain. Should all of it come *back?*"]
SPS=[float(x) for x in os.environ.get('SPS','1.24,1.22,1.24,1.24,1.2,1.24,1.22').split(',')]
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
