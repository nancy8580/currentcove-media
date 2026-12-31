import json,numpy as np,wave
SR=48000;tj=json.load(open('vo/timing.json'));T=tj['TOTAL']+.5;W=tj['W'];n=int(T*SR);t=np.arange(n)/SR
rng=np.random.default_rng(7)
def lp(x,k):return np.convolve(x,np.ones(k)/k,'same')
wind=lp(rng.standard_normal(n),60)-lp(rng.standard_normal(n),400)*.3
wind*=.5+.5*np.sin(2*np.pi*.11*t)**2
# turboprop drone: ~ blade-pass buzz + rumble
f=95+3*np.sin(2*np.pi*.2*t)
eng=.35*np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*.3+.4*np.sin(2*np.pi*np.cumsum(f/2)/SR)
eng=lp(eng,24)+lp(rng.standard_normal(n),12)*.15
a=W[88]['s']-.12;b=W[107]['s']-.12
m=np.ones(n);m[(t>a)&(t<b)]=0;m=lp(m,int(.3*SR))
x=wind*.6*(1.6-m*.6)+eng*.55*m
x/=np.abs(x).max()*1.1
w=wave.open('out/amb.wav','w');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((x*32767).astype(np.int16).tobytes());w.close()
