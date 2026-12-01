import sys,json,wave,subprocess,numpy as np,os
sys.path.insert(0,'/home/claude/currentcove-media/tools'); from tight import load,tighten
ids=['hook','lahore','toy','fire','ban','retired','end']
txt=["In 1971, a hijack with a toy gun and a wooden grenade helped change a *war.*",
"30 January. An Indian Airlines plane called Ganga, flying Srinagar to Jammu, is forced to land in *Lahore.*",
"The hijackers' weapons? A toy pistol, and a grenade made of *wood.*",
"All 32 people on board came home safe. Then the empty plane was set on *fire.*",
"India hit back. Pakistani planes were banned from flying over India, so flights to East Pakistan had to go the long way *round.*",
"And the strangest part? That old plane had been pulled out of *retirement,* just days before.",
"Pakistan called it an Indian plot. India never answered. So was it a hijack, or a *plan?*"]
SPS=[float(x) for x in os.environ.get('SPS','1.2,1.22,1.18,1.2,1.24,1.2,1.18').split(',')]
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
