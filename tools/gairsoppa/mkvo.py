import sys,json,wave,subprocess,numpy as np,os
sys.path.insert(0,'/home/claude/currentcove-media/tools'); from tight import load,tighten
ids=['hook','ship','uboat','sink','abyss','salvage','end']
txt=["Two hundred tons of *silver* left India in 1940, and vanished five kilometres under the sea.",
"The ship was the *Gairsoppa,* named after a waterfall in Karnataka, sailing from Calcutta to Britain's Royal Mint.",
"Low on coal, she left her convoy. On 17 February 1941, a German *U-boat* found her.",
"One torpedo hit. She sank in twenty minutes. Of her whole crew, most of them Indian sailors, only *one* man survived.",
"For seventy years, the silver lay in the dark, *4,700* metres down.",
"In 2011, an American firm found her. Robots lifted almost 2,800 bars, the deepest treasure *salvage* ever.",
"The firm kept 80 percent. Britain took the rest. Yet some bars were cast in *Bombay.* So should that silver have come home to India?"]
SPS=[float(x) for x in os.environ.get('SPS','1.3,1.3,1.3,1.3,1.25,1.3,1.25').split(',')]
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
