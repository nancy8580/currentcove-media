// ---------- 3D wireframe tank that can inflate
function boxV(x0,x1,y0,y1,z0,z1,tx0=x0,tx1=x1,tz0=z0,tz1=z1){return[[x0,y0,z0],[x1,y0,z0],[x1,y0,z1],[x0,y0,z1],[tx0,y1,tz0],[tx1,y1,tz0],[tx1,y1,tz1],[tx0,y1,tz1]]}
const FACES=[[0,1,2,3],[4,5,6,7],[0,1,5,4],[1,2,6,5],[2,3,7,6],[3,0,4,7]],EDG=[[0,1],[1,2],[2,3],[3,0],[4,5],[5,6],[6,7],[7,4],[0,4],[1,5],[2,6],[3,7]];
const HULL=boxV(-1.15,1.15,0,-.42,-.62,.62,-.9,.75,-.5,.5),TUR=boxV(-.42,.38,-.42,-.72,-.36,.36,-.34,.3,-.28,.28),BAR=boxV(.3,1.45,-.55,-.61,-.035,.035);
function tank3d(cx,cy,s,ry,inf,col=CHALK,rx=.32,a=1,num=''){X.save();X.globalAlpha*=a;const wob=1+.07*(1-inf)*Math.sin(inf*30);
 const T=p=>P3([p[0]*(1+.12*(1-inf))*wob,p[1]*Math.max(.04,inf),p[2]*(1+.1*(1-inf))],cx,cy,s,ry,rx);
 const parts=[HULL,TUR];if(inf>.6)parts.push(BAR.map(p=>[lerp(.3,p[0],cl((inf-.6)/.4)),p[1],p[2]]));
 parts.forEach(V=>{const P=V.map(T);X.fillStyle='rgba(10,16,8,.82)';FACES.forEach(f=>{X.beginPath();f.forEach((i,j)=>j?X.lineTo(P[i][0],P[i][1]):X.moveTo(P[i][0],P[i][1]));X.closePath();X.fill()});glow(()=>EDG.forEach(([i,j])=>poly([P[i],P[j]])),col,3)});
 // road wheels + track on both sides
 for(const z of[-.63,.63]){const tr=[];for(let i=0;i<=40;i++){const q=i/40*Math.PI*2;tr.push(T([Math.cos(q)*1.12,-.17+Math.sin(q)*.2,z]))}glow(()=>poly(tr,1),col,2.4,.8);
  for(let w=0;w<5;w++){const wx=-.8+w*.4,pts=[];for(let i=0;i<=16;i++){const q=i/16*Math.PI*2;pts.push(T([wx+Math.cos(q)*.13,-.14+Math.sin(q)*.13,z]))}glow(()=>poly(pts),col,2,.7)}}
 if(num&&inf>.8){const p=T([-.05,-.6,.37]);txt(num,p[0],p[1]+10,'34px AN',col,'center')}
 X.restore()}
function compressor(x,y,s,u,col=ORG){X.save();X.translate(x,y);X.scale(s,s);X.fillStyle='rgba(10,14,8,.9)';X.fillRect(-60,-50,120,70);glow(()=>{X.strokeRect(-60,-50,120,70);X.beginPath();X.arc(-30,30,14,0,7);X.stroke();X.beginPath();X.arc(30,30,14,0,7);X.stroke();X.beginPath();X.arc(0,-15,22,0,7);X.stroke();const a=u*14;poly([[0,-15],[Math.cos(a)*20,-15+Math.sin(a)*20]])},col,3);X.restore()}
function hose(x0,y0,x1,y1,u,col=ORG){X.save();X.setLineDash([12,10]);X.lineDashOffset=-u*80;glow(()=>{X.beginPath();X.moveTo(x0,y0);X.bezierCurveTo(x0+120,y0+140,x1-160,y1+120,x1,y1);X.stroke()},col,4);X.restore()}
function plane(x,y,s,col=RD){X.save();X.translate(x,y);X.scale(s,s);X.fillStyle='rgba(20,6,4,.9)';const P=[[0,-70],[10,-20],[90,0],[90,12],[10,8],[8,50],[30,62],[30,70],[0,64],[-30,70],[-30,62],[-8,50],[-10,8],[-90,12],[-90,0],[-10,-20]];
 X.beginPath();P.forEach((p,i)=>i?X.lineTo(p[1],p[0]):X.moveTo(p[1],p[0]));X.closePath();X.fill();glow(()=>{X.beginPath();P.forEach((p,i)=>i?X.lineTo(p[1],p[0]):X.moveTo(p[1],p[0]));X.closePath();X.stroke()},col,3);X.restore()}
function halftrack(x,y,s,u,col=CHALK){X.save();X.translate(x,y);X.scale(s,s);X.fillStyle='rgba(10,14,8,.92)';X.fillRect(-140,-70,280,70);X.fillRect(40,-110,90,40);
 glow(()=>{X.strokeRect(-140,-70,280,70);poly([[40,-70],[40,-110],[130,-110],[140,-70]]);X.beginPath();X.roundRect(-150,-4,180,36,18);X.stroke();for(let i=0;i<4;i++){X.beginPath();X.arc(-126+i*44,14,12,0,7);X.stroke()}X.beginPath();X.arc(110,14,24,0,7);X.stroke();
  // big speaker horn on the bed
  poly([[-110,-70],[-110,-130],[-40,-130],[-40,-70]]);poly([[-40,-130],[40,-190],[40,-10],[-40,-70]])},col,3.2);
 for(let i=0;i<5;i++){const k=((u*1.4+i*.2)%1);X.save();X.globalAlpha=1-k;X.strokeStyle=ORG;X.lineWidth=5;X.shadowColor=ORG;X.shadowBlur=14;X.beginPath();X.arc(40,-100,Math.max(.01,40+k*420),-.7,.7);X.stroke();X.restore()}
 X.restore()}
function wave(x,y,w,h,u,k,col=ORG){X.save();glow(()=>{X.beginPath();for(let i=0;i<=w*cl(k);i+=4){const yy=y+Math.sin(i*.05+u*12)*h*Math.sin(i*.013+u*3)*(.6+.4*Math.sin(i*.2));i?X.lineTo(x+i,yy):X.moveTo(x+i,yy)}X.stroke()},col,3);X.restore()}
// ---------- map of the lower Rhine
const BOX={type:'Feature',geometry:{type:'Polygon',coordinates:[[[5.3,50.9],[5.3,52.0],[7.9,52.0],[7.9,50.9],[5.3,50.9]]]}};
const proj=geoMercator().fitExtent([[40,470],[1040,1330]],BOX);const gpath=geoPath(proj,X);
const PL={WESEL:[6.62,51.66],RHEINBERG:[6.6,51.55],VIERSEN:[6.39,51.26],DUSSELDORF:[6.78,51.23],DUISBURG:[6.76,51.43],FAKE:[6.55,51.33]};
const RHINE=[[7.0,50.94],[6.88,51.1],[6.77,51.23],[6.73,51.33],[6.75,51.43],[6.68,51.52],[6.6,51.6],[6.6,51.67],[6.4,51.8],[6.15,51.86],[5.9,51.87],[5.5,51.88]];
const pp=n=>proj(PL[n]);
function map(u,a=1){X.save();X.globalAlpha*=a;X.fillStyle='rgba(8,12,6,.75)';X.fillRect(40,470,1000,860);X.save();X.beginPath();X.rect(40,470,1000,860);X.clip();
 X.beginPath();gpath(LANDF);X.fillStyle='rgba(168,192,112,.10)';X.fill();
 X.strokeStyle='rgba(238,244,230,.06)';X.lineWidth=1;for(let lo=5.4;lo<=7.9;lo+=.25)poly([proj([lo,50.8]),proj([lo,52.1])]);for(let la=50.9;la<=52.0;la+=.15)poly([proj([5.2,la]),proj([8,la])]);
 [NL_,BE_].forEach(f=>{X.beginPath();gpath(f);X.strokeStyle='rgba(238,244,230,.35)';X.lineWidth=2;X.setLineDash([6,8]);X.stroke();X.setLineDash([])});
 glow(()=>poly(RHINE.map(p=>proj(p))),'rgba(127,180,255,.95)',9);X.restore();
 X.strokeStyle='rgba(238,244,230,.4)';X.lineWidth=2;X.strokeRect(40,470,1000,860);const r=proj([6.95,51.02]);txt('RHINE',r[0]+20,r[1],'44px AN',BL);
 txt('GERMANY',proj([7.5,51.75])[0],proj([7.5,51.75])[1],'38px AN','rgba(255,140,120,.75)','center');txt('NETH.',proj([5.65,51.6])[0],proj([5.65,51.6])[1],'34px AN','rgba(238,244,230,.5)','center');
 txt('MAP SCHEMATIC · NOT TO SCALE',1020,1318,'500 18px JB','rgba(238,244,230,.45)','right');X.restore()}
function unitBox(x,y,k,lab,col,dashed=false,u=0){if(k<=0)return;X.save();X.translate(x,y);X.scale(back(k),back(k));X.fillStyle='rgba(8,10,4,.88)';X.fillRect(-56,-34,112,68);
 glow(()=>{if(dashed){X.setLineDash([10,8]);X.lineDashOffset=-u*30}X.strokeRect(-56,-34,112,68);X.setLineDash([]);poly([[-56,-34],[56,34]]);poly([[-56,34],[56,-34]])},col,3);txt(lab,0,72,'500 24px JB',col,'center');X.restore()}
function counter(v,x,y,col=CRE,size=120){txt(Math.round(v).toLocaleString('en-US'),x,y,`${size}px AN`,col,'center')}
const S={
 hook(u){
  if(u<1.42){const k=u/1.3;heroPhoto(k);heroText();
   bracket(470,900,lerp(1000,760,ease(k*1.5)),cl(u/.12)*(.75+.25*Math.sin(u*22)),RED,lerp(640,470,ease(k*1.5)));
   if(u>1.3){X.fillStyle=`rgba(255,255,255,${.85*(1-(u-1.3)/.12)})`;X.fillRect(0,0,1080,1920)}return}
  X.save();shake(u,1.42,18);pulses(u);label('EUROPE · 1944',60,330,GOLD,28);
  const k=u-1.42;compressor(170,1270,1.3,u);hose(250,1250,430,1090,u);
  tank3d(560,960,300,-.5+u*.25,ease(k/1.4),CHALK,.32,1,'700');
  if(k<1.5){X.save();X.globalAlpha=1-cl((k-1.1)/.4);txt('PSSSSHHH…',760,640,'54px AN',ORG,'center');X.restore()}
  flap('1944',540,560,1.42,u,110,SN);
  if(k>1.5)stamp('MADE OF RUBBER',540,1330,-.05,1.42+1.5,u,86,RED);X.restore();
 },
 name(u){X.save();pulses(u,.6);label('CAMP FORREST, TENNESSEE · 1944',60,330,GOLD,26);
  card(540,920,940,860,-.012,enter(0,u),(w,h)=>{docHead(w,'23RD HEADQUARTERS SPECIAL TROOPS','Summary of public record · not an original document');
   typed('ACTIVATED:  20 Jan 1944',46,230,'38px CP',(u-.2)/.35,INK);
   typed('STRENGTH:   ~1,100 men',46,300,'38px CP',(u-.6)/.35,'#7a1010');hl(40,262,520,54,(u-1.0)/.3,'rgba(255,90,70,.35)');
   typed('RECRUITED:  artists',46,390,'38px CP',(u-1.1)/.3,INK);typed('            designers',46,440,'38px CP',(u-1.35)/.3,INK);typed('            sound engineers',46,490,'38px CP',(u-1.6)/.3,INK);
   typed('MISSION:    fool the enemy',46,580,'38px CP',(u-2.0)/.35,INK);
   typed('STATUS:     TOP SECRET',46,690,'42px CP',(u-2.5)/.35,'#7a1010');hl(40,650,560,58,(u-2.9)/.3,'rgba(255,200,60,.5)')},'#ebe6d2');
  if(u>3.6){shake(u,3.6,14);stamp('THE GHOST ARMY',540,1440,-.05,3.6,u,100,RED)}X.restore();
 },
 rubber(u){X.save();
  if(u<1.9){photo('sherman',540,900,900,700,-.02,u,0,1.7,'M4 Sherman tank, Imperial War Museum','The real thing · the Ghost Army faked these in rubber',.5,.5,1.0,'contrast(1.08)');label('THE REAL TANK',60,330,GOLD,28);X.restore();return}
  const k=u-1.9;pulses(u,.6);label('ONE NIGHT · ONE FIELD',60,330,GOLD,28);
  // field horizon + row of tanks inflating one by one
  X.strokeStyle='rgba(168,192,112,.4)';X.lineWidth=2;poly([[0,1180],[1080,1180]]);for(let i=0;i<8;i++)poly([[540+(i-3.5)*60,1180],[540+(i-3.5)*360,1500]]);
  [[230,1060,150],[540,1010,150],[850,1060,150],[380,1250,190],[720,1250,190]].forEach(([x,y,s],i)=>tank3d(x,y,s,-.6,ease((k-.1-i*.35)/.9),i%2?CHALK:OL,.3));
  compressor(110,1440,1,u);hose(170,1420,330,1300,u);
  // spy plane passes overhead with a view cone
  const f=cl((k-1.6)/2.2);if(f>0&&f<1){const px=lerp(-120,1200,f);X.save();X.fillStyle='rgba(255,74,58,.10)';X.beginPath();X.moveTo(px,560);X.lineTo(px-260,1300);X.lineTo(px+260,1300);X.closePath();X.fill();X.restore();plane(px,560,1.3);txt('ENEMY RECON',px,470,'500 24px JB',RD,'center')}
  if(k>2.6){X.save();X.globalAlpha=cl((k-2.6)/.2);bigbox('ARMOURED UNIT SPOTTED',140,1640-200,GOLD,62);X.restore()}
  if(k>3.6){shake(u,1.9+3.6,14);stamp("DOESN'T EXIST",540,800,-.05,1.9+3.6,u,96,RED)}X.restore();
 },
 sound(u){X.save();pulses(u,.6);label('SONIC DECEPTION',60,330,GOLD,28);
  // terrain contour lines
  X.strokeStyle='rgba(168,192,112,.25)';X.lineWidth=2;for(let r=0;r<6;r++){X.beginPath();for(let x=0;x<=1080;x+=12){const y=1120+r*40+18*Math.sin(x*.01+r)+8*Math.sin(x*.03-r);x?X.lineTo(x,y):X.moveTo(x,y)}X.stroke()}
  halftrack(lerp(-200,300,ease(u/.6)),1080,1.25,u);
  X.save();X.globalAlpha=cl((u-.5)/.3);X.fillStyle='rgba(8,10,4,.9)';X.fillRect(560,470,460,250);glow(()=>X.strokeRect(560,470,460,250),ORG,3);txt('PLAYING:',590,520,'500 22px JB',ORG);
  typed('TANK ENGINES',590,570,'500 30px JB',(u-.7)/.3,CRE);typed('TROOPS SHOUTING',590,615,'500 30px JB',(u-1.0)/.3,CRE);typed('BRIDGE BUILDING',590,660,'500 30px JB',(u-1.3)/.3,CRE);wave(590,700,400,16,u,(u-.6)/.6);X.restore();
  if(u>1.6){X.save();X.globalAlpha=cl((u-1.6)/.2);bigbox('500-LB SPEAKERS',120,860,GOLD,62);X.restore()}
  X.fillStyle='rgba(8,10,4,.92)';X.fillRect(160,1360,760,180);glow(()=>X.strokeRect(160,1360,760,180),ORG,3);counter(lerp(0,15,eio((u-1.8)/2)),470,1500,CRE,130);txt('MILES',620,1495,'70px AN',ORG);
  X.restore();
 },
 viersen(u){X.save();pulses(u,.6);label('OPERATION VIERSEN · MARCH 1945',60,330,GOLD,26);map(u);
  const v=pp('VIERSEN'),fk=pp('FAKE');town(v[0],v[1],'VIERSEN',CRE,0,-22,'right');
  unitBox(fk[0]-80,fk[1]-40,(u-.4)/.35,'30TH DIV',GRN,true,u);unitBox(fk[0]+60,fk[1]+120,(u-.8)/.35,'79TH DIV',GRN,true,u);
  if(u>.6){[[fk[0]-80,fk[1]-40],[fk[0]+60,fk[1]+120]].forEach(([x,y],i)=>ping(x,y,(u*.8+i*.3)%1,GRN))}
  if(u>1.4){X.save();X.globalAlpha=cl((u-1.4)/.3);X.fillStyle='rgba(8,10,4,.92)';X.fillRect(140,1360,800,170);glow(()=>X.strokeRect(140,1360,800,170),GRN,3);
   counter(lerp(0,40000,eio((u-1.4)/1.8)),430,1490,CRE,110);txt('SIMULATED',620,1440,'500 26px JB',GRN);txt('TROOPS',620,1485,'500 26px JB',GRN);X.restore()}
  if(u>3.4){shake(u,3.4,14);stamp('ALL FAKE',540,640,-.05,3.4,u,100,RED)}X.restore();
 },
 rhine(u){X.save();
  if(u<1.7){photo('rhine',540,900,900,700,.02,u,0,1.5,'US Army bridge over the Rhine, Wesel','Photo April 1945 · weeks after the crossing',.5,.5,1.0,'contrast(1.1) sepia(.15)');label('THE RHINE · 1945',60,330,GOLD,28);X.restore();return}
  const k=u-1.7;pulses(u,.6);label('24 MARCH 1945',60,330,GOLD,28);map(u,.95);
  const fk=pp('FAKE'),rb=pp('RHEINBERG');unitBox(fk[0]-80,fk[1]-40,1,'FAKE',GRN,true,u);
  // German reserves pulled south towards the fakes
  arrow([[980,820],[880,900],[fk[0]+150,fk[1]-10]],(k-.1)/.9,RD,9);arrow([[1000,1020],[900,1010],[fk[0]+170,fk[1]+60]],(k-.3)/.9,RD,9);
  // the real crossing to the north
  arrow([[rb[0]-300,rb[1]-60],[rb[0]-140,rb[1]-30],[rb[0]+120,rb[1]-20]],(k-1.0)/.9,GRN,12);arrow([[rb[0]-300,rb[1]+50],[rb[0]-140,rb[1]+40],[rb[0]+120,rb[1]+50]],(k-1.2)/.9,GRN,12);
  if(k>1.6){X.save();X.globalAlpha=cl((k-1.6)/.2);bigbox('REAL 9TH ARMY CROSSES',120,1450,GRN,62);X.restore()}
  if(k>.9&&k<1.6){X.save();X.globalAlpha=cl((k-.9)/.2);bigbox('THEY TOOK THE BAIT',150,1450,RD,66);X.restore()}
  X.restore();
 },
 end(u){
  if(u>=ENDK){const k=(u-ENDK)/1.5;heroPhoto(1+k*.3);heroText();
   if(u<ENDK+.15){X.fillStyle=`rgba(255,255,255,${.8*(1-(u-ENDK)/.15)})`;X.fillRect(0,0,1080,1920)}
   bracket(470,900,760,.85,RED,470);
   X.fillStyle='rgba(10,12,6,.82)';X.fillRect(150,1540,780,64);txt('Follow @currentcove_ for File #98',540,1585,'38px CP',CRE,'center');X.fillStyle='rgba(10,12,6,.92)';X.fillRect(20,1622,1040,196);
   X.font='500 16px JB';X.fillStyle='rgba(238,244,230,.92)';X.textAlign='center';CRED.forEach((s,i)=>X.fillText(s,540,1652+i*32));return}
  X.save();pulses(u);label('AFTER THE WAR',60,330,GOLD,28);
  tank3d(540,820,230,u*.5,1,CHALK,.3);
  X.fillStyle='rgba(8,10,4,.92)';X.fillRect(120,1000,840,190);glow(()=>X.strokeRect(120,1000,840,190),GRN,3);txt('UP TO',220,1060,'500 26px JB',GRN,'center');counter(lerp(0,30000,eio(u/2)),540,1150,CRE,120);txt('LIVES SAVED*',880,1180,'500 22px JB',GRN,'right');
  txt('*military estimates: 15,000–30,000',540,1230,'500 22px JB','rgba(238,244,230,.6)','center');
  if(u>2.0)flap('1996',540,640,2.0,u,100,SN);if(u>2.9){shake(u,2.9,14);stamp('DECLASSIFIED',540,1330,-.05,2.9,u,90,RED)}
  tile('GENIUS?',300,1460,(u-4.6)/.3,GOLD);tile('LUCK?',780,1460,(u-5.2)/.3,RD);
  X.restore();
 }};
function heroPhoto(k){cover('hero',0,0,1080,1920,.5,.5,1.0,'blur(22px) brightness(.32)');const z=lerp(1.0,1.06,cl(k));X.save();X.translate(540,900);X.scale(z,z);X.translate(-540,-900);cover('hero',0,580,1080,700,.42,.68,1.35,'contrast(1.1) saturate(1.05)');X.restore();X.strokeStyle='rgba(238,244,230,.5)';X.lineWidth=2;X.strokeRect(0,580,1080,700)}
function heroText(){const tg=X.createLinearGradient(0,0,0,620);tg.addColorStop(0,'rgba(8,10,6,.97)');tg.addColorStop(1,'rgba(8,10,6,0)');X.fillStyle=tg;X.fillRect(0,0,1080,620);
 X.save();X.shadowColor='#000';X.shadowBlur=24;txt('1944: AMERICA WENT TO WAR WITH',540,250,'58px AN',CRE,'center');txt('RUBBER TANKS',540,400,'140px AN',RD,'center');txt('AND FOOLED THE GERMANS',540,485,'58px AN',GOLD,'center');X.restore();
 X.fillStyle='rgba(8,10,6,.86)';X.fillRect(60,1312,960,46);X.font='500 24px JB';X.fillStyle='#ff6a5a';X.textAlign='left';X.fillText('● REAL PHOTO',80,1344);X.fillStyle=CRE;X.fillText('Ghost Army dummy tank replica · photo 2025',290,1344)}
let SC=[],TOTAL=40,SFX=[];let ENDK=6;
window.setT=(s,T)=>{SC=s;TOTAL=T;SFX=[];const e=SC[SC.length-1];ENDK=e[3]-e[1]+e[4]+.05;
 for(const sc of SC){const [id,s0,s1]=sc;const add=(dt,k)=>SFX.push([+(s0+dt).toFixed(3),k]);
  if(id!=='hook')add(0,'whoosh');
  ({hook:()=>{add(.02,'rise');add(1.3,'whoosh');add(1.4,'glitch');add(1.45,'thud');add(1.5,'scrape');add(1.6,'tick');add(1.8,'tick');add(2.92,'stamp')},
    name:()=>{add(.05,'paper');add(.2,'type');add(1.1,'type');add(2.0,'type');add(2.5,'type');add(2.9,'marker');add(3.6,'stamp')},
    rubber:()=>{add(.1,'paper');add(1.9,'whoosh');add(2.0,'scrape');for(let i=0;i<5;i++)add(2.0+i*.35,'pop');add(3.6,'jet');add(4.5,'beep');add(5.5,'stamp')},
    sound:()=>{add(.1,'horn');add(.7,'type');add(1.3,'type');add(1.6,'pop');for(let i=0;i<10;i++)add(1.8+i*.2,'tick');add(3.9,'boom')},
    viersen:()=>{add(.4,'pop');add(.8,'pop');add(1.4,'beep');for(let i=0;i<9;i++)add(1.4+i*.2,'tick');add(3.4,'stamp')},
    rhine:()=>{add(.1,'paper');add(1.7,'whoosh');add(1.8,'scrape');add(2.6,'alarm');add(2.7,'pop');add(3.3,'boom')},
    end:()=>{add(.2,'rise');for(let i=0;i<8;i++)add(.2+i*.22,'tick');add(2.0,'tick');add(2.9,'stamp');add(4.6,'pop');add(5.2,'pop');add(ENDK,'whoosh');add(ENDK+.05,'glitch');add(ENDK+.15,'thud')}}[id]||(()=>{}))();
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
 X.save();X.fillStyle='rgba(8,10,6,.82)';X.fillRect(0,40,1080,74);txt('CURRENT COVE FILES · #97',60,90,'30px AN',CRE);txt('THE GHOST ARMY',1020,90,'30px AN','#ff5a4a','right');X.restore();
 if(!bare)caption(sc,t);
 txt('@currentcove_',540,1868,'30px CP','rgba(238,244,230,.75)','center');
};
CRED=CREDTXT;
Promise.all([...['58px SER','60px SERI','30px CP','40px AN','40px TY','500 24px JB'].map(f=>document.fonts.load(f)),...Object.values(IMG).map(i=>i.decode().catch(()=>0))]).then(()=>{window.go=true});
