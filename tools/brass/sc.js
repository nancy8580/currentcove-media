// ---------- map
const BOX={type:'Feature',geometry:{type:'Polygon',coordinates:[[[65.5,22],[65.5,33.5],[79.5,33.5],[79.5,22],[65.5,22]]]}};
const proj=geoMercator().fitExtent([[40,470],[1040,1330]],BOX);const gpath=geoPath(proj,X);
const PL={JAIPUR:[75.82,26.91],DELHI:[77.21,28.61],KARACHI:[67.01,24.86],LAHORE:[74.35,31.55],BIKANER:[73.31,28.02],JAISALMER:[70.91,26.91],BARMER:[71.39,25.75],SURATGARH:[73.9,29.32],MULTAN:[71.47,30.2],HYDERABAD:[68.37,25.4]};
const pp=n=>proj(PL[n]);
function map(u,a=1){X.save();X.globalAlpha*=a;X.fillStyle='rgba(14,14,6,.7)';X.fillRect(40,470,1000,860);
 X.save();X.beginPath();X.rect(40,470,1000,860);X.clip();
 X.beginPath();gpath(LANDF);X.fillStyle='rgba(227,194,122,.10)';X.fill();
 X.beginPath();gpath(PK_);X.fillStyle='rgba(255,90,70,.10)';X.fill();X.beginPath();gpath(IN_);X.fillStyle='rgba(127,224,138,.08)';X.fill();
 X.beginPath();gpath(LANDF);X.strokeStyle='rgba(227,194,122,.55)';X.lineWidth=2;X.stroke();
 X.strokeStyle='rgba(227,194,122,.07)';X.lineWidth=1;for(let lo=64;lo<=80;lo+=2){poly([proj([lo,21]),proj([lo,34])])}for(let la=21;la<=34;la+=2){poly([proj([64,la]),proj([80,la])])}
 // border, dashed and glowing
 X.save();X.setLineDash([14,10]);X.lineDashOffset=-u*30;X.beginPath();gpath(PK_);X.strokeStyle='rgba(255,90,70,.95)';X.lineWidth=3.5;X.shadowColor=RD;X.shadowBlur=12;X.stroke();X.restore();
 X.restore();X.strokeStyle='rgba(227,194,122,.45)';X.lineWidth=2;X.strokeRect(40,470,1000,860);
 txt('PAKISTAN',proj([69.2,29.6])[0],proj([69.2,29.6])[1],'40px AN','rgba(255,140,120,.8)','center');txt('INDIA',proj([77.8,24.2])[0],proj([77.8,24.2])[1],'40px AN','rgba(150,230,150,.75)','center');
 txt('MAP SCHEMATIC · NOT TO SCALE',1020,1318,'500 18px JB','rgba(251,243,223,.45)','right');X.restore()}
// line-art tank (side view)
function tank(x,y,s,u,col=GRN,flip=1,a=1){X.save();X.globalAlpha*=a;X.translate(x,y);X.scale(s*flip,s);
 X.fillStyle='rgba(8,10,4,.9)';X.beginPath();X.roundRect(-60,-6,120,26,13);X.fill();X.fillRect(-46,-26,92,20);X.beginPath();X.ellipse(-4,-34,30,12,0,0,7);X.fill();
 glow(()=>{X.beginPath();X.roundRect(-60,-6,120,26,13);X.stroke();poly([[-50,-6],[-46,-26],[46,-26],[54,-6]]);X.beginPath();X.ellipse(-4,-32,30,12,0,Math.PI,2*Math.PI);X.stroke();poly([[24,-34],[96,-38]]);
  for(let i=0;i<5;i++){X.beginPath();X.arc(-44+i*22,7,7,0,7);X.stroke()}
  const o=(u*60)%11;for(let i=0;i<11;i++){const xx=-56+((i*11+o)%112);poly([[xx,20],[xx+4,20]])}},col,2.6);X.restore()}
function unit(x,y,k,lab,col){if(k<=0)return;X.save();X.translate(x,y);X.scale(back(k),back(k));X.fillStyle='rgba(8,10,4,.9)';X.fillRect(-46,-30,92,60);glow(()=>{X.strokeRect(-46,-30,92,60);X.beginPath();X.ellipse(0,0,30,14,0,0,7);X.stroke();poly([[-14,-38],[-14,-30]]);poly([[14,-38],[14,-30]])},col,3);txt(lab,0,60,'500 22px JB',col,'center');X.restore()}
function counter(v,x,y,col=CRE,size=120){txt(Math.round(v).toLocaleString('en-IN'),x,y,`${size}px AN`,col,'center')}
// 3D wireframe cricket ball + stumps
function ball(cx,cy,r,spin,col=RD){X.save();X.fillStyle='rgba(60,6,4,.85)';X.beginPath();X.arc(cx,cy,Math.max(.01,r),0,7);X.fill();
 glow(()=>{X.beginPath();X.arc(cx,cy,Math.max(.01,r),0,7);X.stroke();for(const off of [-.08,.08]){const pts=[];for(let i=0;i<=60;i++){const q=i/60*Math.PI*2;const p=P3([Math.cos(q)*(1-Math.abs(off)),Math.sin(q)*(1-Math.abs(off)),off],cx,cy,r*.98,spin,.6);if(p[2]<.2)pts.push(p)}poly(pts)}
  for(let i=0;i<24;i++){const q=i/24*Math.PI*2;const p=P3([Math.cos(q),Math.sin(q),0],cx,cy,r,spin,.6);if(p[2]<0){poly([[p[0]-6,p[1]-4],[p[0]+6,p[1]+4]])}}},col,3);X.restore()}
function stumps(cx,cy,s,k,col=CRE,fly=0){X.save();X.translate(cx,cy);X.scale(s,s);glow(()=>{[-40,0,40].forEach((x,i)=>{X.save();X.translate(x,0);X.rotate(fly*(i-1)*.35);poly([[0,0],[0,-260*cl(k)]]);X.restore()});
 if(k>=1){X.save();X.translate(-20,-268-fly*120);X.rotate(fly*2);poly([[-18,0],[18,0]]);X.restore();X.save();X.translate(20,-268-fly*90);X.rotate(-fly*2.4);poly([[-18,0],[18,0]]);X.restore()}},col,6);X.restore()}
function nuke(x,y,u,k){if(k<=0)return;X.save();X.translate(x,y);X.scale(back(k),back(k));const on=Math.sin(u*14)>0;X.fillStyle='rgba(14,10,4,.92)';X.beginPath();X.arc(0,0,110,0,7);X.fill();
 glow(()=>{X.beginPath();X.arc(0,0,110,0,7);X.stroke();X.beginPath();X.arc(0,0,18,0,7);X.stroke();for(let i=0;i<3;i++){const a=i*2*Math.PI/3-Math.PI/2;X.beginPath();X.arc(0,0,92,a-.5,a+.5);X.arc(0,0,28,a+.5,a-.5,true);X.closePath();X.stroke()}},on?GOLD:'rgba(255,211,106,.4)',4);X.restore()}
const S={
 hook(u){
  if(u<1.42){const k=u/1.3;heroPhoto(k);heroText();
   bracket(470,880,lerp(900,380,ease(k*1.5)),cl(u/.12)*(.75+.25*Math.sin(u*22)),RED,lerp(560,320,ease(k*1.5)));
   if(u>1.3){X.fillStyle=`rgba(255,255,255,${.85*(1-(u-1.3)/.12)})`;X.fillRect(0,0,1080,1920)}return}
  X.save();shake(u,1.42,18);pulses(u);label('INDIA · PAKISTAN · 1987',60,330,GOLD,28);
  const k=u-1.42;tank(300,980,2.4,u,GRN,1,cl(k*4));tank(780,980,2.4,u,RD,-1,cl(k*4));
  txt('VS',540,1000,'110px AN',CRE,'center');
  if(k>1.3){X.save();X.globalAlpha=cl((k-1.3)/.2);ball(540,700,lerp(10,95,back((k-1.3)/.5)),u*3);X.restore()}
  if(k>1.9)stamp('STOPPED BY CRICKET',540,1300,-.05,1.42+1.9,u,84,RED);
  if(k<1.2)flap('1987',540,640,1.42,u,120,SN);X.restore();
 },
 name(u){X.save();pulses(u,.6);label('ARMY HQ · NEW DELHI · NOV 1986',60,330,GOLD,26);
  card(540,930,940,860,-.012,enter(0,u),(w,h)=>{docHead(w,'EXERCISE: BRASSTACKS','Summary of public record · not an original document');
   typed('BEGAN:      18 Nov 1986',46,230,'38px CP',(u-.25)/.35,INK);
   typed('PLANNED BY: Army Chief',46,300,'38px CP',(u-.7)/.35,INK);
   typed('TROOPS:     ~500,000',46,390,'38px CP',(u-1.15)/.35,'#7a1010');hl(40,352,560,54,(u-1.6)/.3,'rgba(255,90,70,.35)');
   typed('           (half the Army)',46,440,'32px CP',(u-1.6)/.3,'#6f6253');
   typed('AREA:       Rajasthan desert',46,530,'38px CP',(u-2.0)/.35,INK);
   typed('"Biggest land exercise',46,640,'40px CP',(u-2.5)/.35,'#7a1010');typed(' since World War II"',46,692,'40px CP',(u-2.8)/.35,'#7a1010');hl(40,600,620,108,(u-3.2)/.3,'rgba(255,200,60,.5)')},'#efe4c8');
  if(u>3.7){shake(u,3.7,14);stamp('BRASSTACKS',540,1430,-.05,3.7,u,104,RED)}X.restore();
 },
 roll(u){X.save();
  if(u<1.8){photo('dunes',540,900,900,660,-.02,u,0,1.6,'Thar Desert, Rajasthan','Photo 2016 · the ground where the armies massed',.5,.5,1.0,'contrast(1.08) saturate(1.05)');label('THE THAR DESERT',60,330,GOLD,28);X.restore();return}
  const k=u-1.8;pulses(u,.6);label('RAJASTHAN · WINTER 1986–87',60,330,GOLD,28);map(u);
  // tank columns stream west from Delhi/Jaipur towards the border
  const tgt=[pp('SURATGARH'),pp('BIKANER'),pp('JAISALMER'),pp('BARMER')];const src=pp('JAIPUR');town(src[0],src[1],'JAIPUR',CRE,1,22);
  tgt.forEach((p,i)=>{for(let j=0;j<4;j++){const f=cl((k-.1-i*.15-j*.22)/1.4);if(f<=0)continue;const x=lerp(src[0]+40,p[0]+30+j*26,ease(f)),y=lerp(src[1],p[1]+(j%2)*26,ease(f));tank(x,y,.44,u+j,GRN,-1)}});
  // 100-mile band
  if(k>1.6){const kk=cl((k-1.6)/.5);X.save();X.globalAlpha=kk;const a=pp('JAISALMER');X.strokeStyle=GOLD;X.lineWidth=3;X.setLineDash([10,8]);poly([[a[0]+20,a[1]+30],[a[0]-110,a[1]+30]]);X.setLineDash([]);label('< 100 MILES TO PAKISTAN',90,1290,GOLD,26);X.restore()}
  X.fillStyle='rgba(8,10,4,.92)';X.fillRect(120,1360,840,170);glow(()=>X.strokeRect(120,1360,840,170),GRN,3);counter(lerp(0,500000,eio(k/2.6)),540,1490,CRE,120);txt('TROOPS',900,1520,'500 24px JB',GRN,'right');
  X.restore();
 },
 react(u){X.save();pulses(u,.6);label('ISLAMABAD READS IT AS…',60,330,GOLD,28);map(u,.95);
  const lh=pp('LAHORE'),ml=pp('MULTAN'),kr=pp('KARACHI');town(lh[0],lh[1],'LAHORE',RD,0,-20,'right');town(kr[0],kr[1],'KARACHI',RD,0,20);
  arrow([[ml[0]-120,ml[1]-60],[ml[0]-20,ml[1]],[ml[0]+90,ml[1]+40]],(u-.2)/.8,RD,10);
  arrow([[kr[0]+20,kr[1]-120],[kr[0]+120,kr[1]-180],[kr[0]+250,kr[1]-210]],(u-.6)/.8,RD,10);
  arrow([[lh[0]-160,lh[1]-40],[lh[0]-60,lh[1]+20],[lh[0]+20,lh[1]+70]],(u-1.0)/.8,RD,10);
  unit(ml[0]-140,ml[1]-140,(u-.5)/.3,'ARMOUR',RD);unit(kr[0]+80,kr[1]-300,(u-.9)/.3,'V CORPS',RD);
  // jets streak
  for(let i=0;i<3;i++){const f=cl((u-1.3-i*.15)/1.2);if(f<=0||f>=1)continue;const x=lerp(80,900,f),y=lerp(560,700,f)+i*40;glow(()=>{poly([[x,y],[x-40,y-8],[x-30,y],[x-40,y+8],[x,y]],1);poly([[x-40,y],[x-200,y-20]])},'rgba(255,140,120,.9)',3)}
  if(u>2.6){shake(u,2.6,16);stamp('INVASION?',540,1440,-.05,2.6,u,110,RED)}X.restore();
 },
 range(u){X.save();pulses(u,.6);label('JANUARY 1987 · THE BORDER',60,330,GOLD,28);
  // two lines of tanks facing each other across a dashed border
  X.save();X.setLineDash([18,12]);X.lineDashOffset=-u*40;X.strokeStyle=RD;X.lineWidth=4;X.shadowColor=RD;X.shadowBlur=14;poly([[540,480],[540,1300]]);X.restore();
  for(let i=0;i<5;i++){const y=560+i*165;const kk=ease((u-i*.1)/.6);tank(lerp(-150,330,kk),y,.9,u+i,GRN,1);tank(lerp(1230,750,kk),y,.9,u+i,RD,-1)}
  if(u>1.0){const k=cl((u-1.0)/.4);[[430,725],[650,890],[430,1055]].forEach(([x,y],i)=>{const r=lerp(120,46,ease(k))+Math.sin(u*8+i)*4;X.save();X.globalAlpha=k;X.strokeStyle=GOLD;X.lineWidth=3;X.beginPath();X.arc(x,y,Math.max(.01,r),0,7);X.stroke();poly([[x-r-16,y],[x-r+12,y]]);poly([[x+r-12,y],[x+r+16,y]]);poly([[x,y-r-16],[x,y-r+12]]);poly([[x,y+r-12],[x,y+r+16]]);X.restore()})}
  if(u>1.4&&u<3.3){X.save();X.globalAlpha=cl((u-1.4)/.2);bigbox('WITHIN FIRING RANGE',150,1430,GOLD,66);X.restore()}
  if(u>3.3){const k=u-3.3;X.fillStyle=`rgba(40,6,4,${.75*cl(k/.2)})`;X.fillRect(0,0,1080,1920);nuke(540,900,u,(k)/.35);
   if(Math.sin(u*14)>0){X.fillStyle='rgba(255,40,30,.10)';X.fillRect(0,0,1080,1920)}
   if(k>.6)stamp('NUCLEAR SITES: HIGH ALERT',540,1180,-.04,3.3+.6,u,64,RED);label('PAKISTAN · JAN 1987 · PER WIKIPEDIA',220,1340,GOLD,24)}
  X.restore();
 },
 jaipur(u){X.save();
  if(u<1.9){photo('stad',540,880,900,620,.02,u,0,1.7,'Sawai Mansingh Stadium, Jaipur','Photo 2013 · venue of the 3rd Test, Feb 1987',0,.3,1.8,'contrast(1.08)');label('JAIPUR · 21 FEB 1987',60,330,GOLD,28);X.restore();return}
  const k=u-1.9;pulses(u,.5);label('3RD TEST · INDIA vs PAKISTAN',60,330,GOLD,28);
  flap('21.02.1987',540,620,1.9,u,110,SN);
  stumps(540,1180,1.3,(k)/.4,CRE,0);
  const f=cl((k-.4)/.9);ball(lerp(1000,600,f),lerp(560,1000,f)+Math.sin(f*Math.PI)*-120,lerp(30,60,f),u*6);
  X.save();X.globalAlpha=cl((k-.4)/.3);txt('A PRESIDENT IN THE STANDS',540,1300,'54px AN',GOLD,'center');X.restore();
  if(k>2.4){shake(u,1.9+2.4,16);stamp('CRICKET DIPLOMACY',540,1440,-.05,1.9+2.4,u,92,RED)}X.restore();
 },
 end(u){
  if(u>=ENDK){const k=(u-ENDK)/1.5;heroPhoto(1+k*.3);heroText();
   if(u<ENDK+.15){X.fillStyle=`rgba(255,255,255,${.8*(1-(u-ENDK)/.15)})`;X.fillRect(0,0,1080,1920)}
   bracket(470,880,380,.85,RED,320);
   X.fillStyle='rgba(12,12,5,.82)';X.fillRect(150,1540,780,64);txt('Follow @currentcove_ for File #97',540,1585,'38px CP',CRE,'center');X.fillStyle='rgba(12,12,5,.92)';X.fillRect(20,1622,1040,196);
   X.font='500 16px JB';X.fillStyle='rgba(251,243,223,.92)';X.textAlign='center';CRED.forEach((s,i)=>X.fillText(s,540,1652+i*32));return}
  X.save();pulses(u);label('MARCH 1987 · STAND-DOWN',60,330,GOLD,28);map(u,.9);
  // tanks reverse back east, Pakistani units back west
  const j=pp('JAIPUR');[pp('BIKANER'),pp('JAISALMER'),pp('BARMER')].forEach((p,i)=>{const f=ease((u-.1-i*.15)/2);tank(lerp(p[0],j[0]-20,f),lerp(p[1],j[1],f)+i*10,.44,u+i,GRN,1)});
  const ml=pp('MULTAN');arrow([[ml[0]+60,ml[1]+40],[ml[0]-40,ml[1]-10],[ml[0]-150,ml[1]-70]],(u-.3)/.9,RD,8);
  if(u>1.2){X.save();X.globalAlpha=cl((u-1.2)/.3);bigbox('TROOPS PULL BACK',220,1440,GRN,70);X.restore()}
  tile('DRILL?',300,640,(u-3.2)/.3,GOLD);tile('NEAR-WAR?',780,640,(u-3.7)/.3,RD);
  X.restore();
 }};
function heroPhoto(k){cover('hero',0,0,1080,1920,.5,.5,1.0,'blur(22px) brightness(.32)');const z=lerp(1.0,1.06,cl(k));X.save();X.translate(540,880);X.scale(z,z);X.translate(-540,-880);cover('hero',0,560,1080,700,.7,.62,1.3,'contrast(1.1) saturate(1.05)');X.restore();X.strokeStyle='rgba(227,194,122,.5)';X.lineWidth=2;X.strokeRect(0,560,1080,700)}
function heroText(){const tg=X.createLinearGradient(0,0,0,600);tg.addColorStop(0,'rgba(12,12,5,.97)');tg.addColorStop(1,'rgba(12,12,5,0)');X.fillStyle=tg;X.fillRect(0,0,1080,600);
 X.save();X.shadowColor='#000';X.shadowBlur=24;txt('1987: INDIA & PAKISTAN WERE',540,250,'60px AN',CRE,'center');txt('ONE STEP FROM WAR',540,400,'124px AN',RD,'center');txt('A CRICKET MATCH STOPPED IT',540,480,'56px AN',GOLD,'center');X.restore();
 X.fillStyle='rgba(12,12,5,.86)';X.fillRect(60,1292,960,46);X.font='500 24px JB';X.fillStyle='#ff6a5a';X.textAlign='left';X.fillText('● REAL PHOTO',80,1324);X.fillStyle=CRE;X.fillText('Indian Army T-72 tank · photo 2008',290,1324)}
let SC=[],TOTAL=40,SFX=[];let ENDK=6;
window.setT=(s,T)=>{SC=s;TOTAL=T;SFX=[];const e=SC[SC.length-1];ENDK=e[3]-e[1]+e[4]+.05;
 for(const sc of SC){const [id,s0,s1]=sc;const add=(dt,k)=>SFX.push([+(s0+dt).toFixed(3),k]);
  if(id!=='hook')add(0,'whoosh');
  ({hook:()=>{add(.02,'rise');add(1.3,'whoosh');add(1.4,'glitch');add(1.45,'thud');add(1.6,'tick');add(1.8,'tick');add(2.72,'pop');add(3.32,'stamp')},
    name:()=>{add(.05,'paper');add(.3,'type');add(1.2,'type');add(2.0,'type');add(2.5,'type');add(3.2,'marker');add(3.7,'stamp')},
    roll:()=>{add(.1,'paper');add(1.8,'whoosh');add(2.0,'scrape');for(let i=0;i<8;i++)add(2.0+i*.3,'tick');add(3.4,'pop')},
    react:()=>{add(.2,'whoosh');add(.5,'pop');add(.9,'pop');add(1.3,'jet');add(2.6,'stamp')},
    range:()=>{add(.1,'scrape');add(1.0,'beep');add(1.2,'beep');add(1.4,'pop');add(3.3,'alarm');add(3.9,'stamp')},
    jaipur:()=>{add(.1,'paper');add(1.9,'whoosh');add(1.95,'tick');add(2.1,'tick');add(2.3,'pop');add(3.1,'gavel');add(4.3,'stamp')},
    end:()=>{add(.2,'scrape');add(1.2,'pop');add(3.2,'pop');add(3.7,'pop');add(ENDK,'whoosh');add(ENDK+.05,'glitch');add(ENDK+.15,'thud')}}[id]||(()=>{}))();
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
 X.save();X.fillStyle='rgba(12,12,5,.82)';X.fillRect(0,40,1080,74);txt('CURRENT COVE FILES · #96',60,90,'30px AN',CRE);txt('OPERATION BRASSTACKS',1020,90,'30px AN','#ff5a4a','right');X.restore();
 if(!bare)caption(sc,t);
 txt('@currentcove_',540,1868,'30px CP','rgba(251,243,223,.75)','center');
};
CRED=["Images via Wikimedia Commons: Indian Army T-72 – cell105 (CC BY 2.0);","Thar dunes – Clément Bardot (CC BY-SA 4.0); Sawai Mansingh Stadium – Bholi Aman (CC0)","Sources: Wikipedia (Operation Brasstacks); ESPNcricinfo (3rd Test, Jaipur, 21 Feb 1987)","Map schematic, not to scale · document card is a summary · AI narration"];
Promise.all([...['58px SER','60px SERI','30px CP','40px AN','40px TY','500 24px JB'].map(f=>document.fonts.load(f)),...Object.values(IMG).map(i=>i.decode().catch(()=>0))]).then(()=>{window.go=true});
</script></body></html>
