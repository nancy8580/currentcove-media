import sys,json,wave,subprocess,numpy as np,os
sys.path.insert(0,'/home/claude/currentcove-media/tools'); from tight import load,tighten
ids=['hook','ship','loot','fury','hunt','gone','end']
txt=["In 1695, a pirate robbed India's emperor, and was *never caught.*",
"Near the Red Sea, pirate Henry Every caught Aurangzeb's treasure ship, the *Ganj-i-Sawai.*",
"On board: gold, silver and jewels worth up to six hundred thousand *pounds.*",
"A furious Aurangzeb jailed English traders. The East India Company nearly lost *India.*",
"So England put a thousand-pound bounty on his head. The first worldwide *manhunt* in history.",
"Five of his crew were hanged. Every was last seen in Ireland, in 1696. Then he simply *vanished.*",
"In 2014, a coin linked to his loot surfaced in America. Greatest heist, or greatest *escape?*"]
SPS=[float(x) for x in os.environ.get('SPS','1.22,1.2,1.2,1.2,1.2,1.2,1.16').split(',')]
out=[];SC=[];t=0.0;lead=.05
for i,(k,s) in enumerate(zip(ids,txt)):
    a,sr=load(f'vo/b{i}.wav'); a=tighten(a,sr,cap=.2)
    w=wave.open('vo/_t.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes(a.clip(-32768,32767).astype(np.int16).tobytes());w.close()
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i','vo/_t.wav','-filter:a',f'atempo={SPS[i]}','vo/_t2.wav']);a,sr=load('vo/_t2.wav')
    vd=len(a)/sr
    d=lead+vd+(.12 if i==0 else .3)+(1.6 if i==len(ids)-1 else 0)
    if i==0: d=max(d,3.2)
    seg=np.zeros(int(d*sr)); seg[int(lead*sr):int(lead*sr)+len(a)]=a; out.append(seg)
    SC.append([k,round(t,3),round(t+d,3),round(t+lead,3),round(vd,3),s]); t+=d
y=np.concatenate(out).clip(-32768,32767).astype(np.int16)
w=wave.open('vo/voice.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes(y.tobytes())
json.dump({'SC':SC,'TOTAL':round(t,3)},open('vo/timing.json','w'));[print(s[:5]) for s in SC];print(t)
