import json,numpy as np,wave
SR=48000;tj=json.load(open('vo/timing.json'));T=tj['TOTAL']+.5;W=tj['W'];n=int(T*SR);t=np.arange(n)/SR
rng=np.random.default_rng(1971)
def lp(x,k):return np.convolve(x,np.ones(k)/k,'same')
c=[0,18,29,47,61,80,95,114,127];S=[W[i]['s']-.1 for i in c]+[T];S[0]=0
def seg(a,b):m=((t>=a)&(t<b)).astype(float);return lp(m,int(.2*SR))
eng=lp(rng.standard_normal(n),12)-lp(rng.standard_normal(n),120);eng*=.6+.4*np.sin(2*np.pi*11*t)**2  # diesel/Meteor engine rumble with piston flutter
clank=np.zeros(n)
for k in range(int(T*3)):
    i=int((k/3+rng.random()*.2)*SR);L=int(.05*SR)
    if i+L<n:clank[i:i+L]+=np.sin(2*np.pi*(900+rng.random()*600)*np.arange(L)/SR)*np.exp(-np.arange(L)/(.01*SR))*.3
wind=lp(rng.standard_normal(n),50)-lp(rng.standard_normal(n),400)*.3;wind*=.6+.4*np.sin(2*np.pi*.11*t)**2
crick=np.sin(2*np.pi*4400*t)*(np.sin(2*np.pi*28*t)>.6)*(np.sin(2*np.pi*.7*t)>0)*.05
arty=np.zeros(n)
for k in range(int(T/2.2)):
    i=int((k*2.2+rng.random())*SR);L=int(1.4*SR)
    if i+L<n:x=lp(rng.standard_normal(L),60)*np.exp(-np.arange(L)/(.35*SR));arty[i:i+L]+=x*(.4+.6*rng.random())
fire=lp(rng.standard_normal(n),3)*(rng.random(n)>.997)*3+lp(rng.standard_normal(n),30)*.4
war=seg(S[0],S[1])+seg(S[3],S[6])+seg(S[8],S[9])
night=seg(S[1],S[3]);dusk=seg(S[6],S[8])
x=eng*.55*(war+night*.8)+clank*(seg(S[0],S[1])+seg(S[2],S[3]))+arty*.9*(war+night*.5)+crick*night*.6+wind*.5*(dusk+war*.3+night*.3)+fire*.25*seg(S[4],S[6])
x/=np.abs(x).max()*1.1
w=wave.open('out/amb.wav','w');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((x*32767).astype(np.int16).tobytes());w.close();print('ok')
