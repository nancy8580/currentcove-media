import sys,json,wave,subprocess,numpy as np,os
sys.path.insert(0,'/home/claude/currentcove-media/tools'); from tight import load,tighten
ids=['hook','cray','cdac','picture','param','export','end']
txt=["In 1987, America refused to sell India one *supercomputer.*",
"A Cray X-MP. Washington feared India could use it to design *weapons.*",
"So India set up its own lab, C-DAC, with three years, and the money one Cray would *cost.*",
"Its chief later said he had only ever seen a supercomputer in a *picture.*",
"In 1991, PARAM 8000 arrived. Dozens of tiny transputer chips, working as one *brain.*",
"Then the twist. India started exporting it, to Germany, Britain and *Russia.*",
"The country they refused to sell to was now selling. Payback, or *genius?*"]
SPS=[float(x) for x in os.environ.get('SPS','1.08,1.08,1.08,1.08,1.08,1.08,1.06').split(',')]
out=[];SC=[];t=0.0;lead=.05
for i,(k,s) in enumerate(zip(ids,txt)):
    a,sr=load(f'vo/b{i}.wav'); a=tighten(a,sr,cap=.2)
    w=wave.open('vo/_t.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes(a.clip(-32768,32767).astype(np.int16).tobytes());w.close()
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i','vo/_t.wav','-filter:a',f'atempo={SPS[i]}','vo/_t2.wav']);a,sr=load('vo/_t2.wav')
    vd=len(a)/sr
    d=lead+vd+(.12 if i==0 else .3)+(1.6 if i==len(ids)-1 else 0)
    if i==0: d=max(d,3.2)
    seg=np.zeros(int(d*sr)); seg[int(lead*sr):int(lead*sr)+len(a)]=a; out.append(seg)
    SC.append([k,round(t,3),round(t+d,3),round(t+lead,3),round(vd,3),s]); t+=d
y=np.concatenate(out).clip(-32768,32767).astype(np.int16)
w=wave.open('vo/voice.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes(y.tobytes())
json.dump({'SC':SC,'TOTAL':round(t,3)},open('vo/timing.json','w'));[print(s[:5]) for s in SC];print(t)
