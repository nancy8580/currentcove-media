import sys,json,wave,subprocess,numpy as np,os
sys.path.insert(0,'/home/claude/currentcove-media/tools'); from tight import load,tighten
ids=['hook','strike','scramble','fight','chute','chief','end']
txt=["In 1971, India captured a pilot who would one day run Pakistan's *air force*.",
"On 22 November, 12 days before war was declared, Pakistani Sabre jets attacked Indian troops near *Boyra*.",
"Four tiny Indian Gnats scrambled from Dum Dum, in Kolkata. Small, low, and almost impossible to *spot*.",
"The fight lasted about three minutes. Two Sabres went down, and one pilot thought he'd been hit by ground *fire*.",
"He parachuted onto Indian lines. Soldiers rushed him, until an Indian captain shielded him with his *body*.",
"After a year and a half as a prisoner, he went home. In 1997, he became Pakistan's air *chief*.",
"All from the first air battle of a war that hadn't even started. And the man who saved him?"]
SPS=[float(x) for x in os.environ.get('SPS','1.22,1.27,1.27,1.27,1.28,1.28,1.25').split(',')]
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
