// ---------- 3D models
function cray(cx,cy,s,ry,rx,o={}){const a=o.a??1,col=o.col||BL,u=o.t||0;const P=(x,y,z)=>P3([x,y,z],cx,cy,s,ry,rx);X.save();X.globalAlpha*=a;
 const N=12,A0=-Math.PI*.75,A1=Math.PI*.75;const ang=i=>lerp(A0,A1,i/N);
 // bench ring
 const bench=(r,y)=>{const p=[];for(let i=0;i<=N;i++){const q=ang(i);p.push(P(Math.sin(q)*r,y,-Math.cos(q)*r))}return p};
 X.fillStyle='rgba(20,40,90,.35)';const b1=bench(1.55,0),b0=bench(1.0,0);X.beginPath();b1.forEach((p,i)=>i?X.lineTo(p[0],p[1]):X.moveTo(p[0],p[1]));[...b0].reverse().forEach(p=>X.lineTo(p[0],p[1]));X.closePath();X.fill();
 glow(()=>{poly(bench(1.55,0));poly(bench(1.55,.38));for(let i=0;i<=N;i+=2){const q=ang(i);poly([P(Math.sin(q)*1.55,0,-Math.cos(q)*1.55),P(Math.sin(q)*1.55,.38,-Math.cos(q)*1.55)])}},col,2.4);
 // column panels
 for(let i=0;i<N;i++){const q0=ang(i),q1=ang(i+1);const v=[P(Math.sin(q0),-1.7,-Math.cos(q0)),P(Math.sin(q1),-1.7,-Math.cos(q1)),P(Math.sin(q1),0,-Math.cos(q1)),P(Math.sin(q0),0,-Math.cos(q0))];
  const lit=o.lock?.5:(.25+.2*Math.sin(u*3+i));X.fillStyle=i%2?`rgba(255,200,90,${lit*.45})`:`rgba(79,141,255,${lit*.6})`;X.beginPath();v.forEach((p,k)=>k?X.lineTo(p[0],p[1]):X.moveTo(p[0],p[1]));X.closePath();X.fill();
  glow(()=>poly([v[0],v[3]]),i%2?GOLD:col,2)}
 glow(()=>{const top=[],bot=[];for(let i=0;i<=N;i++){const q=ang(i);top.push(P(Math.sin(q),-1.7,-Math.cos(q)));bot.push(P(Math.sin(q),0,-Math.cos(q)))}poly(top);poly(bot);poly([P(Math.sin(A0),-1.7,-Math.cos(A0)),P(0,-1.7,0),P(Math.sin(A1),-1.7,-Math.cos(A1))])},CRE,3);
 X.restore();return P}
function rack(cx,cy,s,ry,rx,o={}){const a=o.a??1,u=o.t||0,col=o.col||CY;const P=(x,y,z)=>P3([x,y,z],cx,cy,s,ry,rx);X.save();X.globalAlpha*=a;
 for(let c=0;c<3;c++){const x0=-1.5+c*1.02,x1=x0+.96;const v=[[x0,-2.1,-.45],[x1,-2.1,-.45],[x1,0,-.45],[x0,0,-.45],[x0,-2.1,.45],[x1,-2.1,.45],[x1,0,.45],[x0,0,.45]].map(p=>P(...p));
  X.fillStyle='rgba(4,30,24,.75)';X.beginPath();[0,1,2,3].forEach((i,j)=>j?X.lineTo(v[i][0],v[i][1]):X.moveTo(v[i][0],v[i][1]));X.closePath();X.fill();
  glow(()=>[[0,1],[1,2],[2,3],[3,0],[4,5],[5,6],[6,7],[7,4],[0,4],[1,5],[2,6],[3,7]].forEach(([i,j])=>poly([v[i],v[j]])),col,2.6);
  for(let r=0;r<10;r++)for(let k=0;k<5;k++){const on=Math.sin(u*7+r*1.7+k*2.3+c*5)>.1;const p=P(x0+.14+k*.17,-1.9+r*.17,-.46);X.fillStyle=on?(k%3?CY:GOLD):'rgba(95,240,208,.15)';X.fillRect(p[0]-4,p[1]-3,8,6)}
  const lp=P(x0+.48,-.25,-.46);txt('PARAM',lp[0],lp[1],`${Math.max(10,s*.12)}px AN`,CRE,'center')}
 X.restore();return P}
function chipGrid(cx,cy,s,ry,u,k){const P=(x,y,z)=>P3([x,y,z],cx,cy,s,ry,.75);const n=8;const lit=Math.floor(k*64);
 for(let i=0;i<n;i++)for(let j=0;j<n;j++){const x=-1.75+i*.5,z=-1.75+j*.5;const idx=j*n+i;
  if(i<n-1){const on=idx<lit&&idx+1<lit;glow(()=>poly([P(x+.15,0,z),P(x+.35,0,z)]),on?GOLD:'rgba(255,200,90,.18)',on?3:1.5)}
  if(j<n-1){const on=idx<lit&&idx+n<lit;glow(()=>poly([P(x,0,z+.15),P(x,0,z+.35)]),on?GOLD:'rgba(255,200,90,.18)',on?3:1.5)}}
 for(let j=n-1;j>=0;j--)for(let i=0;i<n;i++){const x=-1.75+i*.5,z=-1.75+j*.5;const idx=j*n+i;const on=idx<lit;const h=on?-.08-.04*Math.sin(u*6+idx):-.04;
  const v=[P(x-.15,h,z-.15),P(x+.15,h,z-.15),P(x+.15,h,z+.15),P(x-.15,h,z+.15)];X.fillStyle=on?'rgba(255,200,90,.55)':'rgba(30,60,50,.8)';X.beginPath();v.forEach((p,q)=>q?X.lineTo(p[0],p[1]):X.moveTo(p[0],p[1]));X.closePath();X.fill();glow(()=>poly(v,1),on?'#fff0c0':'rgba(95,240,208,.35)',on?2.4:1.4)}}
// globe
const proj=geoOrthographic().rotate([-40,-42]).scale(440).translate([540,1000]).clipAngle(90);const gpath=geoPath(proj,X);
function globe(u,a=1){X.save();X.globalAlpha*=a;proj.rotate([-40-u*1.5,-42]);X.fillStyle='rgba(3,22,18,.95)';X.beginPath();X.arc(540,1000,440,0,7);X.fill();glow(()=>{X.beginPath();X.arc(540,1000,440,0,7);X.stroke()},CY,3);
 X.beginPath();gpath(LANDF);X.fillStyle='rgba(95,240,208,.16)';X.fill();X.strokeStyle='rgba(95,240,208,.6)';X.lineWidth=1.6;X.stroke();X.restore()}
function garc(a,b,k,col=GOLD){const f=geoInterpolate(a,b);const pts=[];for(let i=0;i<=40*cl(k);i++){const q=i/40;const p=proj(f(q));if(p){const lift=Math.sin(q*Math.PI)*60;const dx=p[0]-540,dy=p[1]-1000,d=Math.hypot(dx,dy)||1;pts.push([p[0]+dx/d*lift,p[1]+dy/d*lift])}}if(pts.length>1){X.save();X.setLineDash([16,12]);glow(()=>poly(pts),col,5);X.restore();const e=pts[pts.length-1];if(k<1){X.save();X.fillStyle=CRE;X.fillRect(e[0]-14,e[1]-11,28,22);X.strokeStyle=GOLD;X.strokeRect(e[0]-14,e[1]-11,28,22);X.restore()}}}
function padlock(x,y,s,k){if(k<=0)return;X.save();X.translate(x,y);X.scale(back(k)*s,back(k)*s);glow(()=>{X.beginPath();X.arc(0,-70,52,Math.PI,0);X.lineTo(52,-20);X.moveTo(-52,-70);X.lineTo(-52,-20);X.stroke()},RD,12);
 X.fillStyle='rgba(30,6,6,.95)';X.fillRect(-80,-20,160,130);glow(()=>X.strokeRect(-80,-20,160,130),RD,6);X.fillStyle=RD;X.beginPath();X.arc(0,30,16,0,7);X.fill();X.fillRect(-6,30,12,40);X.restore()}
function lab(x,y,s,u){X.save();X.translate(x,y);X.scale(s,s);glow(()=>{X.strokeRect(-260,-160,520,320);poly([[-300,-160],[0,-300],[300,-160]]);for(let r=0;r<3;r++)for(let c=0;c<5;c++)X.strokeRect(-220+c*92,-120+r*90,56,56);X.strokeRect(-40,80,80,80)},CY,3);
 for(let r=0;r<3;r++)for(let c=0;c<5;c++){if(Math.sin(u*3+r*2+c*1.3)>-.2){X.fillStyle='rgba(255,200,90,.5)';X.fillRect(-218+c*92,-118+r*90,52,52)}}X.restore()}
function frameFig(x,y,k,u){figure(x,y,1.1,CY);if(k<=0)return;X.save();X.translate(x+170,y-40);X.rotate(-.08);X.scale(back(k),back(k));X.fillStyle='#f6f2e8';X.fillRect(-120,-150,240,300);X.fillStyle='#0b1a2a';X.fillRect(-100,-130,200,230);cray(0,60,48,u*.8,.3,{t:u});X.fillStyle='#2a1f16';X.font='500 18px JB';X.textAlign='center';X.fillText('CRAY · PHOTO',0,135);X.restore()}
const S={
 hook(u){
  if(u<1.42){const k=u/1.3;heroPhoto(k);heroText();
   bracket(540,1010,lerp(1000,620,ease(k*1.5)),cl(u/.12)*(.75+.25*Math.sin(u*22)),RED,lerp(800,560,ease(k*1.5)));
   if(u>1.3){X.fillStyle=`rgba(255,255,255,${.85*(1-(u-1.3)/.12)})`;X.fillRect(0,0,1080,1920)}return}
  X.save();shake(u,3.0,18);pulses(u);label('WASHINGTON · 1987',60,330,CY,28);
  cray(540,1180,230,u*.5,.32,{t:u,lock:u>2.6});
  flap('1987',540,560,1.45,u,120,SN);
  padlock(540,900,1,(u-2.4)/.35);
  if(u>3.0)stamp('SALE DENIED',540,1430,-.05,3.0,u,100,RED);X.restore();
 },
 cray(u){X.save();
  if(u<2.0){photo('cray2',540,900,940,640,-.02,u,0,1.8,'Cray X-MP · museum display','Photo 2011 · the model India asked for',.5,.5,1.0,'contrast(1.06)');label('THE MACHINE',60,330,CY,28);X.restore();return}
  pulses(u,.6);label('US EXPORT DECISION · SUMMARY',60,330,CY,26);
  card(540,900,920,760,-.012,enter(2.0,u),(w,h)=>{docHead(w,'EXPORT REQUEST · CRAY X-MP','Summary of published accounts · not original text');
   typed('Buyer:     Government of India',46,240,'34px CP',(u-2.15)/.25,INK);typed('Stated use: research, weather',46,305,'34px CP',(u-2.4)/.25,INK);
   typed('US worry:  "dual use"',46,385,'40px CP',(u-2.65)/.25,INK);typed('           weapons design',46,445,'40px CP',(u-2.85)/.25,'#7a1010');hl(40,408,520,54,(u-3.1)/.3,'rgba(255,90,70,.35)');
   typed('STATUS:  DENIED',46,580,'56px CP',(u-3.3)/.25,'#7a1010')},'#efe6d2');
  if(u>3.8){shake(u,3.8,16);stamp('DUAL USE',780,1420,-.06,3.8,u,100,RED)}X.restore();
 },
 cdac(u){X.save();pulses(u);label('PUNE · 1988 · C-DAC IS BORN',60,330,CY,28);
  lab(540,860,1,u);flap('1988',540,560,.1,u,110,SN);
  const k=ease((u-1.2)/2.4);X.fillStyle='rgba(4,20,16,.92)';X.fillRect(90,1120,900,110);X.fillStyle=GOLD;X.fillRect(110,1150,860*k,50);
  txt('1988',110,1110,'500 30px JB',SN);txt('1991',970,1110,'500 30px JB',SN,'right');txt('DEADLINE: 3 YEARS',540,1110,'500 30px JB',GOLD,'center');
  const yrs=(k*3).toFixed(1);txt(yrs+' YRS',540,1192,'44px AN','#03120d','center');
  if(u>3.4){for(let i=0;i<9;i++){const f=ease((u-3.4-i*.06)/.4);coin(160+i*30,lerp(1260,1360-i*14,f),46,u*3+i,GOLD)}
   X.save();X.globalAlpha=cl((u-3.6)/.3);bigbox('BUDGET = ONE CRAY',360,1390,GOLD,64);X.restore()}
  if(u>4.8){shake(u,4.8,14);stamp('BUILD IT',540,760,-.05,4.8,u,110,RED)}X.restore();
 },
 picture(u){X.save();
  if(u<1.8){photo('wiring',540,900,760,820,.02,u,0,1.6,'Inside a Cray X-MP · hand wiring','Photo 2019 · National Cryptologic Museum',.5,1.0,2.3,'contrast(1.1)');label('WHAT HE NEVER SAW',60,330,CY,28);X.restore();return}
  pulses(u,.5);label("C-DAC'S FOUNDING CHIEF · RECALLED",60,330,CY,26);
  frameFig(330,760,(u-1.9)/.35,u);
  card(540,1240,880,330,.012,enter(2.3,u),(w,h)=>{typed('"I have only seen a',46,90,'40px CP',(u-2.4)/.3,INK);typed('picture of the Cray!',46,150,'44px CP',(u-2.7)/.3,'#7a1010');typed('But, yes, we can."',46,215,'40px CP',(u-3.0)/.3,INK);hl(40,112,460,54,(u-3.2)/.3,'rgba(255,200,60,.55)');txt('— as told to The Better India, 2017',46,290,'24px CP','#6f6253')},'#efe6d2');
  if(u>3.6){shake(u,3.6,14);stamp('NO BLUEPRINT',740,560,-.06,3.6,u,90,RED)}X.restore();
 },
 param(u){X.save();
  if(u<1.8){photo('chip',540,900,800,800,-.02,u,0,1.6,'INMOS T800 transputer chip','Chip family used in PARAM 8000 nodes',.5,.6,1.0,'contrast(1.06)');label('THE BUILDING BLOCK',60,330,CY,28);X.restore();return}
  pulses(u);const k=u-1.8;label('C-DAC · AUGUST 1991',60,330,CY,28);
  if(k<3.0){chipGrid(540,980,230,-.5+k*.12,u,ease(k/2.4));flap('1991',540,560,1.9,u,110,SN);
   X.save();X.globalAlpha=cl(k/.3);bigbox('NODES '+Math.round(64*ease(k/2.4)),70,1420,GOLD,74);X.restore();
   if(k>2.4){X.save();X.globalAlpha=cl((k-2.4)/.3);label('64 CHIPS · ONE BRAIN',560,1380,CY,32);X.restore()}X.restore();return}
  shake(u,1.8+3.0,16);rack(540,1220,250,-.45+u*.25,.25,{t:u});
  txt('PARAM 8000',540,620,'120px AN',CRE,'center');txt('INDIA\'S FIRST SUPERCOMPUTER',540,690,'40px AN',CY,'center');
  if(k>3.5)stamp('MADE IN INDIA',540,1440,-.05,1.8+3.5,u,96,RED);X.restore();
 },
 export(u){X.save();pulses(u,.5);label('1991 → THE TWIST',60,330,CY,28);globe(u);
  const IN=[73.86,18.52],T=[['GERMANY',[10,51],[30,80]],['BRITAIN',[-1.5,52.5],[-90,-40]],['RUSSIA',[37.6,55.75],[70,-40]]];
  const pi=proj(IN);ping(pi[0],pi[1],u,GOLD);txt('INDIA',pi[0]+24,pi[1]+40,'500 30px JB',GOLD);
  T.forEach(([n,c,o],i)=>{const kk=(u-.4-i*.55)/1.0;garc(IN,c,kk);if(kk>=1){const p=proj(c);if(p){ping(p[0],p[1],u+i*.3,CY);label(n,p[0]+o[0]-60,p[1]+o[1],CRE,28)}}});
  if(u>2.6){X.save();X.globalAlpha=cl((u-2.6)/.3);bigbox('EXPORTED',300,1400,CY,90);X.restore()}
  if(u>3.3){shake(u,3.3,14);stamp('SOLD ABROAD',540,620,-.05,3.3,u,100,RED)}X.restore();
 },
 end(u){
  if(u>=ENDK){const k=(u-ENDK)/1.5;heroPhoto(1+k*.3);heroText();
   if(u<ENDK+.15){X.fillStyle=`rgba(255,255,255,${.8*(1-(u-ENDK)/.15)})`;X.fillRect(0,0,1080,1920)}
   bracket(540,1010,620,.85,RED,560);
   X.fillStyle='rgba(3,14,10,.82)';X.fillRect(150,1540,780,64);txt('Follow @currentcove_ for File #94',540,1585,'38px CP',CRE,'center');X.fillStyle='rgba(3,14,10,.92)';X.fillRect(30,1625,1020,150);
   X.font='500 16px JB';X.fillStyle='rgba(243,255,248,.92)';X.textAlign='center';CRED.forEach((s,i)=>X.fillText(s,540,1662+i*32));return}
  X.save();pulses(u);label('1987 → 1991',60,330,CY,28);
  const sp=ease(u/.6);cray(300,980,140,u*.6,.3,{t:u,a:.9,lock:1});padlock(300,820,.55,(u-.3)/.3);rack(790,1000,150,-.4+u*.4,.25,{t:u,a:sp});
  X.save();X.globalAlpha=cl((u-.5)/.3);txt('1987: REFUSED',300,1170,'52px AN',RD,'center');X.restore();X.save();X.globalAlpha=cl((u-1.2)/.3);txt('1991: EXPORTED',790,1170,'52px AN',CY,'center');X.restore();
  if(u>.9&&u<2.2){glow(()=>poly([[460,900],[lerp(460,620,ease((u-.9)/.6)),900]]),GOLD,8)}
  tile('PAYBACK?',300,1360,(u-2.6)/.3,GOLD);tile('GENIUS?',780,1360,(u-3.0)/.3,CY);
  X.restore();
 }};
function heroPhoto(k){cover('hero',0,0,1080,1920,.5,.5,1.0,'blur(22px) brightness(.35)');const z=lerp(1.0,1.08,cl(k));cover('hero',0,600,1080,820,.48,.42,1.15*z,'contrast(1.1) saturate(1.05) brightness(.95)');X.strokeStyle='rgba(95,240,208,.5)';X.lineWidth=2;X.strokeRect(0,600,1080,820)}
function heroText(){const tg=X.createLinearGradient(0,0,0,660);tg.addColorStop(0,'rgba(2,10,8,.97)');tg.addColorStop(1,'rgba(2,10,8,0)');X.fillStyle=tg;X.fillRect(0,0,1080,660);
 X.save();X.shadowColor='#000';X.shadowBlur=24;txt('1987: AMERICA REFUSED INDIA',540,250,'62px AN',CRE,'center');txt('THIS MACHINE',540,400,'150px AN',RD,'center');txt('SO INDIA BUILT ITS OWN',540,480,'56px AN',CY,'center');X.restore();
 X.fillStyle='rgba(2,10,8,.86)';X.fillRect(60,1452,960,46);X.font='500 24px JB';X.fillStyle='#ff6a5a';X.textAlign='left';X.fillText('● REAL PHOTO',80,1484);X.fillStyle=CRE;X.fillText('Cray X-MP supercomputer · museum, 2019',290,1484)}
let SC=[],TOTAL=40,SFX=[];let ENDK=3.4;
window.setT=(s,T)=>{SC=s;TOTAL=T;SFX=[];const e=SC[SC.length-1];ENDK=e[3]-e[1]+e[4]+.05;
 for(const sc of SC){const [id,s0,s1]=sc;const add=(dt,k)=>SFX.push([+(s0+dt).toFixed(3),k]);
  if(id!=='hook')add(0,'whoosh');
  ({hook:()=>{add(.02,'rise');add(1.3,'whoosh');add(1.4,'glitch');add(1.5,'tick');add(2.4,'thud');add(3.0,'stamp')},
    cray:()=>{add(.1,'paper');add(2.0,'paper');add(2.15,'type');add(3.1,'marker');add(3.3,'beep');add(3.8,'stamp')},
    cdac:()=>{add(.15,'pop');for(let i=0;i<8;i++)add(1.2+i*.3,'tick');for(let i=0;i<5;i++)add(3.45+i*.08,'pop');add(4.8,'stamp')},
    picture:()=>{add(.1,'paper');add(1.9,'pop');add(2.3,'paper');add(2.4,'type');add(3.2,'marker');add(3.6,'stamp')},
    param:()=>{add(.1,'paper');add(1.8,'whoosh');for(let i=0;i<8;i++)add(1.9+i*.3,'beep');add(4.8,'thud');add(4.9,'rise');add(5.3,'stamp')},
    export:()=>{add(.4,'whoosh');add(.95,'whoosh');add(1.5,'whoosh');add(1.4,'pop');add(1.95,'pop');add(2.5,'pop');add(2.6,'thud');add(3.3,'stamp')},
    end:()=>{add(.3,'thud');add(1.2,'pop');add(2.6,'pop');add(3.0,'pop');add(ENDK,'whoosh');add(ENDK+.05,'glitch');add(ENDK+.15,'thud')}}[id]||(()=>{}))();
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
 X.save();X.fillStyle='rgba(2,10,8,.82)';X.fillRect(0,40,1080,74);txt('CURRENT COVE FILES · #93',60,90,'30px AN',CRE);txt('PARAM 8000',1020,90,'30px AN','#ff5a4a','right');X.restore();
 if(!bare)caption(sc,t);
 txt('@currentcove_',540,1868,'30px CP','rgba(243,255,248,.75)','center');
};
CRED=["Images via Wikimedia Commons: Cray X-MP & wiring – ArnoldReinhold (CC BY-SA 4.0); Cray X-MP – Rama (CC BY-SA 2.0 fr);","INMOS T800 – Armin Kübelbeck (CC BY-SA 3.0) · Globe schematic, not to scale","Sources: Wikipedia (PARAM; C-DAC; Supercomputing in India); The Better India (13 Jan 2017)","3D models and document cards are illustrations/summaries · AI narration"];
Promise.all([...['58px SER','60px SERI','30px CP','40px AN','40px TY','500 24px JB'].map(f=>document.fonts.load(f)),...Object.values(IMG).map(i=>i.decode().catch(()=>0))]).then(()=>{window.go=true});
</script></body></html>
