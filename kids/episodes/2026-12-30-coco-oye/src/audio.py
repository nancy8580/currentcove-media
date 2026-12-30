import json,wave,numpy as np
SR=48000; TJ=json.load(open('timing.json')); TOT=TJ['TOTAL']; N=int((TOT+.3)*SR)
rng=np.random.default_rng(20261230)
def env(n,a,d):
    e=np.exp(-np.arange(n)/(d*SR)); k=max(1,int(a*SR)); e[:k]*=np.linspace(0,1,k); return e
def lp(x,k): return np.convolve(x,np.ones(k)/k,'same')
def tone(f0,f1,dur,a=.002,d=.1,shape='sin'):
    n=int(dur*SR); t=np.arange(n)/SR; f=np.linspace(f0,f1,n); ph=2*np.pi*np.cumsum(f)/SR
    w=np.sin(ph) if shape=='sin' else np.sign(np.sin(ph))*.6
    return w*env(n,a,d)
def noise(dur,hi=3,lo=30): n=int(dur*SR); x=rng.standard_normal(n); return lp(x,hi)-lp(x,lo)
def snd(k):
    if k=='pop': return tone(500,1500,.12,.001,.035)*.7
    if k=='boing': n=int(.6*SR); t=np.arange(n)/SR; f=220+160*np.sin(2*np.pi*9*t)*np.exp(-t*4); return np.sin(2*np.pi*np.cumsum(f)/SR)*env(n,.003,.25)*.6
    if k=='whoosh': n=int(.4*SR); return noise(.4,5,50)*np.sin(np.linspace(0,np.pi,n))**2*.55
    if k=='ding': return (tone(1568,1568,1.0,.001,.35)+.4*tone(3136,3136,1.0,.001,.2))*.35
    if k=='click': return tone(2500,1800,.03,.0005,.006)*.6+noise(.03,1,4)*env(int(.03*SR),.0005,.004)*.4
    if k=='jump': return tone(300,900,.25,.005,.12)*.4
    if k=='thud': n=int(.35*SR); return tone(90,45,.35,.002,.1)*.9+lp(rng.standard_normal(n),20)*env(n,.001,.03)*.5
    if k=='flap':
        out=np.zeros(int(.5*SR))
        for i in range(4): s=noise(.06,2,12)*env(int(.06*SR),.004,.02)*.5; j=int(i*.11*SR); out[j:j+len(s)]+=s
        return out
    if k=='sting': return np.concatenate([tone(196,196,.25,.003,.2,'sq')*.3, tone(185,185,.55,.003,.4,'sq')*.3])
    if k=='slide': n=int(.7*SR); return (tone(900,250,.7,.01,.5)*.25+noise(.7,3,20)*np.linspace(1,0,n)*.25)
    if k=='whirr': n=int(.8*SR); t=np.arange(n)/SR; return np.sin(2*np.pi*np.cumsum(300+200*t)/SR)*(.5+.5*np.sin(2*np.pi*30*t))*np.sin(np.linspace(0,np.pi,n))*.2
    if k=='beep': return tone(1760,1760,.09,.002,.06,'sq')*.35
    if k=='lock': return np.concatenate([tone(1320,1320,.1,.002,.08,'sq'),tone(1760,1760,.25,.002,.2,'sq')])*.35
    if k=='rattle':
        n=int(.75*SR); t=np.arange(n)/SR; return noise(.75,2,8)*(np.sin(2*np.pi*25*t)>0)*.3*np.linspace(.4,1,n)+tone(400,1200,.75,.01,.6)*.15
    if k=='boom': n=int(1.4*SR); t=np.arange(n)/SR; return np.sin(2*np.pi*np.cumsum(70-40*t/1.4)/SR)*env(n,.003,.4)*1.1+lp(rng.standard_normal(n),25)*env(n,.002,.3)*1.0
    if k=='twinkle':
        out=np.zeros(int(1.2*SR))
        for i,f in enumerate([2093,2637,3136,2637,2093]): s=tone(f,f,.25,.001,.08)*.2; j=int(i*.13*SR); out[j:j+len(s)]+=s
        return out
    if k=='sparkle':
        out=np.zeros(int(.9*SR))
        for i in range(7): f=2500+rng.random()*2500; s=tone(f,f,.2,.001,.05)*.18; j=int(i*.08*SR); out[j:j+len(s)]+=s
        return out
    if k=='giggle':
        out=np.zeros(int(.9*SR))
        for i in range(5):
            n=int(.11*SR); t=np.arange(n)/SR; f0=520-i*25; ph=2*np.pi*np.cumsum(f0*(1+.06*np.sin(2*np.pi*30*t)))/SR
            v=(np.sin(ph)+.5*np.sin(2*ph)+.3*np.sin(3*ph))*np.sin(np.linspace(0,np.pi,n))**1.5*.22; j=int(i*.15*SR); out[j:j+n]+=v
        return out
    if k=='crumbs':
        out=np.zeros(int(.8*SR))
        for i in range(10): s=noise(.02,1,3)*env(int(.02*SR),.0005,.005)*.35; j=int(rng.random()*.7*SR); out[j:j+len(s)]+=s
        return out
    if k=='catch': x=tone(700,500,.08,.001,.03)*.3; x[:int(.06*SR)]+=noise(.06,2,10)*env(int(.06*SR),.001,.02)*.3; return x
    if k=='squeak': n=int(.25*SR); t=np.arange(n)/SR; return np.sin(2*np.pi*np.cumsum(1400+500*np.sin(2*np.pi*6*t))/SR)*env(n,.01,.12)*.35
    if k=='tiptoe':
        out=np.zeros(int(2.3*SR))
        for i in range(7): s=tone(900,700,.05,.001,.015)*.25; j=int((i*.52/ 1.0 if i<1 else i*.30)*SR); out[j:j+len(s)]+=s
        return out
    if k=='whistle': n=int(.7*SR); return tone(2400,700,.7,.02,.6)*.25*np.linspace(.4,1,n)
    if k=='bonk': return tone(520,300,.18,.001,.06)*.7+tone(1040,600,.18,.001,.04)*.3
    if k=='zip': n=int(.35*SR); return tone(600,2600,.35,.005,.3)*.25+noise(.35,3,15)*np.sin(np.linspace(0,np.pi,n))*.2
    if k=='launch': n=int(1.0*SR); return noise(1.0,4,40)*np.linspace(.2,1,n)*np.exp(-np.linspace(0,1,n))*.6+tone(150,500,1.0,.05,.8)*.2
    if k=='sad': return np.concatenate([tone(660,640,.3,.01,.25),tone(587,560,.3,.01,.25),tone(523,440,.6,.01,.5)])*.18
    if k=='sneeze': n=int(.6*SR); x=noise(.6,2,25)*env(n,.005,.18)*1.2; return x+tone(400,200,.6,.003,.15)*.3
    if k=='chime':
        out=np.zeros(int(2.0*SR))
        for i,f in enumerate([1047,1319,1568,2093,2637]): s=(tone(f,f,1.2,.002,.5)+.3*tone(2*f,2*f,1.2,.002,.3))*.16; j=int(i*.09*SR); out[j:j+len(s)]+=s
        return out
    if k=='splash':
        n=int(.5*SR); x=noise(.5,2,12)*np.sin(np.linspace(0,np.pi,n))**.6*.35
        for i in range(6): s=tone(900+rng.random()*900,400,.06,.001,.03)*.2; j=int(rng.random()*.42*SR); x[j:j+len(s)]+=s
        return x
    if k=='stretch': n=int(1.3*SR); t=np.arange(n)/SR; return np.sin(2*np.pi*np.cumsum(180+420*t/1.3+25*np.sin(2*np.pi*14*t))/SR)*np.linspace(.15,.4,n)*(1-np.exp(-t*20))
    if k=='splat': n=int(.5*SR); return lp(rng.standard_normal(n),6)*env(n,.002,.12)*1.2+tone(160,60,.5,.002,.15)*.6
    if k=='tick': return tone(3200,3000,.025,.0005,.008)*.4+tone(1600,1500,.025,.0005,.01)*.3
    if k=='grow': n=int(1.0*SR); return (tone(300,1200,1.0,.05,.9)*.18+tone(450,1800,1.0,.05,.9)*.1)*np.sin(np.linspace(0,np.pi,n))
    if k=='snore':
        out=np.zeros(int(2.4*SR))
        for i in range(2): n=int(.9*SR); x=noise(.9,3,25)*np.sin(np.linspace(0,np.pi,n))**2*.25+tone(110,90,.9,.2,.6)*.1; j=int(i*1.2*SR); out[j:j+n]+=x
        return out
    if k=='blast': n=int(3.4*SR); t=np.arange(n)/SR; return noise(3.4,3,30)*(.6+.4*np.sin(2*np.pi*7*t))*np.minimum(1,t*8)*np.clip((3.4-t)/.3,0,1)*.45
    if k=='shake':
        out=np.zeros(int(.7*SR))
        for i in range(7): s2=noise(.07,2,14)*env(int(.07*SR),.003,.03)*.45; j=int(i*.09*SR); out[j:j+len(s2)]+=s2
        return out
    if k=='puff': n=int(.35*SR); return lp(rng.standard_normal(n),8)*env(n,.005,.08)*.8
    if k=='poof': n=int(.6*SR); return lp(rng.standard_normal(n),5)*env(n,.003,.15)*1.0+tone(200,80,.6,.002,.2)*.4
    if k=='powerdown': return tone(900,120,.8,.005,.6,'sq')*.18
    if k=='inhale': n=int(.55*SR); return noise(.55,3,25)*np.linspace(0,1,n)**2*.4+tone(300,700,.55,.05,.5)*.08
    if k=='wind': n=int(4.0*SR); t=np.arange(n)/SR; return noise(4.0,4,60)*(np.minimum(1,t*3))*np.clip((4.0-t)/.8,0,1)*(.7+.3*np.sin(2*np.pi*.8*t))*.55
    if k=='whistledown': n=int(2.0*SR); return tone(2200,500,2.0,.05,1.8)*.18*np.sin(np.linspace(0,np.pi,n))
    if k=='whirl': n=int(.9*SR); t=np.arange(n)/SR; return noise(.9,3,20)*(.5+.5*np.sin(2*np.pi*9*t))*np.sin(np.linspace(0,np.pi,n))*.45
    if k=='chatter':
        out=np.zeros(int(1.0*SR))
        for i in range(12): s2=tone(1800,1500,.03,.0005,.01)*.3+noise(.03,1,3)*env(int(.03*SR),.0005,.006)*.3; j=int(i*.075*SR); out[j:j+len(s2)]+=s2
        return out
    if k=='slurp':
        n=int(.9*SR); t=np.arange(n)/SR; x=noise(.9,2,10)*(.5+.5*np.sin(2*np.pi*14*t))*np.sin(np.linspace(0,np.pi,n))*.35; return x+tone(500,900,.9,.05,.8)*.06
    if k=='roll':
        n=int(1.1*SR); t=np.arange(n)/SR; return noise(1.1,4,40)*(.6+.4*np.sin(2*np.pi*18*t))*np.minimum(1,t*5)*np.clip((1.1-t)/.3,0,1)*.3
    if k=='fizz':
        n=int(2.0*SR); t=np.arange(n)/SR; return noise(2.0,1,3)*(.5+.5*(rng.random(n)>.7))*np.minimum(1,t*6)*np.clip((2.0-t)/.6,0,1)*.25
    if k=='patter':
        out=np.zeros(int(2.4*SR))
        for i in range(16): s2=tone(260,140,.06,.001,.025)*.35+noise(.06,2,10)*env(int(.06*SR),.001,.02)*.25; j=int(i*.15*SR); out[j:j+len(s2)]+=s2
        return out
    if k=='rustle':
        n=int(1.2*SR); t=np.arange(n)/SR; return noise(1.2,1,6)*(.5+.5*np.sin(2*np.pi*9*t)**2)*env(n,.02,.5)*.35
    if k=='rise': n=int(.7*SR); return noise(.7,2,8)*np.linspace(0,1,n)**2*.2+tone(400,1400,.7,.05,.7)*.08
    if k=='firework':
        n=int(1.4*SR); t=np.arange(n)/SR; return np.sin(2*np.pi*np.cumsum(90-50*t/1.4)/SR)*env(n,.002,.25)*.7+lp(rng.standard_normal(n),12)*env(n,.002,.15)*.6
    if k=='crackle':
        out=np.zeros(int(1.6*SR))
        for i in range(40): s2=noise(.015,1,2)*env(int(.015*SR),.0005,.004)*(.2+rng.random()*.3); j=int((.05+rng.random()*1.4)*SR); out[j:j+len(s2)]+=s2
        return out
    return np.zeros(10)
sfx=np.zeros(N)
for t,k in json.load(open('sfx.json')):
    s=snd(k); i=int(t*SR); m=min(len(s),N-i); sfx[i:i+m]+=s[:m]
# voices
vo=np.zeros(N)
for l in TJ['lines']:
    w=wave.open(f"vo/l{l['i']:02d}.wav"); a=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768.
    i=int(l['start']*SR); m=min(len(a),N-i); vo[i:i+m]+=a[:m]
# music: island groove (steel-drum-ish lead + marimba + ukulele strum + shaker), 112 bpm, C  Am  F  G  (night: brighter)
def ks(f,dur,amp=.3,decay=.996):
    n=int(dur*SR); p=max(2,int(SR/f)); buf=rng.uniform(-1,1,p); out=np.zeros(n)
    for i in range(n): out[i]=buf[i%p]; buf[i%p]=decay*.5*(buf[i%p]+buf[(i+1)%p])
    return out*amp
def marimba(f,dur,amp=.35):
    n=int(dur*SR); t=np.arange(n)/SR; return (np.sin(2*np.pi*f*t)+.25*np.sin(2*np.pi*4*f*t)*np.exp(-t*30))*np.exp(-t*5)*amp
def steel(f,dur,amp=.18):
    n=int(dur*SR); t=np.arange(n)/SR; return (np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*2.02*f*t)*np.exp(-t*3)+.25*np.sin(2*np.pi*3.97*f*t)*np.exp(-t*6))*np.exp(-t*3.2)*np.minimum(1,t*200)*amp
NOTE=lambda m:440*2**((m-69)/12)
chords=[[60,64,67],[57,60,64],[53,57,60],[55,59,62]]; bass=[36,33,29,31]
bpm=112; beat=60/bpm; mus=np.zeros(N); cache={}
def add(x,t):
    i=int(t*SR); m=min(len(x),N-i)
    if m>0: mus[i:i+m]+=x[:m]
booms=[x[0] for x in json.load(open('sfx.json')) if x[1]=='boom']; T_boom=booms[0]
mel=[76,79,81,79,76,74,72,74, 76,79,84,83,81,79,76,79, 72,76,77,76,74,72,71,72, 74,76,79,76,74,71,67,71]
t=0; bar=0
def hole(tt): return T_boom-.5<tt<T_boom+1.4
while t<TOT:
    ch=chords[bar%4]
    for b in range(8):
        tt=t+b*beat/2
        if hole(tt): continue
        if b in (1,3,5,6):
            for j,m in enumerate(ch):
                key=('u',m)
                if key not in cache: cache[key]=ks(NOTE(m),.6,.12)
                add(cache[key],tt+j*.012)
    for b in range(8):
        tt=t+b*beat/2
        if hole(tt) or (b%2 and bar%2==0): continue
        m=mel[(bar*8+b)%32]+(12 if tt>T_boom+2 and b%4==0 else 0)
        add(steel(NOTE(m),.6),tt)
    for b in (0,1.5,2,3):
        tt=t+b*beat
        if hole(tt): continue
        add(marimba(NOTE(bass[bar%4]+12),beat*1.2,.4),tt)
    for b in range(16):
        tt=t+b*beat/4
        if hole(tt): continue
        add(noise(.04,1,3)*env(int(.04*SR),.003,.012)*(.06 if b%2 else .03),tt)
    t+=4*beat; bar+=1
# gentle surf ambience
surf=noise(TOT+.3,6,90)[:N]; tt=np.arange(N)/SR; surf*= (.55+.45*np.sin(2*np.pi*tt/6.5)**2)*.12
# duck under dialogue
de=np.abs(vo); k=int(.25*SR); de=np.convolve(de,np.ones(k)/k,'same'); de=np.clip(de/ (de.max()*.25),0,1)
mus*= (1-.6*de)
mus/=np.max(np.abs(mus))+1e-9; sfx/=np.max(np.abs(sfx))+1e-9
mix=vo*1.0+mus*.2+sfx*.45+surf*.5
# fade out
f=int(.8*SR); mix[-f:]*=np.linspace(1,0,f)
mix/=np.max(np.abs(mix))*1.05
st=np.stack([mix,mix],1)
w=wave.open('mix.wav','w'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st*32767).astype(np.int16).tobytes()); w.close()
print('ok',N/SR)
