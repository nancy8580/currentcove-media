import json,numpy as np,wave
sr=48000;T=json.load(open('vo/timing.json'));N=int((T['TOTAL']+.5)*sr);y=np.zeros(N)
rng=np.random.default_rng(3)
def add(s,t,g=1.0):
    i=int(t*sr); s=s[:max(0,N-i)]; y[i:i+len(s)]+=s*g
def whoosh(d=.35):
    n=int(d*sr); x=rng.normal(0,1,n); env=np.sin(np.linspace(0,np.pi,n))**2
    # simple lowpass sweep via moving average of varying width
    out=np.convolve(x,np.ones(12)/12,'same'); return out*env*.5
def click():
    n=int(.04*sr); return rng.normal(0,1,n)*np.exp(-np.linspace(0,30,n))*.6
def hit(f=55,d=.9):
    t=np.arange(int(d*sr))/sr; return np.sin(2*np.pi*f*t*(1-0.3*t))*np.exp(-t*4.5)*.9
def tick():
    t=np.arange(int(.03*sr))/sr; return np.sin(2*np.pi*2400*t)*np.exp(-t*160)*.35
def drone(d):
    t=np.arange(int(d*sr))/sr; base=sum(np.sign(np.sin(2*np.pi*f*t)) for f in (82,84.5))*.5
    am=.6+.4*np.sin(2*np.pi*24*t); env=np.minimum(1,t/.15)*np.minimum(1,(d-t)/.6)
    return np.convolve(base*am,np.ones(30)/30,'same')*env*.18
SC=T['SC']
add(drone(2.6),0.0); add(drone(3.2),SC[-1][1],.8)
for k,s,e,*_ in SC[1:]: add(whoosh(),s-.12,.8); add(click(),s,.7)
nums={'hook':[0.0],'need':[1.6],'every':[2.2],'easter':[2.0,4.4],'candy':[5.0],'lifted':[2.4]}
for k,s,e,*_ in SC:
    for st in nums.get(k,[]):
        add(hit(60,.7),s+st,.6)
        for j in range(8): add(tick(),s+st+j*.1,.6)
add(hit(45,1.4),[x for x in SC if x[0]=='candy'][0][1],1.0)
y=y/ max(1,np.abs(y).max())*0.8
w=wave.open('sfx.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((y*32767).astype(np.int16).tobytes());w.close()
