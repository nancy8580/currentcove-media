// ---------- 3D wireframe brilliant-cut diamond
const DN=8;function gemV(){const T=[],G=[];for(let i=0;i<DN;i++){const a=i/DN*Math.PI*2;T.push([Math.cos(a)*.55,-.36,Math.sin(a)*.55])}for(let i=0;i<DN*2;i++){const a=(i-.5)/(DN*2)*Math.PI*2;G.push([Math.cos(a),0,Math.sin(a)])}return{T,G,K:[0,1.02,0]}}
const GEM=gemV();
function gem3d(cx,cy,s,ry,rx=.38,col=CH,a=1,sp=0){X.save();X.globalAlpha*=a;const P=p=>P3(p,cx,cy,s,ry,rx);const T=GEM.T.map(P),G=GEM.G.map(P),K=P(GEM.K);
 // inner fill + fire
 const rg=X.createRadialGradient(cx,cy-s*.1,s*.05,cx,cy,s*1.1);rg.addColorStop(0,'rgba(220,245,255,.30)');rg.addColorStop(.6,'rgba(120,170,255,.12)');rg.addColorStop(1,'rgba(20,30,80,.0)');X.fillStyle=rg;X.beginPath();G.forEach((p,i)=>i?X.lineTo(p[0],p[1]):X.moveTo(p[0],p[1]));X.closePath();X.fill();
 X.fillStyle='rgba(8,14,40,.55)';X.beginPath();G.forEach((p,i)=>i?X.lineTo(p[0],p[1]):X.moveTo(p[0],p[1]));X.lineTo(K[0],K[1]);X.closePath();X.fill();
 glow(()=>{poly(T,1);poly(G,1);for(let i=0;i<DN;i++){poly([T[i],G[2*i]]);poly([T[i],G[2*i+1]]);poly([T[(i+1)%DN],G[2*i+1]])}for(let i=0;i<DN*2;i+=1)poly([G[i],K])},col,2.6);
 // sparkles
 for(let i=0;i<5;i++){const q=(sp*1.3+i*.21)%1;const p=[T,G][i%2][(i*5)%(i%2?16:8)];const r=26*Math.sin(q*Math.PI);if(r>2){X.save();X.globalCompositeOperation='lighter';X.strokeStyle='rgba(255,255,255,.9)';X.lineWidth=3;X.shadowColor='#fff';X.shadowBlur=18;poly([[p[0]-r,p[1]],[p[0]+r,p[1]]]);poly([[p[0],p[1]-r],[p[0],p[1]+r]]);X.restore()}}
 X.restore()}
function rough(cx,cy,s,u,col=GOLD,a=1){X.save();X.globalAlpha*=a;X.translate(cx,cy);X.rotate(u*.4);const pts=[];for(let i=0;i<11;i++){const q=i/11*Math.PI*2;const r=s*(.75+.25*Math.sin(i*2.7+1)+.1*Math.cos(i*5));pts.push([Math.cos(q)*r,Math.sin(q)*r*.85])}
 X.fillStyle='rgba(60,50,30,.6)';X.beginPath();pts.forEach((p,i)=>i?X.lineTo(p[0],p[1]):X.moveTo(p[0],p[1]));X.closePath();X.fill();glow(()=>{poly(pts,1);for(let i=0;i<11;i+=2)poly([pts[i],[pts[(i+5)%11][0]*.3,pts[(i+5)%11][1]*.3]])},col,3);X.restore()}
// India map
const proj=geoMercator().fitExtent([[120,480],[960,1330]],IN_);const gpath=geoPath(proj,X);
const KRISHNA=[[73.7,17.9],[74.6,16.9],[75.6,16.5],[76.6,16.3],[77.5,16.2],[78.3,16.1],[79.2,16.6],[79.9,16.5],[80.6,16.5],[81.1,15.9]];
function imap(u,a=1){X.save();X.globalAlpha*=a;X.save();X.beginPath();X.rect(40,440,1000,920);X.clip();X.beginPath();gpath(LANDF);X.fillStyle='rgba(191,232,255,.05)';X.fill();
 X.beginPath();gpath(IN_);X.fillStyle='rgba(30,50,110,.5)';X.fill();glow(()=>{X.beginPath();gpath(IN_);X.stroke()},'rgba(191,232,255,.75)',2.5);
 const kp=KRISHNA.map(p=>proj(p));const n=Math.max(2,Math.floor(kp.length*cl(u/1.2)));glow(()=>poly(kp.slice(0,n)),'rgba(127,180,255,.95)',6);X.restore();X.restore()}
function shoe(x,y,s,open,col=CH){X.save();X.translate(x,y);X.scale(s,s);const P=[[-200,-20],[-150,-150],[-60,-160],[-20,-60],[120,-40],[200,0],[210,40],[-200,40]];
 X.fillStyle='rgba(10,14,34,.92)';X.beginPath();P.forEach((p,i)=>i?X.lineTo(p[0],p[1]):X.moveTo(p[0],p[1]));X.closePath();X.fill();glow(()=>{poly(P,1);poly([[-200,40],[-200,70],[-110,70],[-110,40]])},col,4);
 // heel compartment sliding open
 X.save();X.translate(-155-open*120,55);glow(()=>X.strokeRect(-45,-15,90,30),GOLD,3);X.restore();X.restore()}
function ship(x,y,s,u,col=CH){X.save();X.translate(x,y+Math.sin(u*3)*6);X.rotate(Math.sin(u*2)*.04);X.scale(s,s);X.fillStyle='rgba(10,14,34,.92)';const H=[[-120,0],[120,0],[90,40],[-90,40]];X.beginPath();H.forEach((p,i)=>i?X.lineTo(p[0],p[1]):X.moveTo(p[0],p[1]));X.closePath();X.fill();
 glow(()=>{poly(H,1);poly([[-40,0],[-40,-150]]);poly([[40,0],[40,-120]]);poly([[-40,-140],[-90,-60],[-40,-60]]);poly([[40,-110],[0,-40],[40,-40]])},col,3);X.restore()}
function sword(cx,cy,s,ang,col=CH,gk=1){X.save();X.translate(cx,cy);X.rotate(ang);X.scale(s,s);X.fillStyle='rgba(10,14,34,.92)';
 const B=[[-14,-40],[14,-40],[10,-520],[0,-560],[-10,-520]];X.beginPath();B.forEach((p,i)=>i?X.lineTo(p[0],p[1]):X.moveTo(p[0],p[1]));X.closePath();X.fill();
 glow(()=>{poly(B,1);poly([[0,-60],[0,-500]]);poly([[-110,-40],[110,-40]]);poly([[-110,-40],[-120,-20]]);poly([[110,-40],[120,-20]]);X.strokeRect(-12,-38,24,140);X.beginPath();X.arc(0,116,18,0,7);X.stroke()},col,3.4);
 X.restore();if(gk>0){const p=[cx+Math.sin(ang)*-(-40)*s*0,cy];}}
function beams(u,col=SAND){X.save();const vx=540,vy=760;for(let i=-5;i<=5;i++){glow(()=>poly([[vx,vy],[vx+i*260,1500]]),'rgba(227,194,122,.35)',3)}
 for(let k=0;k<6;k++){const y=lerp(vy+20,1500,Math.pow(k/5,1.7));glow(()=>poly([[0,y],[1080,y]]),'rgba(227,194,122,.28)',2)}
 [[-1,1],[1,1]].forEach(([d])=>glow(()=>poly([[vx,420],[vx+d*560,980]]),col,10));glow(()=>poly([[vx,420],[vx,1000]]),col,8);X.restore()}
function jewel(x,y,s,k,col,kind){if(k<=0)return;X.save();X.translate(x,y);X.scale(s*back(k),s*back(k));X.fillStyle='rgba(10,14,34,.9)';
 glow(()=>{if(kind==0){X.beginPath();X.arc(0,0,40,Math.PI,0);X.stroke();for(let i=0;i<5;i++){X.beginPath();X.arc(-40+i*20,-10-Math.sin(i/4*Math.PI)*30,6,0,7);X.stroke()}}
  else if(kind==1){X.beginPath();X.arc(0,-10,34,0,Math.PI);X.stroke();X.beginPath();X.arc(0,36,12,0,7);X.stroke()}
  else{X.beginPath();X.ellipse(0,0,22,30,0,0,7);X.stroke();X.beginPath();X.arc(0,-40,8,0,7);X.stroke()}},col,3);X.restore()}
const S={
 hook(u){
  if(u<1.42){const k=u/1.3;heroPhoto(k);heroText();
   bracket(540,930,lerp(1040,760,ease(k*1.5)),cl(u/.12)*(.75+.25*Math.sin(u*22)),RED,lerp(720,560,ease(k*1.5)));
   if(u>1.3){X.fillStyle=`rgba(255,255,255,${.85*(1-(u-1.3)/.12)})`;X.fillRect(0,0,1080,1920)}return}
  X.save();shake(u,1.42,18);pulses(u);label('PARIS · 19 OCTOBER 2025',60,330,GOLD,28);
  const k=u-1.42;gem3d(540,960,lerp(80,300,back(k/.7)),u*.9,.42,CH,1,u);
  X.save();X.globalAlpha=cl(k/.3);[[-1],[1]].forEach(([d])=>{X.strokeStyle='rgba(255,74,58,.5)';X.lineWidth=3;X.setLineDash([14,10]);X.lineDashOffset=-u*60;poly([[540+d*420,1460],[540+d*380,560]])});X.setLineDash([]);X.restore();
  if(k>.6){X.save();X.globalAlpha=cl((k-.6)/.2);bigbox('140 CARATS',300,1330,GOLD,70);X.restore()}
  flap('2025',540,560,1.42,u,110,SN);
  if(k>2.2){shake(u,1.42+2.2,14);stamp('LEFT BEHIND',540,1480,-.05,1.42+2.2,u,92,RED)}X.restore();
 },
 mine(u){X.save();pulses(u,.6);label('GOLCONDA REGION · INDIA',60,330,GOLD,28);imap(u);
  const kl=proj([80.03,16.72]);if(u>.6){ping(kl[0],kl[1],(u*.8)%1,RD);X.save();X.globalAlpha=cl((u-.6)/.2);label('KOLLUR MINE',kl[0]-380,kl[1]-60,GOLD,30);X.restore()}
  const kr=proj([77.6,16.2]);if(u>1.0){X.save();X.globalAlpha=cl((u-1)/.3);txt('KRISHNA RIVER',kr[0]-60,kr[1]+60,'500 26px JB',BL,'center');X.restore()}
  if(u>.3)flap('1698',800,560,.3,u,100,SN);
  if(u>2.2){const k=u-2.2;rough(800,1180,lerp(20,110,back(k/.5)),u,GOLD);X.fillStyle='rgba(8,10,24,.92)';X.fillRect(140,1360,800,170);glow(()=>X.strokeRect(140,1360,800,170),GOLD,3);
   counter(lerp(0,426,eio(k/1.6)),400,1490,CRE,120);txt('CARATS',600,1440,'500 28px JB',GOLD);txt('ROUGH · PER PITT, 1701',600,1485,'500 22px JB',GOLD)}
  X.restore();
 },
 shoe(u){X.save();
  if(u<1.6){photo('fort',540,900,900,640,-.02,u,0,1.4,'Fort St. George, Madras (Chennai)','Seat of the British governor · photo 2014',.5,.5,1.0,'contrast(1.08)');label('MADRAS · 1701',60,330,GOLD,28);X.restore();return}
  const k=u-1.6;pulses(u,.6);label('MADRAS → LONDON · 1702',60,330,GOLD,28);
  const op=ease(k/.5)-ease((k-1.4)/.4);shoe(560,980,1.6,op);
  const gy=lerp(560,1068,eio((k-.5)/.8));if(k<1.6)gem3d(560-155*1.6-op*120*1.6,gy,lerp(70,26,ease((k-.5)/.8)),u*2,.4,CH,1,u);
  if(k>1.8){ship(lerp(-200,1250,cl((k-1.8)/2.2)),1360,1,u);X.save();X.globalAlpha=cl((k-1.8)/.3);bigbox("HIDDEN IN THE HEEL",160,560,GOLD,66);X.restore()}
  X.restore();
 },
 regent(u){X.save();pulses(u,.6);label('RECORD OF SALE · 1717',60,330,GOLD,28);
  card(540,900,940,840,-.012,enter(0,u),(w,h)=>{docHead(w,'THE PITT DIAMOND','Summary of the documented record · not an original');
   typed('FOUND:   Kollur mine, India',46,230,'36px CP',(u-.2)/.35,INK);
   typed('ROUGH:   ~426 carats',46,295,'36px CP',(u-.5)/.35,INK);
   typed('CUT:     London, 1704-1706',46,360,'36px CP',(u-.8)/.35,INK);
   typed('FINAL:   140.64 carats',46,425,'36px CP',(u-1.1)/.35,'#7a1010');hl(40,388,520,52,(u-1.4)/.3,'rgba(255,90,70,.35)');
   typed('BUYER:   Philippe d\'Orleans,',46,510,'36px CP',(u-1.6)/.35,INK);typed('         Regent of France',46,560,'36px CP',(u-1.9)/.35,INK);
   typed('PRICE:   £135,000',46,650,'44px CP',(u-2.4)/.35,'#7a1010');hl(40,610,480,58,(u-2.8)/.3,'rgba(255,200,60,.55)')},'#ece4d0');
  if(u>3.9){shake(u,3.9,14);stamp('« LE RÉGENT »',540,1430,-.05,3.9,u,100,RED)}X.restore();
 },
 stolen(u){X.save();
  if(u<1.7){photo('garde',540,900,920,560,.02,u,0,1.5,'Hôtel du Garde-Meuble, Paris','Crown jewels stolen here, 1792 · photo c.1855',.5,.5,1.0,'contrast(1.1) sepia(.2)');label('PARIS · SEPTEMBER 1792',60,330,GOLD,28);X.restore();return}
  const k=u-1.7;pulses(u,.5);label('A PARIS ATTIC',60,330,GOLD,28);beams(u);
  // torch cone sweeping, finds the gem in the beam
  const tx=lerp(150,540,eio(k/1.6));X.save();X.globalCompositeOperation='lighter';const tg=X.createRadialGradient(tx,900,0,tx,900,260);tg.addColorStop(0,'rgba(255,230,160,.35)');tg.addColorStop(1,'rgba(255,230,160,0)');X.fillStyle=tg;X.beginPath();X.moveTo(540,1800);X.lineTo(tx-200,880);X.lineTo(tx+200,880);X.closePath();X.fill();X.restore();
  if(k>1.3)gem3d(540,900,lerp(10,90,back((k-1.3)/.5)),u*1.5,.4,CH,1,u);
  flap('1792',540,560,1.7,u,100,SN);
  if(k>2.3){shake(u,1.7+2.3,14);stamp('FOUND',540,1240,-.05,1.7+2.3,u,110,RED);bigbox('IN THE ROOF TIMBERS',170,1420,GOLD,60)}
  X.restore();
 },
 sword(u){X.save();pulses(u,.6);label('FRANCE · 1797-1812',60,330,GOLD,28);
  if(u<2.2){card(540,860,880,620,.015,enter(0,u),(w,h)=>{docHead(w,'COLLATERAL LOG','Summary · Regent diamond pledged by the French state');
   typed('1797-98  pledged · banker, Berlin',46,240,'32px CP',(u-.2)/.3,INK);typed('1798-1801 pledged · Amsterdam',46,310,'32px CP',(u-.5)/.3,INK);
   typed('1801     REDEEMED',46,400,'42px CP',(u-.9)/.3,'#7a1010');hl(40,362,420,54,(u-1.2)/.3,'rgba(255,200,60,.55)')},'#ece4d0');
   if(u>.9){X.save();X.globalAlpha=cl((u-.9)/.2);X.restore()}}
  else{const k=u-2.2;sword(540,1180,1.25,lerp(-.6,-.08,back(k/.6)));gem3d(540+Math.sin(lerp(-.6,-.08,back(k/.6)))*0,1180,lerp(20,58,back(k/.6)),u*2,.5,CH,1,u);
   if(k>.5){X.save();X.globalAlpha=cl((k-.5)/.2);bigbox("ON NAPOLEON'S SWORD",130,560,GOLD,64);X.restore()}
   if(k>1.1){shake(u,2.2+1.1,12);stamp('1812',840,1480,-.06,2.2+1.1,u,80,RED)}}
  X.restore();
 },
 end(u){
  if(u>=ENDK){const k=(u-ENDK)/1.5;heroPhoto(1+k*.3);heroText();
   if(u<ENDK+.15){X.fillStyle=`rgba(255,255,255,${.8*(1-(u-ENDK)/.15)})`;X.fillRect(0,0,1080,1920)}
   bracket(540,930,760,.85,RED,560);
   X.fillStyle='rgba(6,8,20,.82)';X.fillRect(150,1540,780,64);txt('Follow @currentcove_ for File #99',540,1585,'38px CP',CRE,'center');X.fillStyle='rgba(6,8,20,.92)';X.fillRect(20,1622,1040,196);
   X.font='500 16px JB';X.fillStyle='rgba(234,246,255,.92)';X.textAlign='center';CRED.forEach((s,i)=>X.fillText(s,540,1652+i*32));return}
  X.save();
  if(u<1.5){photo('gallery',540,900,920,560,-.02,u,0,1.3,"Galerie d'Apollon, Louvre",'Home of the French crown jewels · photo 2014',.5,.5,1.0,'contrast(1.08)');label('THE LOUVRE · 2025',60,330,GOLD,28);X.restore();return}
  const k=u-1.5;pulses(u);label('19 OCT 2025 · INCIDENT',60,330,RD,28);
  // vault case: 8 jewels vanish one by one, the Regent stays
  X.fillStyle='rgba(6,10,26,.85)';X.fillRect(90,460,900,760);glow(()=>X.strokeRect(90,460,900,760),'rgba(191,232,255,.6)',3);
  const cols=[GOLD,CY,VIO,GOLD,CY,VIO,GOLD,CY];for(let i=0;i<8;i++){const gx=200+(i%4)*227,gy=i<4?560:1110;const out=ease((k-.3-i*.18)/.35);if(out<1){X.save();X.globalAlpha=1-out;X.translate(out*300,-out*120);jewel(gx,gy,1.1,1,cols[i],i%3);X.restore()}
   if(out>0){X.save();X.globalAlpha=.5*out;X.strokeStyle=RD;X.lineWidth=3;X.setLineDash([8,8]);X.strokeRect(gx-55,gy-55,110,110);X.restore()}}
  gem3d(540,840,150,u*.9,.42,CH,1,u);
  if(k>1.9){ping(540,840,(u*.6)%1,GRN);X.save();X.globalAlpha=cl((k-1.9)/.2);X.fillStyle='rgba(6,8,20,.92)';X.fillRect(140,1270,800,140);glow(()=>X.strokeRect(140,1270,800,140),RD,3);txt('8 JEWELS TAKEN · ~€88M',540,1365,'66px AN',RD,'center');X.restore()}
  if(k>2.8){shake(u,1.5+2.8,14);stamp('REGENT: STILL HERE',540,1000,-.05,1.5+2.8,u,74,GRN)}
  tile('LUCK?',300,1470,(k-4.0)/.3,GOLD);tile('MISTAKE?',780,1470,(k-4.5)/.3,RD);
  X.restore();
 }};
function heroPhoto(k){cover('hero',0,0,1080,1920,.5,.5,1.0,'blur(22px) brightness(.32)');const z=lerp(1.0,1.06,cl(k));X.save();X.translate(540,930);X.scale(z,z);X.translate(-540,-930);cover('hero',0,600,1080,660,.5,.5,1.0,'contrast(1.1) saturate(1.05)');X.restore();X.strokeStyle='rgba(234,246,255,.5)';X.lineWidth=2;X.strokeRect(0,600,1080,660)}
function heroText(){const tg=X.createLinearGradient(0,0,0,620);tg.addColorStop(0,'rgba(4,6,16,.97)');tg.addColorStop(1,'rgba(4,6,16,0)');X.fillStyle=tg;X.fillRect(0,0,1080,620);
 X.save();X.shadowColor='#000';X.shadowBlur=24;txt('LOUVRE THIEVES LEFT THIS',540,250,'62px AN',CRE,'center');txt('DIAMOND',540,400,'150px AN',RD,'center');txt('FROM INDIA BEHIND',540,490,'62px AN',GOLD,'center');X.restore();
 X.fillStyle='rgba(4,6,16,.86)';X.fillRect(60,1292,960,46);X.font='500 24px JB';X.fillStyle='#ff6a5a';X.textAlign='left';X.fillText('● REAL PHOTO',80,1324);X.fillStyle=CRE;X.fillText('The Regent diamond, Louvre · photo 2023',290,1324);
 X.save();X.translate(540,1470);X.rotate(-.04);X.font='84px AN';const sw=X.measureText('140.64 CARATS').width+60;X.fillStyle='rgba(10,8,6,.6)';X.fillRect(-sw/2,-66,sw,112);X.strokeStyle=RED;X.lineWidth=7;X.strokeRect(-sw/2,-66,sw,112);X.fillStyle=RED;X.textAlign='center';X.fillText('140.64 CARATS',0,26);X.restore()}
let SC=[],TOTAL=40,SFX=[];let ENDK=6;
window.setT=(s,T)=>{SC=s;TOTAL=T;SFX=[];const e=SC[SC.length-1];ENDK=e[3]-e[1]+e[4]+.05;
 for(const sc of SC){const [id,s0,s1]=sc;const add=(dt,k)=>SFX.push([+(s0+dt).toFixed(3),k]);
  if(id!=='hook')add(0,'whoosh');
  ({hook:()=>{add(.02,'rise');add(1.3,'whoosh');add(1.4,'glitch');add(1.45,'thud');add(1.6,'tick');add(1.8,'tick');add(2.0,'pop');add(3.62,'stamp')},
    mine:()=>{add(.3,'tick');add(.5,'tick');add(.6,'beep');add(1.0,'pop');add(2.2,'thud');for(let i=0;i<8;i++)add(2.2+i*.2,'tick')},
    shoe:()=>{add(.1,'paper');add(1.6,'whoosh');add(1.7,'scrape');add(2.4,'pop');add(3.0,'thud');add(3.4,'whoosh')},
    regent:()=>{add(.05,'paper');add(.2,'type');add(.8,'type');add(1.1,'type');add(1.4,'marker');add(1.6,'type');add(2.4,'type');add(2.8,'marker');add(3.9,'stamp')},
    stolen:()=>{add(.1,'paper');add(1.7,'whoosh');add(1.75,'scrape');add(1.8,'tick');add(3.0,'pop');add(4.0,'stamp')},
    sword:()=>{add(.05,'paper');add(.2,'type');add(.5,'type');add(.9,'type');add(1.2,'marker');add(2.2,'whoosh');add(2.4,'scrape');add(3.3,'stamp')},
    end:()=>{add(.1,'paper');add(1.5,'whoosh');add(1.6,'alarm');for(let i=0;i<8;i++)add(1.8+i*.18,'pop');add(3.4,'beep');add(4.3,'stamp');add(5.5,'pop');add(6.0,'pop');add(ENDK,'whoosh');add(ENDK+.05,'glitch');add(ENDK+.15,'thud')}}[id]||(()=>{}))();
 }};
window.getSFX=()=>SFX;
let CRED=[];
window.frame=t=>{X.setTransform(1,0,0,1,0,0);X.filter='none';
 const sc=SC.find(s=>t>=s[1]&&t<s[2])||SC[SC.length-1];const id=sc[0],u=t-sc[1];
 const whipIn=id==='hook'?1:ease(u/.22);const dx=(1-whipIn)*700;
 X.save();X.translate(540+dx,960);const z=1.03+.02*Math.sin(t*.25)+.03*cl(u/6);X.scale(z,z);X.translate(-540,-960);
 X.drawImage(bg,-200-t*6,-200);vign(.55);
 (S[id]||(()=>{}))(u);
 X.restore();
 const bare=(id==='hook'&&u<1.42)||(id==='end'&&u>ENDK);
 if(dx>2){X.save();X.globalAlpha=Math.min(.5,dx/900);X.filter='blur(14px)';X.drawImage(C,-60,0);X.restore()}
 X.save();X.fillStyle='rgba(4,6,16,.82)';X.fillRect(0,40,1080,74);txt('CURRENT COVE FILES · #98',60,90,'30px AN',CRE);txt('THE REGENT DIAMOND',1020,90,'30px AN','#ff5a4a','right');X.restore();
 if(!bare)caption(sc,t);
 txt('@currentcove_',540,1868,'30px CP','rgba(234,246,255,.75)','center');
};
CRED=["Images via Wikimedia Commons: Regent diamond – mickaelschauli (CC BY-SA 2.0); Fort St. George – (CC BY-SA 2.0);","Hôtel du Garde-Meuble c.1855 – Rijksmuseum (CC0); Galerie d'Apollon – Nathanael Burton (CC BY-SA 2.0)","Sources: Wikipedia/Britannica (Regent Diamond); InStyle/AOL, Bloomberg (Louvre heist, Oct 2025)","Map schematic · document cards are summaries · AI narration"];
Promise.all([...['58px SER','60px SERI','30px CP','40px AN','40px TY','500 24px JB'].map(f=>document.fonts.load(f)),...Object.values(IMG).map(i=>i.decode().catch(()=>0))]).then(()=>{window.go=true});
