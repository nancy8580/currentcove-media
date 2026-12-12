import sys,json,wave,subprocess,numpy as np,os
sys.path.insert(0,'/home/claude/currentcove-media/tools'); from tight import load,tighten
ids=['hook','river','heli','night','fuel','count','end']
txt=["In 1971, Pakistan blew up the only bridge across the Meghna. So India's army *flew.*",
"The river was nearly four kilometres wide. Beyond it lay *Dhaka.*",
"India had about a dozen old Mi-4 helicopters. Each carried just fourteen *soldiers.*",
"They flew at night. Soldiers on the ground made a giant H with hand-held *torches.*",
"To squeeze in more men, pilots cut their fuel. Fourteen became twenty-*three.*",
"In thirty-six hours, about five thousand troops crossed. India's largest *heli-lift.*",
"Days later, on 16 December, Pakistan's army in Dhaka surrendered. And it began when a bridge *fell.*"]
SPS=[float(x) for x in os.environ.get('SPS','1.24,1.2,1.22,1.22,1.2,1.22,1.22').split(',')]
out=[];SC=[];t=0.0;lead=.05
for i,(k,s) in enumerate(zip(ids,txt)):
    a,sr=load(f'vo/b{i}.wav'); a=tighten(a,sr,cap=.2)
    w=wave.open('vo/_t.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes(a.clip(-32768,32767).astype(np.int16).tobytes());w.close()
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i','vo/_t.wav','-filter:a',f'atempo={SPS[i]}','vo/_t2.wav']);a,sr=load('vo/_t2.wav')
    vd=len(a)/sr
    d=lead+vd+(.12 if i==0 else .22)+(1.2 if i==len(ids)-1 else 0)
    if i==0: d=max(d,3.4)
    seg=np.zeros(int(d*sr)); seg[int(lead*sr):int(lead*sr)+len(a)]=a; out.append(seg)
    SC.append([k,round(t,3),round(t+d,3),round(t+lead,3),round(vd,3),s]); t+=d
y=np.concatenate(out).clip(-32768,32767).astype(np.int16)
w=wave.open('vo/voice.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes(y.tobytes())
json.dump({'SC':SC,'TOTAL':round(t,3)},open('vo/timing.json','w'));[print(s[:5]) for s in SC];print(t)
