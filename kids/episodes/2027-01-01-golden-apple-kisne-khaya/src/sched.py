import json,wave,numpy as np
L=json.load(open('vo/lines.json'))
PRE=[0.3,0.35,0.35,0.2,0.4,0.35,0.2,1.0,0.6,0.5,1.0,2.0,0.3]
t=0;out=[]
for i,(l,p) in enumerate(zip(L,PRE)):
    t+=p; w=wave.open(f'vo/l{i:02d}.wav'); a=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768.; sr=w.getframerate()
    hop=sr//30; env=[float(np.sqrt(np.mean(a[k:k+hop]**2))) for k in range(0,len(a),hop)]
    m=max(env) or 1; env=[round(min(1,(e/m)**.7*1.15),3) for e in env]
    out.append(dict(i=i,who=l['who'],text=l['text'],start=round(t,3),dur=l['dur'],env=env)); t+=l['dur']
TOTAL=round(t+2.4,2)
json.dump({'lines':out,'TOTAL':TOTAL},open('timing.json','w'),ensure_ascii=False)
for o in out: print(o['i'],o['who'],o['start'],round(o['start']+o['dur'],2))
print('TOTAL',TOTAL)
