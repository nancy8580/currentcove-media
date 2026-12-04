import sys,json,wave,subprocess,numpy as np,os
sys.path.insert(0,'/root/ccm/tools'); from tight import load,tighten
ids=['hook','core','fear','valves','wade','drain','loop']
txt=["In May 1986, three men waded into radioactive water, to stop a second Chernobyl *blast.*",
"Days after the explosion, Reactor 4's core was still melting, right above huge pools of *water.*",
"Officials feared that if it hit the water, a steam explosion could wreck the plant's other three *reactors.*",
"The drain valves were in a flooded basement, under the reactor. Three engineers *volunteered.*",
"In wetsuits, with dosimeters and lamps, they followed the pipes through the dark, and opened the *valves.*",
"Fire pumps drained 20,000 tonnes of water. And for decades, the story said all three men *died.*",
"They didn't. In 2019, Ukraine named all three *heroes.* So, suicide squad, or *survivors?*"]
SPS=[float(x) for x in os.environ.get('SPS','1.12,1.18,1.18,1.15,1.18,1.15,1.12').split(',')]
out=[];SC=[];t=0.0;lead=.05
for i,(k,s) in enumerate(zip(ids,txt)):
    a,sr=load(f'vo/b{i}.wav'); a=tighten(a,sr,cap=.2)
    w=wave.open('vo/_t.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes(a.clip(-32768,32767).astype(np.int16).tobytes());w.close()
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i','vo/_t.wav','-filter:a',f'atempo={SPS[i]}','vo/_t2.wav']);a,sr=load('vo/_t2.wav')
    vd=len(a)/sr
    d=lead+vd+(.12 if i==0 else .3)+(1.6 if i==len(ids)-1 else 0)
    if i==0: d=max(d,3.4)
    seg=np.zeros(int(d*sr)); seg[int(lead*sr):int(lead*sr)+len(a)]=a; out.append(seg)
    SC.append([k,round(t,3),round(t+d,3),round(t+lead,3),round(vd,3),s]); t+=d
y=np.concatenate(out).clip(-32768,32767).astype(np.int16)
w=wave.open('vo/voice.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes(y.tobytes())
json.dump({'SC':SC,'TOTAL':round(t,3)},open('vo/timing.json','w'));[print(s[:5]) for s in SC];print(t)
