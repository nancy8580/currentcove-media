import sys,json,wave,subprocess,numpy as np,os
sys.path.insert(0,'/home/claude/currentcove-media/tools'); from tight import load,tighten
ids=['hook','name','roll','react','range','jaipur','end']
txt=["In 1987, India and Pakistan nearly went to war. A *cricket* match stopped it.",
"It began in November 1986, with an Indian Army exercise code-named *Brasstacks.*",
"Almost half a million troops and thousands of tanks rolled into the Rajasthan desert, under a hundred miles from *Pakistan.*",
"Pakistan read it as an *invasion,* and rushed its own armour and air force to the border.",
"By January 1987, the two armies stood within firing range, and Pakistan's nuclear sites went on high *alert.*",
"Then, on 21 February, Pakistan's president flew to *Jaipur,* saying he had come to watch a Test match.",
"Weeks later, both armies began pulling back. So was Brasstacks just a drill, or a war that nearly *happened?*"]
SPS=[float(x) for x in os.environ.get('SPS','1.16,1.16,1.16,1.17,1.18,1.17,1.16').split(',')]
out=[];SC=[];t=0.0;lead=.05
for i,(k,s) in enumerate(zip(ids,txt)):
    a,sr=load(f'vo/b{i}.wav'); a=tighten(a,sr,cap=.2)
    w=wave.open('vo/_t.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes(a.clip(-32768,32767).astype(np.int16).tobytes());w.close()
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i','vo/_t.wav','-filter:a',f'atempo={SPS[i]}','vo/_t2.wav']);a,sr=load('vo/_t2.wav')
    vd=len(a)/sr
    d=lead+vd+(.12 if i==0 else .22)+(1.2 if i==len(ids)-1 else 0)
    if i==0: d=max(d,3.2)
    seg=np.zeros(int(d*sr)); seg[int(lead*sr):int(lead*sr)+len(a)]=a; out.append(seg)
    SC.append([k,round(t,3),round(t+d,3),round(t+lead,3),round(vd,3),s]); t+=d
y=np.concatenate(out).clip(-32768,32767).astype(np.int16)
w=wave.open('vo/voice.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes(y.tobytes())
json.dump({'SC':SC,'TOTAL':round(t,3)},open('vo/timing.json','w'));[print(s[:5]) for s in SC];print(t)
