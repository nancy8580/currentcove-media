import sys, json, subprocess, numpy as np, math, re
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
W,H,FPS=1080,1920,30
F='/root/ccm/tools/fonts/'
SERIF=lambda s: ImageFont.truetype(F+'DMSerifDisplay-Regular.ttf',s)
SERIFI=lambda s: ImageFont.truetype(F+'DMSerifDisplay-Italic.ttf',s)
MONO=lambda s: ImageFont.truetype(F+'CourierPrime-Regular.ttf',s)
def INTER(s,w=650):
    f=ImageFont.truetype(F+'Inter.ttf',s)
    try: f.set_variation_by_axes([w])
    except Exception:
        try: f.set_variation_by_axes([14,w])
        except Exception: pass
    return f
ACC=(255,90,78); WHITE=(245,242,235); GREY=(150,150,150)
T=json.load(open('vo/timing.json')); SC=T['SC']; TOTAL=T['TOTAL']
DL='/root/dl/berlin/'
# shots per scene: (src, in, weight, cx)
SHOTS={
 'hook':[('vittles',512.3,1.3,.55),('vittles',559.3,1.0,.45)],
 'cut':[('vittles',114.0,1.0,.5),('vittles',97.0,1.0,.5),('vittles',99.6,.8,.5)],
 'need':[('vittles',25.0,1.0,.5),('vittles',48.0,1.0,.5),('vittles',44.0,.8,.45)],
 'every':[('vittles',540.5,1.0,.5),('vittles',547.0,1.0,.55)],
 'easter':[('tempelhof',13.0,1.0,.5),('vittles',422.0,1.0,.5),('vittles',445.0,.9,.5),('vittles',448.6,.8,.5)],
 'candy':[('vittles',505.0,.8,.5),('vittles',559.0,1.1,.5),('vittles',565.0,1.0,.5),('vittles',567.6,1.0,.5)],
 'lifted':[('vittles',400.0,.8,.5),('vittles',318.6,.9,.5),('tempelhof',16.0,1.0,.5)],
 'end':[('vittles',517.0,1.0,.55)],
}
HEAD={'hook':('A city fed from the ','SKY'),'cut':('Every road ','CUT'),'need':('4,500 tons. Every ','DAY'),
 'every':('A plane every ','3 MINUTES'),'easter':('The Easter ','PARADE'),'candy':('Then came the ','CHOCOLATE'),
 'lifted':('Blockade ','LIFTED'),'end':('Could your city ','SURVIVE?')}
LOWER={'hook':'WEST BERLIN · 1948','cut':'24 JUNE 1948 · SOVIET BLOCKADE','need':'WEST BERLIN · 2.5 MILLION PEOPLE',
 'every':'AIR CORRIDORS INTO BERLIN','easter':'16 APRIL 1949 · 24 HOURS','candy':'CANDY ON HANDKERCHIEF PARACHUTES',
 'lifted':'12 MAY 1949','end':'OPERATION VITTLES · 1948–49'}
KEY={'two','half','million','sky','24th','cut','every','coal','thousand','three','minutes','easter','fourteen','hundred',
 'thirteen','children','chocolate','parachutes','fifty','lifted','air','airdrops','yes','no','road','rail'}
# timeline of shots
shots=[]
for k,s,e,vs,vd,tx in SC:
    L=SHOTS[k]; tw=sum(x[2] for x in L); t=s
    for j,(src,tin,wgt,cx) in enumerate(L):
        d=(e-s)*wgt/tw
        if k=='end' : d=e-s
        shots.append(dict(scene=k,src=src,tin=tin,s=t,e=t+d,cx=cx,first=(j==0))); t+=d
def scene_at(t):
    for x in SC:
        if x[1]<=t<x[2]: return x
    return SC[-1]
def shot_at(t):
    for x in shots:
        if x['s']<=t<x['e']: return x
    return shots[-1]
# captions: chunks of 3-5 words timed by chars
CAP=[]
for k,s,e,vs,vd,tx in SC:
    words=tx.split(); chunks=[];cur=[]
    for w_ in words:
        cur.append(w_)
        if len(cur)>=4 or w_.endswith(('.','?',',')) and len(cur)>=2: chunks.append(cur);cur=[]
    if cur: chunks.append(cur)
    tot=sum(len(' '.join(c)) for c in chunks); t=vs
    for c in chunks:
        d=vd*len(' '.join(c))/tot; CAP.append((t,t+d,c)); t+=d
def cap_at(t):
    for a,b,c in CAP:
        if a<=t<b+.15: return c
    return None
# frame source cache
cache={}
def film(sh, t):
    key=id(sh)
    if key not in cache:
        cache.clear()
        dur=sh['e']-sh['s']+.2
        raw=subprocess.run(['ffmpeg','-v','error','-ss',str(sh['tin']),'-t',str(dur),'-i',DL+sh['src']+'.mp4',
            '-vf','fps=30,scale=656:480,format=gray','-f','rawvideo','-'],capture_output=True).stdout
        n=len(raw)//(656*480); cache[key]=np.frombuffer(raw[:n*656*480],np.uint8).reshape(n,480,656)
    arr=cache[key]; i=min(len(arr)-1,int((t-sh['s'])*FPS)); return arr[i]
rng=np.random.default_rng(7)
GRAIN=[(rng.normal(0,1,(H//2,W//2))*9).astype(np.float32) for _ in range(6)]
yy,xx=np.mgrid[0:1350,0:1080]; VIG=(1-0.45*(((xx-540)/620)**2+((yy-675)/780)**2)).clip(.35,1).astype(np.float32)
def ease(x): x=max(0,min(1,x)); return 1-(1-x)**3
def fmt(n): return f'{int(round(n)):,}'
def tw(d,txt,font): b=d.textbbox((0,0),txt,font=font); return b[2]-b[0]
def frame(t):
    fi=int(t*FPS)
    sh=shot_at(t); sc=scene_at(t); k=sc[0]; ls=t-sc[1]; lsh=t-sh['s']
    g=film(sh,t).astype(np.float32)
    # crop 4:5 around cx
    cw=384; x0=int(np.clip(sh['cx']*656-cw/2,0,656-cw))
    z=1.0+0.07*(lsh/max(.5,sh['e']-sh['s']))  # slow push
    if lsh<0.2: z+=0.10*(1-lsh/0.2)**2       # punch on cut
    if k=='end': z=1.0+0.12*(ls/ (sc[2]-sc[1]))
    cwz=cw/z; chz=480/z; cxp=x0+cw/2; cyp=240
    img=Image.fromarray(g.clip(0,255).astype(np.uint8)).crop((int(cxp-cwz/2),int(cyp-chz/2),int(cxp+cwz/2),int(cyp+chz/2))).resize((1080,1350),Image.BICUBIC)
    a=np.asarray(img,np.float32)
    a=(a-128)*1.12+128+6
    a*=1+0.025*math.sin(fi*1.7)  # flicker
    a=a*VIG
    gr=GRAIN[fi%6]; a+=np.kron(gr,np.ones((2,2),np.float32))[:1350,:1080]
    a=a.clip(0,255)
    # warm sepia tint
    fl=np.stack([a*1.0,a*0.97,a*0.9],-1).clip(0,255).astype(np.uint8)
    filmimg=Image.fromarray(fl)
    # background: blurred film fill, dark
    bg=filmimg.resize((54,68)).resize((W,H),Image.BILINEAR)
    bg=ImageEnhance.Brightness(bg).enhance(.22)
    can=bg.copy()
    FY=300
    can.paste(filmimg,(0,FY))
    d=ImageDraw.Draw(can,'RGBA')
    # top bar
    d.text((48,62),'ARCHIVE FILM',font=MONO(34),fill=ACC)
    d.text((48+tw(d,'ARCHIVE FILM ',MONO(34)),62),'· US NATIONAL ARCHIVES',font=MONO(34),fill=GREY)
    yr='1949' if k in ('easter','candy','lifted','end') else '1948'
    if k=='candy': yr='1948'
    d.text((W-48-tw(d,yr,MONO(52)),52),yr,font=MONO(52),fill=WHITE)
    # headline
    h1,h2=HEAD[k]; fsz=96; hf=SERIF(fsz)
    while tw(d,h1+h2,hf)>W-90: fsz-=4; hf=SERIF(fsz)
    tot=tw(d,h1+h2,hf); x=(W-tot)//2; hy=150
    sl=ease(ls/0.35); off=int((1-sl)*40)
    if ls<0.35 and k!='hook': d.rectangle((0,hy-10,W,hy+120),fill=(0,0,0,0))
    alpha=int(255*sl) if k!='hook' else 255
    d.text((x,hy+(off if k!='hook' else 0)),h1,font=hf,fill=WHITE+(alpha,))
    d.text((x+tw(d,h1,hf),hy+(off if k!='hook' else 0)),h2,font=hf,fill=ACC+(alpha,))
    # lower third on film
    lt=LOWER[k]; lf=MONO(36); lw=tw(d,lt,lf)+60; ly=FY+1350-150
    p=ease((ls-0.25)/0.4)
    if p>0 and k!='end':
        xr=int(-lw+p*(lw+40))
        d.rectangle((xr,ly,xr+lw,ly+70),fill=(8,8,8,215)); d.rectangle((xr,ly,xr+10,ly+70),fill=ACC)
        d.text((xr+34,ly+15),lt,font=lf,fill=WHITE)
    # source tag on film
    d.text((W-30-tw(d,'REAL FOOTAGE',MONO(26)),FY+24),'REAL FOOTAGE',font=MONO(26),fill=(230,230,230,170))
    # big numbers
    def big(val,label,st,dur=None,fs=210,y=None,count=True,suffix=''):
        lt_=ls-st
        if lt_<0 or (dur and lt_>dur): return
        q=ease(lt_/0.9) if count else 1
        txt=val if isinstance(val,str) else fmt(val*q)+suffix
        f=SERIF(fs); sw=tw(d,txt,f); yy_=y or FY+420
        sc_=1+0.15*max(0,1-lt_/0.18)
        d.rectangle((0,yy_-40,W,yy_+fs+140),fill=(0,0,0,105))
        fs2=int(fs*sc_); f2=SERIF(fs2); sw2=tw(d,txt,f2)
        d.text(((W-sw2)//2,yy_-(fs2-fs)//2),txt,font=f2,fill=ACC)
        lf2=MONO(44); d.text(((W-tw(d,label,lf2))//2,yy_+fs+62),label,font=lf2,fill=WHITE)
    if k=='hook': big(2500000,'PEOPLE · FED BY AIR',0.0,count=False if t<0.05 else True)
    if k=='need': big(4500,'TONS NEEDED, EVERY DAY',1.6)
    if k=='every': big('3 MIN','BETWEEN PLANES · DAY AND NIGHT',2.2,count=False)
    if k=='easter':
        big(1398,'FLIGHTS IN 24 HOURS',2.0,dur=2.4); big(12941,'TONS IN 24 HOURS',4.4)
    if k=='candy': big(250000,'TINY PARACHUTES BY JAN 1949',5.0,suffix='+',fs=190)
    if k=='lifted': big(2300000,'TONS · ALL BY AIR',2.4,fs=180)
    if k=='end':
        q=ease((ls-0.3)/0.4)
        if q>0:
            for i_,(tx_,col) in enumerate([('YES',ACC),('NO',WHITE)]):
                cx_=W//2+(-200 if i_==0 else 200); cy_=FY+560
                r=int(110*q*(1+0.06*math.sin(ls*6+i_)))
                d.rounded_rectangle((cx_-170,cy_-r,cx_+170,cy_+r),radius=r,fill=(10,10,10,225),outline=col,width=6)
                f=SERIF(120); d.text((cx_-tw(d,tx_,f)//2,cy_-78),tx_,font=f,fill=col)
            d.text(((W-tw(d,'Answer in the comments',MONO(42)))//2,FY+760),'Answer in the comments',font=MONO(42),fill=WHITE)
    # captions below film
    c=cap_at(t)
    if c:
        cf=INTER(54,700); words=c; parts=[]
        tot=sum(tw(d,w_+' ',cf) for w_ in words); x=(W-tot)//2; cy=1700
        for w_ in words:
            clean=re.sub(r'[^a-z0-9]','',w_.lower())
            col=ACC if clean in KEY else WHITE
            d.text((x,cy),w_,font=cf,fill=col); x+=tw(d,w_+' ',cf)
    # credits on end
    if k=='end' and ls>1.0:
        for j_,cr in enumerate(['Footage: Operation Vittles (1948), US Air Force,','US National Archives via archive.org. Public domain.']):
            d.text(((W-tw(d,cr,MONO(24)))//2,FY+1350+(-110 if False else 0)-0+j_*30-1350+1350-0+0) if False else ((W-tw(d,cr,MONO(24)))//2,FY+1240+j_*30),cr,font=MONO(24),fill=(225,225,225))
    d.text(((W-tw(d,'@currentcove_',MONO(32)))//2,1835),'@currentcove_',font=MONO(32),fill=GREY)
    # flash on scene cut
    if ls<0.1 and k!='hook':
        f_=1-ls/0.1; can=Image.blend(can,Image.new('RGB',(W,H),(255,250,240)),0.75*f_)
    return can
if __name__=='__main__':
    if sys.argv[1]=='stills':
        ts=[float(x) for x in sys.argv[2].split(',')]
        ims=[frame(t).resize((360,640)) for t in ts]
        sheet=Image.new('RGB',(360*min(6,len(ims)),640*math.ceil(len(ims)/6)))
        for i,im in enumerate(ims): sheet.paste(im,((i%6)*360,(i//6)*640))
        sheet.save(sys.argv[3]);
    else:
        n=int(TOTAL*FPS)
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
            '-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p','video.mp4'],stdin=subprocess.PIPE)
        for i in range(n):
            p.stdin.write(frame(i/FPS).tobytes())
            if i%150==0: print(i,n,flush=True)
        p.stdin.close(); p.wait()
