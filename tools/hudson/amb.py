import json,numpy as np,wave
SR=48000;tj=json.load(open('vo/timing.json'));T=tj['TOTAL']+.5;W=tj['W'];n=int(T*SR);t=np.arange(n)/SR
rng=np.random.default_rng(1549)
def lp(x,k):return np.convolve(x,np.ones(k)/k,'same')
c=[0,16,33,36,48,59,82,92,102];S=[W[i]['s']-.12 for i in c]+[T]
def seg(a,b):m=((t>=a)&(t<b)).astype(float);return lp(m,int(.25*SR))
wind=lp(rng.standard_normal(n),40)-lp(rng.standard_normal(n),300)*.3;wind*=.6+.4*np.sin(2*np.pi*.13*t)**2
roar=lp(rng.standard_normal(n),6)-lp(rng.standard_normal(n),60);whine=np.sin(2*np.pi*np.cumsum(2400+40*np.sin(2*np.pi*.3*t))/SR)*.05
eng=(roar*.8+whine)
water=lp(rng.standard_normal(n),30)*(.5+.5*np.sin(2*np.pi*.4*t)**4)
fer=np.sin(2*np.pi*np.cumsum(52+2*np.sin(t))/SR)*.3+lp(rng.standard_normal(n),80)*.6
river=seg(S[0],S[1])+seg(S[6],S[9])
x=eng*.5*seg(S[1],S[2]+.2)+wind*.55*(seg(S[2],S[5])+river*.6)+water*.5*river+fer*.35*(seg(S[7],S[9])+seg(S[0],S[1]))+wind*.15*seg(S[5],S[6])
x/=np.abs(x).max()*1.1
w=wave.open('out/amb.wav','w');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((x*32767).astype(np.int16).tobytes());w.close();print('ok')
