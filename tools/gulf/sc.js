// ---------- map
const BOX={type:'Feature',geometry:{type:'Polygon',coordinates:[[[46,16],[46,31],[75,31],[75,16],[46,16]]]}};
const proj=geoMercator().fitExtent([[40,470],[1040,1330]],BOX);const gpath=geoPath(proj,X);
const PL={KUWAIT:[47.98,29.37],BAHRAIN:[50.58,26.22],DOHA:[51.53,25.29],DUBAI:[55.30,25.27],MUSCAT:[58.41,23.59],BOMBAY:[72.88,19.08]};
const pp=n=>proj(PL[n]);
function map(u,a=1){X.save();X.globalAlpha*=a;X.fillStyle='rgba(20,4,10,.6)';X.fillRect(40,470,1000,860);
 X.save();X.beginPath();X.rect(40,470,1000,860);X.clip();X.beginPath();gpath(LANDF);X.fillStyle='rgba(255,150,130,.13)';X.fill();X.strokeStyle='rgba(255,170,150,.75)';X.lineWidth=2;X.stroke();
 X.strokeStyle='rgba(255,150,130,.08)';X.lineWidth=1;for(let lo=44;lo<=76;lo+=4){const a=proj([lo,14]),b=proj([lo,33]);poly([a,b])}for(let la=14;la<=33;la+=3){const a=proj([44,la]),b=proj([76,la]);poly([a,b])}X.restore();
 X.strokeStyle='rgba(255,200,120,.45)';X.lineWidth=2;X.strokeRect(40,470,1000,860);txt('ARABIAN SEA',700,1210,'500 24px JB','rgba(255,200,180,.45)','center');X.restore()}
function dhow(x,y,s,u,col=GOLD,flip=1){X.save();X.translate(x,y+Math.sin(u*4)*6);X.scale(s*flip,s);X.rotate(Math.sin(u*3)*.05);
 X.fillStyle='rgba(30,6,12,.9)';X.beginPath();X.moveTo(-90,0);X.lineTo(90,-8);X.lineTo(60,34);X.lineTo(-64,34);X.closePath();X.fill();
 glow(()=>{X.beginPath();X.moveTo(-90,0);X.lineTo(90,-8);X.lineTo(60,34);X.lineTo(-64,34);X.closePath();X.stroke();poly([[0,0],[0,-130]]);X.beginPath();X.moveTo(-70,-20);X.lineTo(10,-140);X.quadraticCurveTo(40,-60,60,-12);X.closePath();X.stroke()},col,3.5);X.restore()}
function goldbar(x,y,s){X.save();X.translate(x,y);X.scale(s,s);const g=X.createLinearGradient(0,-20,0,20);g.addColorStop(0,'#fff0b0');g.addColorStop(1,'#c98a10');X.fillStyle=g;X.shadowColor='rgba(255,200,80,.7)';X.shadowBlur=18;X.beginPath();X.moveTo(-40,18);X.lineTo(40,18);X.lineTo(30,-16);X.lineTo(-30,-16);X.closePath();X.fill();X.restore()}
function bundle(x,y,s,col='#e8505a'){X.save();X.translate(x,y);X.scale(s,s);for(let i=0;i<4;i++){X.fillStyle=i%2?'#d94452':'#f06a74';X.fillRect(-46,-14-i*7,92,26)}X.fillStyle='#fff3e0';X.fillRect(-8,-36,16,46);X.fillStyle=col;X.font='22px AN';X.textAlign='center';X.fillText('₹',0,-2);X.restore()}
// 3D wireframe banknote
function note3d(cx,cy,s,ry,rx,col,ser,o={}){const a=o.a??1;const P=(x,y)=>P3([x,y,0],cx,cy,s,ry,rx);X.save();X.globalAlpha*=a;
 const c=[P(-1.3,-.65),P(1.3,-.65),P(1.3,.65),P(-1.3,.65)];X.fillStyle=o.fill||'rgba(120,10,30,.55)';X.beginPath();c.forEach((p,i)=>i?X.lineTo(p[0],p[1]):X.moveTo(p[0],p[1]));X.closePath();X.fill();
 glow(()=>{poly(c,1);poly([P(-1.18,-.53),P(1.18,-.53),P(1.18,.53),P(-1.18,.53)],1);const ring=[];for(let i=0;i<=40;i++){const q=i/40*Math.PI*2;ring.push(P(.72+.36*Math.cos(q),.36*Math.sin(q)))}poly(ring);
  for(let k=0;k<4;k++){const w=[];for(let i=0;i<=30;i++){const x=-1.05+i/30*1.2;w.push(P(x,-.25+k*.14+.04*Math.sin(x*12+k)))}poly(w)}},col,2.6);
 const sp=P(-.6,.38);txt(ser,sp[0],sp[1],`${Math.max(12,s*.22)}px AN`,col,'center');const vp=P(.72,.1);txt('₹',vp[0],vp[1],`${Math.max(12,s*.34)}px AN`,col,'center');X.restore()}
function gauge(x,y,w,h,k,u){X.fillStyle='rgba(20,4,10,.92)';X.fillRect(x,y,w,h);glow(()=>X.strokeRect(x,y,w,h),GOLD,3);const hh=h*k;const g=X.createLinearGradient(0,y+h-hh,0,y+h);g.addColorStop(0,'#ffe08a');g.addColorStop(1,'#b8740e');X.fillStyle=g;X.fillRect(x+8,y+h-hh,w-16,hh-8);
 X.strokeStyle='rgba(255,255,255,.35)';X.lineWidth=2;X.beginPath();for(let i=0;i<=20;i++){const xx=x+8+i*(w-16)/20,yy=y+h-hh+6*Math.sin(u*6+i);i?X.lineTo(xx,yy):X.moveTo(xx,yy)}X.stroke();
 for(let i=1;i<5;i++){X.fillStyle='rgba(255,230,200,.5)';X.fillRect(x+w-30,y+h*i/5,22,3)}}
function cal(x,y,yr,on,k){X.save();X.translate(x,y);X.scale(back(k),back(k));X.fillStyle=on?'rgba(255,90,90,.9)':'rgba(30,8,14,.92)';X.fillRect(-56,-44,112,88);glow(()=>X.strokeRect(-56,-44,112,88),on?CRE:GOLD,2.5);txt(yr,0,14,'38px AN',on?'#1a0306':CRE,'center');X.restore()}
const S={
 hook(u){
  if(u<1.42){const k=u/1.3;heroPhoto(k);heroText();
   bracket(690,1022,lerp(900,480,ease(k*1.5)),cl(u/.12)*(.75+.25*Math.sin(u*22)),RED,lerp(420,140,ease(k*1.5)));
   if(u>1.3){X.fillStyle=`rgba(255,255,255,${.85*(1-(u-1.3)/.12)})`;X.fillRect(0,0,1080,1920)}return}
  X.save();shake(u,3.3,18);pulses(u);label('RESERVE BANK OF INDIA · 1959',60,330,GOLD,28);
  note3d(540,1060,330,-.5+u*.45,.35,ROSE,'Z 035596');
  flap('1959',540,600,1.45,u,120,SN);
  if(u>2.6){X.save();X.globalAlpha=cl((u-2.6)/.3);bigbox('VALID: OUTSIDE INDIA',150,1420,GOLD,64);X.restore()}
  if(u>3.3)stamp('NOT FOR INDIA',540,780,-.06,3.3,u,96,RED);X.restore();
 },
 gulf(u){X.save();
  if(u<1.9){photo('deira',540,900,700,860,-.02,u,0,1.7,'Deira market, Dubai · 1950s','A city where the rupee was everyday cash',.5,.4,1.0,'contrast(1.1) sepia(.2)');label('DUBAI · 1950s',60,330,GOLD,28);X.restore();return}
  const k=u-1.9;pulses(u,.6);label('ONE CURRENCY, TWO SHORES',60,330,GOLD,28);map(u);
  const bp=pp('BOMBAY');town(bp[0],bp[1],'BOMBAY',GOLD,1,-26,'right');
  ['KUWAIT','BAHRAIN','DOHA','DUBAI','MUSCAT'].forEach((n,i)=>{const kk=(k-.2-i*.28)/.3;if(kk<0)return;const p=pp(n);ping(p[0],p[1],u+i*.2,RD);
   const off={KUWAIT:[24,-10],BAHRAIN:[-10,-40],DOHA:[-10,60],DUBAI:[24,-40],MUSCAT:[24,40]}[n];X.save();X.globalAlpha=cl(kk);label(n,p[0]+off[0]-(off[0]<0?150:0),p[1]+off[1],CRE,24);X.restore();
   coin(p[0],p[1]-lerp(0,70,ease(kk)),26,u*4+i,GOLD)});
  if(k>1.8){X.save();X.globalAlpha=cl((k-1.8)/.3);bigbox('₹ = GULF CASH',260,1440,GOLD,74);X.restore()}X.restore();
 },
 smug(u){X.save();pulses(u,.6);label('THE LOOPHOLE',60,330,GOLD,28);map(u,.9);
  const d=pp('DUBAI'),b=pp('BOMBAY');const mid=[(d[0]+b[0])/2,Math.max(d[1],b[1])+150];
  const route=[];for(let i=0;i<=30;i++){const q=i/30;route.push([(1-q)*(1-q)*d[0]+2*q*(1-q)*mid[0]+q*q*b[0],(1-q)*(1-q)*d[1]+2*q*(1-q)*mid[1]+q*q*b[1]])}
  const back_=route.map(p=>[p[0],p[1]+(p[1]-((d[1]+b[1])/2))*-0.0]).slice().reverse().map(p=>[p[0],p[1]+70]);
  town(d[0],d[1],'DUBAI',CRE,1,24);town(b[0],b[1],'BOMBAY',GOLD,1,-26,'right');
  arrow(route,(u-.3)/1.2,GOLD,8);
  const q1=ease((u-.3)/1.4),i1=Math.min(30,Math.floor(q1*30));const p1=route[i1];dhow(p1[0],p1[1]-30,.55,u,GOLD);goldbar(p1[0],p1[1]-110,.8);
  if(u>1.7){txt('GOLD IN',mid[0],mid[1]-130,'54px AN',GOLD,'center')}
  if(u>2.0){arrow(back_,(u-2.0)/1.2,ROSE,8);const q2=ease((u-2.0)/1.4),i2=Math.min(30,Math.floor(q2*30));const p2=back_[i2];dhow(p2[0],p2[1]+40,.55,u+1,ROSE,-1);bundle(p2[0],p2[1]-40,1.1);
   if(u>3.2)txt('RUPEES OUT',mid[0],mid[1]+150,'54px AN',ROSE,'center')}
  if(u>3.5){shake(u,3.5,14);stamp('SMUGGLED',540,1440,-.05,3.5,u,96,RED)}X.restore();
 },
 drain(u){X.save();
  if(u<1.8){photo('souk',540,900,900,680,.02,u,0,1.6,'Gold Souk, Dubai','Photo 2013 · the old gold market by the Creek',.5,.5,1.0,'contrast(1.08)');label('THE GOLD TRAIL',60,330,GOLD,28);X.restore();return}
  const k=u-1.8;pulses(u,.6);label("INDIA'S FOREIGN RESERVES · ILLUSTRATION",60,330,GOLD,26);
  const lv=lerp(.9,.22,eio(k/3.2));gauge(380,560,320,760,lv,u);txt('RESERVES',540,1380,'52px AN',CRE,'center');
  ['£','$','£','$','£','$'].forEach((s,i)=>{const f=((k*.9+i/6)%1);if(k<.2)return;const x=lerp(540,i%2?960:120,ease(f)),y=lerp(1250-760*lv*.0,560+760*(1-lv),0)-Math.sin(f*Math.PI)*260+f*300;X.save();X.globalAlpha=1-f;coin(x,y,40,u*5+i,i%2?GRN:GOLD);txt(s,x,y+14,'40px AN','#3a2000','center');X.restore()});
  for(let i=0;i<3;i++){const f=(k*.7+i/3)%1;goldbar(lerp(140,540,f),lerp(700,600,f)-Math.sin(f*Math.PI)*120,.9)}
  txt('GOLD ↻ RUPEES ↻ £ $ ↻ GOLD',540,1470,'500 30px JB',GOLD,'center');
  if(k>2.6){shake(u,1.8+2.6,16);stamp('DRAINED',540,850,-.06,1.8+2.6,u,110,RED)}X.restore();
 },
 zrupee(u){X.save();
  if(u<1.8){photo('rbi',540,900,920,690,-.015,u,0,1.6,'Reserve Bank of India HQ, Mumbai','Photo 2019 · the bank that issued the notes',.5,.5,1.0,'contrast(1.06)');label('MUMBAI · THE COUNTER-MOVE',60,330,GOLD,28);X.restore();return}
  const k=u-1.8;pulses(u,.5);
  if(k<3.4){label('RBI (AMENDMENT) ACT · SUMMARY',60,330,GOLD,26);
   card(540,930,930,820,-.012,enter(1.8,u),(w,h)=>{docHead(w,'RBI (AMENDMENT) ACT, 1959','In force 1 May 1959 · summary, not original text');
    typed('NEW NOTE:   Gulf rupee',46,230,'38px CP',(k-.15)/.3,INK);typed('VALID:      outside India only',46,300,'38px CP',(k-.5)/.35,'#7a1010');hl(40,262,620,54,(k-.9)/.3,'rgba(255,90,70,.35)');
    typed('Re 1, Rs 10:  RED',46,390,'38px CP',(k-1.1)/.3,INK);typed('Rs 5:        ORANGE',46,450,'38px CP',(k-1.35)/.3,INK);typed('Rs 100:      GREEN',46,510,'38px CP',(k-1.6)/.3,INK);
    typed('SERIAL PREFIX:  Z',46,640,'58px CP',(k-1.9)/.3,'#7a1010');hl(40,590,560,70,(k-2.3)/.3,'rgba(255,200,60,.55)')},'#f1e6d4');
   X.restore();return}
  label('THE GULF RUPEE',60,330,GOLD,28);const kk=k-3.4;
  [['Z',ROSE,'rgba(150,10,30,.6)',-1],['Z',OR,'rgba(150,70,0,.6)',0],['Z',GRN,'rgba(0,90,40,.6)',1]].forEach(([s,c,f,i],j)=>{const e=ease((kk-j*.15)/.5);note3d(540+i*230*e,1000+Math.abs(i)*60*e,250,-.3+i*.25+kk*.2,.4+i*.1,c,'Z 0'+(35596+j*111),{fill:f,a:cl(kk*3)})});
  flap('Z',540,620,3.5+1.8,u,130,SN);if(kk>.8){shake(u,1.8+3.4+.8,14);stamp('Z SERIES',540,1420,-.05,1.8+3.4+.8,u,100,RED)}X.restore();
 },
 deval(u){X.save();pulses(u);label('1959 → 1966',60,330,GOLD,28);
  const yrs=['1959','1960','1961','1962','1963','1964','1965','1966'];yrs.forEach((y,i)=>{const r=Math.floor(i/4),c=i%4;cal(210+c*220,600+r*120,y,u>.2+i*.22,(u-i*.08)/.3)});
  if(u>2.2){const k=u-2.2;X.save();X.globalAlpha=cl(k/.25);X.fillStyle='rgba(20,4,10,.95)';X.fillRect(110,880,860,400);glow(()=>X.strokeRect(110,880,860,400),RD,3);
   txt('6 JUNE 1966',540,960,'500 36px JB',GOLD,'center');txt('$1 = ₹7.50',540,1110,'130px AN',CRE,'center');txt('RUPEE DEVALUED',540,1220,'56px AN',RD,'center');X.restore();
   arrow([[920,920],[960,1050],[940,1180]],(k-.3)/.5,RD,10);shake(u,2.4,18)}
  if(u>3.6){stamp('GULF WALKS AWAY',540,1440,-.05,3.6,u,90,RED)}X.restore();
 },
 end(u){
  if(u>=ENDK){const k=(u-ENDK)/1.5;heroPhoto(1+k*.3);heroText();
   if(u<ENDK+.15){X.fillStyle=`rgba(255,255,255,${.8*(1-(u-ENDK)/.15)})`;X.fillRect(0,0,1080,1920)}
   bracket(690,1022,480,.85,RED,140);
   X.fillStyle='rgba(18,3,8,.82)';X.fillRect(150,1540,780,64);txt('Follow @currentcove_ for File #96',540,1585,'38px CP',CRE,'center');X.fillStyle='rgba(18,3,8,.92)';X.fillRect(20,1622,1040,196);
   X.font='500 16px JB';X.fillStyle='rgba(255,246,238,.92)';X.textAlign='center';CRED.forEach((s,i)=>X.fillText(s,540,1652+i*32));return}
  X.save();pulses(u);label('NEW MONEY IN THE GULF',60,330,GOLD,28);map(u,.85);
  const T=[['KUWAIT','KUWAIT DINAR · 1961',[24,-50]],['BAHRAIN','BAHRAIN DINAR · 1965',[-150,-95]],['DOHA','QATAR-DUBAI RIYAL · 1966',[-150,90]],['DUBAI','',[0,0]],['MUSCAT','OMAN RIAL · 1970',[24,60]]];
  T.forEach(([n,s,o],i)=>{const kk=(u-.1-i*.3)/.3;const p=pp(n);ping(p[0],p[1],u+i*.3,GOLD);if(kk>0&&s){X.save();X.globalAlpha=cl(kk);label(s,p[0]+o[0],p[1]+o[1],GOLD,24);X.restore()}});
  tile('GENIUS?',300,1440,(u-2.6)/.3,GOLD);tile('COSTLY?',780,1440,(u-3.1)/.3,RD);
  X.restore();
 }};
function heroPhoto(k){cover('hero',0,0,1080,1920,.5,.5,1.0,'blur(22px) brightness(.32)');const z=lerp(1.0,1.06,cl(k));X.save();X.translate(540,880);X.scale(z,z);X.translate(-540,-880);cover('hero',0,560,1080,640,.5,0,1.0,'contrast(1.08) saturate(1.1)');X.restore();X.strokeStyle='rgba(255,200,120,.5)';X.lineWidth=2;X.strokeRect(0,560,1080,640)}
function heroText(){const tg=X.createLinearGradient(0,0,0,600);tg.addColorStop(0,'rgba(18,3,8,.97)');tg.addColorStop(1,'rgba(18,3,8,0)');X.fillStyle=tg;X.fillRect(0,0,1080,600);
 X.save();X.shadowColor='#000';X.shadowBlur=24;txt('IN 1959 INDIA PRINTED RUPEES',540,250,'60px AN',CRE,'center');txt('NOT FOR INDIA',540,410,'150px AN',RD,'center');txt('THE SECRET GULF RUPEE',540,490,'56px AN',GOLD,'center');X.restore();
 X.fillStyle='rgba(18,3,8,.86)';X.fillRect(60,1232,960,46);X.font='500 24px JB';X.fillStyle='#ff6a5a';X.textAlign='left';X.fillText('● REAL PHOTO',80,1264);X.fillStyle=CRE;X.fillText('Gulf rupee note · serial starts with Z',290,1264)}
let SC=[],TOTAL=40,SFX=[];let ENDK=3.4;
window.setT=(s,T)=>{SC=s;TOTAL=T;SFX=[];const e=SC[SC.length-1];ENDK=e[3]-e[1]+e[4]+.05;
 for(const sc of SC){const [id,s0,s1]=sc;const add=(dt,k)=>SFX.push([+(s0+dt).toFixed(3),k]);
  if(id!=='hook')add(0,'whoosh');
  ({hook:()=>{add(.02,'rise');add(1.3,'whoosh');add(1.4,'glitch');add(1.5,'tick');add(1.7,'tick');add(2.6,'pop');add(3.3,'stamp')},
    gulf:()=>{add(.1,'paper');add(1.9,'whoosh');for(let i=0;i<5;i++)add(2.1+i*.28,'pop');add(3.7,'thud')},
    smug:()=>{add(.3,'whoosh');add(.5,'swing');add(1.7,'pop');add(2.0,'whoosh');add(3.2,'pop');add(3.5,'stamp')},
    drain:()=>{add(.1,'paper');add(1.8,'whoosh');for(let i=0;i<6;i++)add(2.0+i*.35,'tick');add(4.4,'stamp')},
    zrupee:()=>{add(.1,'paper');add(1.8,'paper');add(1.95,'type');add(2.6,'type');add(3.3,'type');add(3.7,'type');add(4.1,'marker');add(5.2,'whoosh');add(5.4,'swing');add(6.0,'stamp')},
    deval:()=>{for(let i=0;i<8;i++)add(.2+i*.22,'tick');add(2.2,'boom');add(2.5,'whoosh');add(3.6,'stamp')},
    end:()=>{for(let i=0;i<5;i++)add(.1+i*.3,'pop');add(2.6,'pop');add(3.1,'pop');add(ENDK,'whoosh');add(ENDK+.05,'glitch');add(ENDK+.15,'thud')}}[id]||(()=>{}))();
 }};
window.getSFX=()=>SFX;
let CRED=[];
window.frame=t=>{X.setTransform(1,0,0,1,0,0);X.filter='none';
 const sc=SC.find(s=>t>=s[1]&&t<s[2])||SC[SC.length-1];const id=sc[0],u=t-sc[1];
 const whipIn=id==='hook'?1:ease(u/.22);const dx=(1-whipIn)*700;
 X.save();X.translate(540+dx,960);const z=1.03+.02*Math.sin(t*.25)+.03*cl(u/6);X.scale(z,z);X.translate(-540,-960);
 X.drawImage(bg,-200,-200-t*6);vign(.55);
 (S[id]||(()=>{}))(u);
 X.restore();
 const bare=(id==='hook'&&u<1.42)||(id==='end'&&u>ENDK);
 if(dx>2){X.save();X.globalAlpha=Math.min(.5,dx/900);X.filter='blur(14px)';X.drawImage(C,-60,0);X.restore()}
 X.save();X.fillStyle='rgba(18,3,8,.82)';X.fillRect(0,40,1080,74);txt('CURRENT COVE FILES · #95',60,90,'30px AN',CRE);txt('GULF RUPEE',1020,90,'30px AN','#ff5a4a','right');X.restore();
 if(!bare)caption(sc,t);
 txt('@currentcove_',540,1868,'30px CP','rgba(255,246,238,.75)','center');
};
CRED=["Images via Wikimedia Commons: Gulf rupee note – Awmcphee (CC0);","Deira 1950s – Anonymoususer12390 (CC BY-SA 4.0); RBI Mumbai – Sailko (CC BY 3.0);","Dubai Gold Souk – Rob Young (CC BY 2.0) · map schematic, not to scale","Sources: Wikipedia (Gulf rupee; Indian rupee)","3D models, gauge and document card are illustrations/summaries · AI narration"];
Promise.all([...['58px SER','60px SERI','30px CP','40px AN','40px TY','500 24px JB'].map(f=>document.fonts.load(f)),...Object.values(IMG).map(i=>i.decode().catch(()=>0))]).then(()=>{window.go=true});
</script></body></html>
