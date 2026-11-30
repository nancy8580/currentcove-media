import sys,json,wave,subprocess,numpy as np,os
sys.path.insert(0,'/home/claude/currentcove-media/tools'); from tight import load,tighten
ids=['hook','boy','press','bribe','agents','arrest','end']
txt=["An Indian con man printed fake government paper worth over 20,000 crore *rupees.*",
"As a boy, he sold fruit on trains. Then he found the paper every Indian contract and property deal must be printed on: *stamp paper.*",
"He bought old printing machines at government *auctions,* linked to the security press in Nashik.",
"Officials were bribed. Real stamp paper ran short, and his *fakes* filled the gap.",
"An army of agents sold them to *banks,* insurance firms and stockbrokers, across more than ten states.",
"In 2001, police finally caught him on a trip to Ajmer. His fine: 202 crore *rupees.*",
"His fakes fooled India because the machines were *real.* So how many of those papers are still sitting in someone's file today?"]
SPS=[float(x) for x in os.environ.get('SPS','1.3,1.26,1.26,1.24,1.2,1.26,1.22').split(',')]
out=[];SC=[];t=0.0;lead=.05
for i,(k,s) in enumerate(zip(ids,txt)):
    a,sr=load(f'vo/b{i}.wav'); a=tighten(a,sr,cap=.2)
    w=wave.open('vo/_t.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes(a.clip(-32768,32767).astype(np.int16).tobytes());w.close()
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i','vo/_t.wav','-filter:a',f'atempo={SPS[i]}','vo/_t2.wav']);a,sr=load('vo/_t2.wav')
    vd=len(a)/sr
    d=lead+vd+(.15 if i==0 else .22)+(1.4 if i==len(ids)-1 else 0)
    seg=np.zeros(int(d*sr)); seg[int(lead*sr):int(lead*sr)+len(a)]=a; out.append(seg)
    SC.append([k,round(t,3),round(t+d,3),round(t+lead,3),round(vd,3),s]); t+=d
y=np.concatenate(out).clip(-32768,32767).astype(np.int16)
w=wave.open('vo/voice.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes(y.tobytes())
json.dump({'SC':SC,'TOTAL':round(t,3)},open('vo/timing.json','w'));[print(s[:5]) for s in SC];print(t)
