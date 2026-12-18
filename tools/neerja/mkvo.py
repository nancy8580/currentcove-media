import sys,json,wave,subprocess,numpy as np,os
sys.path.insert(0,'/home/claude/currentcove-media/tools'); from tight import load,tighten
ids=['hook','karachi','hatch','passports','door','end']
txt=["In 1986, a 22-year-old Indian flight attendant hid passports from four *hijackers*.",
"Pan Am Flight 73 sat on the tarmac in *Karachi*, with 360 passengers on board, when gunmen stormed in.",
"Neerja Bhanot alerted the cockpit. The three pilots escaped through a roof *hatch*, so the plane could never take off.",
"The hijackers wanted the Americans. She and her crew hid their passports under seats, and down a rubbish *chute*.",
"Seventeen hours later, the lights died and the gunmen opened fire. Neerja threw open an emergency *door*.",
"She was killed shielding three children, two days before her 23rd birthday. India made her the first woman to receive the *Ashoka Chakra*. And it began with a stack of passports."]
SPS=[float(x) for x in os.environ.get('SPS','1.22,1.22,1.2,1.2,1.24,1.18').split(',')]
out=[];SC=[];t=0.0;lead=.05
for i,(k,s) in enumerate(zip(ids,txt)):
    a,sr=load(f'vo/b{i}.wav'); a=tighten(a,sr,cap=.2)
    w=wave.open('vo/_t.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes(a.clip(-32768,32767).astype(np.int16).tobytes());w.close()
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i','vo/_t.wav','-filter:a',f'atempo={SPS[i]}','vo/_t2.wav']);a,sr=load('vo/_t2.wav')
    vd=len(a)/sr
    d=lead+vd+(.1 if i==0 else .16)+(.9 if i==len(ids)-1 else 0)
    if i==0: d=max(d,3.2)
    seg=np.zeros(int(d*sr)); seg[int(lead*sr):int(lead*sr)+len(a)]=a; out.append(seg)
    SC.append([k,round(t,3),round(t+d,3),round(t+lead,3),round(vd,3),s]); t+=d
y=np.concatenate(out).clip(-32768,32767).astype(np.int16)
w=wave.open('vo/voice.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes(y.tobytes())
json.dump({'SC':SC,'TOTAL':round(t,3)},open('vo/timing.json','w'));[print(s[:5]) for s in SC];print(t)
