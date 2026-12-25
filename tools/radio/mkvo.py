import sys,json,wave,subprocess,numpy as np,os
sys.path.insert(0,'/root/ccm/tools'); from tight import load,tighten
ids=['hook','call','move','news','betray','record','end']
txt=["In 1942, a 22-year-old student ran a radio station the British couldn't *find*.",
"Every night: \"This is the Congress Radio, calling on 42.34 metres, from somewhere in *India*.\"",
"It hopped from flat to flat across Bombay, changing hideouts every few *days*.",
"For nearly three months, it broadcast the news the British tried to *censor*.",
"Then, on 12 November, their own chief technician led the police to the *door*.",
"Police burst in. She refused to stop the record, and Vande Mataram played *on*.",
"She went to Yerwada jail. But for three months, one student out-hid an *empire*."]
SPS=[float(x) for x in os.environ.get('SPS','1.32,1.22,1.2,1.2,1.2,1.18,1.12').split(',')]
out=[];SC=[];t=0.0;lead=.05
for i,(k,s) in enumerate(zip(ids,txt)):
    a,sr=load(f'vo/b{i}.wav'); a=tighten(a,sr,cap=.2)
    w=wave.open('vo/_t.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes(a.clip(-32768,32767).astype(np.int16).tobytes());w.close()
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i','vo/_t.wav','-filter:a',f'atempo={SPS[i]}','vo/_t2.wav']);a,sr=load('vo/_t2.wav')
    vd=len(a)/sr
    d=lead+vd+(.1 if i==0 else .16)+(.9 if i==len(ids)-1 else 0)
    if i==0: d=max(d,3.6)
    seg=np.zeros(int(d*sr)); seg[int(lead*sr):int(lead*sr)+len(a)]=a; out.append(seg)
    SC.append([k,round(t,3),round(t+d,3),round(t+lead,3),round(vd,3),s]); t+=d
y=np.concatenate(out).clip(-32768,32767).astype(np.int16)
w=wave.open('vo/voice.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes(y.tobytes())
json.dump({'SC':SC,'TOTAL':round(t,3)},open('vo/timing.json','w'));[print(s[:5]) for s in SC];print(t)
