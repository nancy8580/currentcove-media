import sys,json,wave,subprocess,numpy as np,os
sys.path.insert(0,'/home/claude/currentcove-media/tools'); from tight import load,tighten
ids=['hook','post','wire','fire','wait','dawn','end']
txt=["One night in 1971, about 120 Indian soldiers faced over 40 enemy *tanks* in the Thar desert.",
"This was Longewala, a tiny border post in Rajasthan. Their commander was told he could retreat. He chose to *stay.*",
"Just after midnight, the tanks rolled in. The enemy saw barbed wire, thought it was a *minefield,* and lost two hours.",
"Then the spare fuel tanks on their tanks caught fire, lighting them up like *targets* for India's anti-tank guns.",
"But the real help couldn't come yet. India's Hunter jets had no night vision. They had to wait for *dawn.*",
"At first light, the jets struck. By the end, around *36* tanks were destroyed or abandoned. India lost two men.",
"That tiny post is now a war memorial. But who really won Longewala? The soldiers, or the *jets?*"]
SPS=[float(x) for x in os.environ.get('SPS','1.32,1.32,1.32,1.32,1.3,1.32,1.25').split(',')]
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
