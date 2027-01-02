import json,numpy as np,wave
SR=48000;tj=json.load(open('vo/timing.json'));T=tj['TOTAL']+.5;W=tj['W'];n=int(T*SR);t=np.arange(n)/SR
rng=np.random.default_rng(1930)
def lp(x,k):return np.convolve(x,np.ones(k)/k,'same')
c=[0,13,25,39,56,70,91,105,123];S=[0]+[W[i]['s']-.1 for i in c[1:]]+[T]
def seg(a,b):m=((t>=a)&(t<b)).astype(float);return lp(m,int(.25*SR))
wind=lp(rng.standard_normal(n),40)-lp(rng.standard_normal(n),300)*.3;wind*=.6+.4*np.sin(2*np.pi*.13*t)**2
surf=lp(rng.standard_normal(n),18)*(.35+.65*np.sin(2*np.pi*.09*t)**6)
rain=rng.standard_normal(n)-lp(rng.standard_normal(n),4)
def drone(f0,beat=.0):ph=np.cumsum(f0*(1+.01*np.sin(2*np.pi*.7*t)))/SR;x=np.sign(np.sin(2*np.pi*ph))*.3+np.sin(2*np.pi*ph*2)*.3;return lp(x,8)*(1+beat*np.sin(2*np.pi*3*t))
eng=drone(62,.3)+drone(64.5,.3)
car=lp(rng.standard_normal(n),30)*.5+np.sin(2*np.pi*np.cumsum(38+6*np.sin(t))/SR)*.3
birds=np.zeros(n)
for k in range(40):
  t0=S[7]+rng.random()*(T-S[7]);i0=int(t0*SR);L=int(.12*SR)
  if i0+L<n:tt=np.arange(L)/SR;birds[i0:i0+L]+=np.sin(2*np.pi*(2600+1400*np.sin(2*np.pi*12*tt))*tt)*np.hanning(L)*.15
night=seg(S[0],S[1])+seg(S[3],S[4])+seg(S[5],S[7])
x=wind*.4*(night+seg(S[1],S[3])*.8)+surf*.5*(seg(S[1],S[4])+seg(S[5],S[7]))+rain*.05*(seg(S[0],S[1])+seg(S[5],S[7]))
x+=eng*.22*(seg(S[0],S[1])*.4+seg(S[3],S[4])*.5)+eng*.6*seg(S[6],S[7])*np.clip((t-S[6])/(S[7]-S[6]),0,1)
x+=car*.4*seg(S[5],S[6])+birds+wind*.15*seg(S[7],T)
x/=np.abs(x).max()*1.1
w=wave.open('out/amb.wav','w');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((x*32767).astype(np.int16).tobytes());w.close();print('ok')
