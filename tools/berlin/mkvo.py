import sys,json,wave,subprocess,numpy as np
sys.path.insert(0,'/root/ccm/tools'); from tight import load,tighten
ids=['hook','cut','need','every','easter','candy','lifted','end']
txt=["In 1948, a city of two and a half million people was fed entirely from the sky.",
"June the 24th. The Soviet Union cut every road and rail line into West Berlin.",
"No food coming in. No coal. The city needed four and a half thousand tons of supplies, every single day.",
"So American and British crews flew it in. A plane every three minutes, day and night.",
"On Easter Sunday, 1949, they went further. Nearly fourteen hundred flights in twenty-four hours. Almost thirteen thousand tons.",
"But the cargo Berlin's children remember wasn't coal. One pilot tied chocolate to handkerchief parachutes. By January, more than two hundred and fifty thousand had floated down.",
"On May the 12th, 1949, the blockade was lifted. Nearly two point three million tons, all delivered by air.",
"Could your city survive on airdrops alone? Yes, or no?"]
SP=1.08
out=[];SC=[];t=0.0;lead=.03
for i,k in enumerate(ids):
    a,sr=load(f'vo/b{i}.wav'); a=tighten(a,sr,cap=.22)
    w=wave.open('vo/_t.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes(a.clip(-32768,32767).astype(np.int16).tobytes());w.close()
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i','vo/_t.wav','-filter:a',f'atempo={SP}','vo/_t2.wav']);a,sr=load('vo/_t2.wav')
    vd=len(a)/sr
    d=lead+vd+(.12 if i==0 else .3)+(1.3 if i==len(ids)-1 else 0)
    seg=np.zeros(int(d*sr)); seg[int(lead*sr):int(lead*sr)+len(a)]=a; out.append(seg)
    SC.append([k,round(t,3),round(t+d,3),round(t+lead,3),round(vd,3),txt[i]]); t+=d
y=np.concatenate(out).clip(-32768,32767).astype(np.int16)
w=wave.open('vo/voice.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes(y.tobytes());w.close()
json.dump({'SC':SC,'TOTAL':round(t,3)},open('vo/timing.json','w'));[print(s[:5]) for s in SC];print(t)
