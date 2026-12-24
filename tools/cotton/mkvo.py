import sys,json,wave,subprocess,numpy as np,os
sys.path.insert(0,'/root/ccm/tools'); from tight import load,tighten
ids=['hook','war','banks','share','news','july','end']
txt=["A war in America made Bombay insanely rich. Then it broke the city in *one day*.",
"In 1861, America's Civil War cut off Britain's cotton. Indian cotton became *gold*.",
"Money poured into Bombay. By 1864, it had thirty-one *banks*.",
"A Back Bay land share, worth five thousand rupees, sold for *fifty thousand*.",
"Then, on 1 May 1865, the news arrived. The war was *over*.",
"On 1 July, countless share deals fell due, and nobody could pay. The bubble *burst*.",
"That share crashed below two thousand. All because of a war in *America*."]
SPS=[float(x) for x in os.environ.get('SPS','1.2,1.25,1.25,1.25,1.28,1.25,1.2').split(',')]
out=[];SC=[];t=0.0;lead=.05
for i,(k,s) in enumerate(zip(ids,txt)):
    a,sr=load(f'vo/b{i}.wav'); a=tighten(a,sr,cap=.2)
    w=wave.open('vo/_t.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes(a.clip(-32768,32767).astype(np.int16).tobytes());w.close()
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i','vo/_t.wav','-filter:a',f'atempo={SPS[i]}','vo/_t2.wav']);a,sr=load('vo/_t2.wav')
    vd=len(a)/sr
    d=lead+vd+(.1 if i==0 else .16)+(.8 if i==len(ids)-1 else 0)
    if i==0: d=max(d,3.4)
    seg=np.zeros(int(d*sr)); seg[int(lead*sr):int(lead*sr)+len(a)]=a; out.append(seg)
    SC.append([k,round(t,3),round(t+d,3),round(t+lead,3),round(vd,3),s]); t+=d
y=np.concatenate(out).clip(-32768,32767).astype(np.int16)
w=wave.open('vo/voice.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes(y.tobytes())
json.dump({'SC':SC,'TOTAL':round(t,3)},open('vo/timing.json','w'));[print(s[:5]) for s in SC];print(t)

