import sys,json,wave,subprocess,numpy as np,os
sys.path.insert(0,'/home/claude/currentcove-media/tools'); from tight import load,tighten
ids=['hook','take','pocket','orders','glass','cut','end']
txt=["The Kohinoor once sat forgotten in a man's coat pocket, for six *weeks.*",
"In 1849, the British took Punjab, and forced its eleven-year-old king to give up the *diamond.*",
"It went to a British official in Lahore. The story goes, he slipped it into his waistcoat, and *forgot.*",
"Six weeks later, a letter arrived. Send the Kohinoor to the Queen. He rushed home to his old *servant.*",
"The servant opened a tin box. \"There is nothing here, sahib,\" he said, \"but a bit of *glass.*\"",
"In London, crowds called it dull. So in 1852 it was cut down, losing over 40 percent of its *weight.*",
"Today it sits in the Tower of London. India still wants it back. Should it come *home?*"]
SPS=[float(x) for x in os.environ.get('SPS','1.22,1.24,1.24,1.24,1.18,1.24,1.18').split(',')]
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
