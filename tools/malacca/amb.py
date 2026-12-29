import numpy as np,wave,json
SR=48000;T=50.0;n=int(T*SR);rng=np.random.default_rng(11)
def lp(x,k):
    c=np.cumsum(np.insert(x,0,0));return (c[k:]-c[:-k])/k
x=rng.standard_normal(n+400)
sea=lp(x,180)[:n];sea/=np.abs(sea).max();t=np.arange(n)/SR
sea*=0.55+0.45*np.sin(2*np.pi*t/6.5)**2
rain=(x[:n]-lp(x,6)[:n]);rain/=np.abs(rain).max()
tj=json.load(open('vo/timing.json'));W=tj['W'];w=lambda i:W[i]['s']
a,b=w(30)-.12,w(49)-.12
env=np.clip(np.minimum((t-a)/.3,(b-t)/.3),0,1)
y=sea*.5+rain*.35*env
w_=wave.open('out/rain.wav','w');w_.setnchannels(1);w_.setsampwidth(2);w_.setframerate(SR);w_.writeframes((y/np.abs(y).max()*.7*32767).astype(np.int16).tobytes());w_.close()
