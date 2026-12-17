const TEAL='#5fd1c0';
function soldier(x,y,s,col=CRE,u=0,a=1){X.save();X.translate(x,y);X.scale(s,s);X.globalAlpha*=a;const st=Math.sin(u*8)*10;
 X.fillStyle='rgba(8,20,22,.95)';X.fillRect(-16,-80,32,70);
 glow(()=>{X.beginPath();X.arc(0,-98,15,0,7);X.stroke();X.strokeRect(-22,-122,44,10);X.strokeRect(-16,-80,32,70);poly([[-8,-10],[-12-st*.6,60]]);poly([[8,-10],[12+st*.6,60]]);poly([[16,-70],[30,-30]]);poly([[30,-150],[30,10]])},col,3.2);
 X.fillStyle=RD;X.fillRect(-16,-80,32,10);X.restore()}
function army(cx,cy,u,n=7,rows=4,col=CRE){for(let r=rows-1;r>=0;r--){const s=.55+r*.17,y=cy+r*95;for(let i=0;i<n;i++){const x=cx+(i-(n-1)/2)*(105*s)+((u*60)%(105*s))-52*s;soldier(x,y,s,col,u+i*.3+r,.5+r*.17)}}}
function sack(x,y,s,lab='PEPPER',col=SAND){X.save();X.translate(x,y);X.scale(s,s);X.fillStyle='rgba(8,20,22,.95)';X.beginPath();X.moveTo(-70,-70);X.quadraticCurveTo(-100,70,-55,95);X.lineTo(55,95);X.quadraticCurveTo(100,70,70,-70);X.closePath();X.fill();
 glow(()=>{X.beginPath();X.moveTo(-70,-70);X.quadraticCurveTo(-100,70,-55,95);X.lineTo(55,95);X.quadraticCurveTo(100,70,70,-70);X.closePath();X.stroke();poly([[-50,-90],[0,-70],[50,-90]])},col,3.5);txt(lab,0,30,'34px AN',col,'center');X.restore()}
function crown(x,y,s,col=GOLD){X.save();X.translate(x,y);X.scale(s,s);X.fillStyle='rgba(8,20,22,.95)';const P=[[-110,60],[-130,-60],[-60,0],[0,-90],[60,0],[130,-60],[110,60]];X.beginPath();P.forEach((p,i)=>i?X.lineTo(...p):X.moveTo(...p));X.closePath();X.fill();
 glow(()=>{X.beginPath();P.forEach((p,i)=>i?X.lineTo(...p):X.moveTo(...p));X.closePath();X.stroke();X.strokeRect(-115,60,230,34);[[-130,-60],[0,-90],[130,-60]].forEach(([a,b])=>{X.beginPath();X.arc(a,b-14,12,0,7);X.stroke()})},col,4);X.restore()}
function cup(x,y,s,u,col=CRE){X.save();X.translate(x,y);X.scale(s,s);X.fillStyle='rgba(8,20,22,.95)';X.beginPath();X.moveTo(-110,-40);X.lineTo(110,-40);X.quadraticCurveTo(100,90,0,100);X.quadraticCurveTo(-100,90,-110,-40);X.fill();
 glow(()=>{X.beginPath();X.moveTo(-110,-40);X.lineTo(110,-40);X.quadraticCurveTo(100,90,0,100);X.quadraticCurveTo(-100,90,-110,-40);X.stroke();X.beginPath();X.arc(130,10,36,-1.4,1.4);X.stroke();X.beginPath();X.ellipse(0,110,170,26,0,0,7);X.stroke()},col,4);
 for(let i=0;i<3;i++){const f=((u*.5+i/3)%1);glow(()=>{X.beginPath();X.moveTo(-50+i*50,-60);X.bezierCurveTo(-80+i*50+Math.sin(u*2+i)*30,-120-f*60,-20+i*50,-170-f*80,-50+i*50+Math.sin(u*3+i)*30,-230-f*100);X.stroke()},'#bfe6df',3,.7*(1-f))}X.restore()}
function tag(s,x,y,u,t0,col=GOLD){if(u<t0)return;const k=back((u-t0)/.4);const sw=Math.sin((u-t0)*5)*.25*Math.exp(-(u-t0)*1.5);X.save();X.translate(x,y-(1-k)*400);X.rotate(sw);glow(()=>poly([[0,-160],[0,-60]]),CRE,3);
 X.translate(0,-60);X.font='58px AN';const w=X.measureText(s).width+90;X.fillStyle='#f3e7c9';X.beginPath();X.moveTo(-w/2+40,0);X.lineTo(w/2,0);X.lineTo(w/2,130);X.lineTo(-w/2+40,130);X.lineTo(-w/2,65);X.closePath();X.fill();X.fillStyle='#0a2226';X.beginPath();X.arc(-w/2+40,65,12,0,7);X.fill();
 txt(s,20,88,'58px AN','#7a1010','center');X.restore()}
const S={
 hook(u){
  if(u<1.42){const k=u/1.3;heroPhoto('hq',k);heroText();
   bracket(540,930,lerp(1040,880,ease(k*1.5)),cl(u/.12)*(.75+.25*Math.sin(u*22)),RD,lerp(720,520,ease(k*1.5)));
   if(u>1.3){X.fillStyle=`rgba(255,255,255,${.85*(1-(u-1.3)/.12)})`;X.fillRect(0,0,1080,1920)}return}
  const k=u-1.42;army(540,820,u,7,4,CRE);
  headline('A COMPANY',290,130,CRE,k/.3);headline('RULED INDIA',420,110,RD,(k-.15)/.3);
  if(u>2.55){shake(u,2.55,16);stamp('PRIVATE ARMY',540,1440,-.05,2.55,u,116,RD)}},
 charter(u){
  waves(1180,u,TEAL,.7);ship(lerp(-150,720,ease(u/4)),1180,1.3,u,CRE);
  // London -> India dashed route
  const pts=[];for(let i=0;i<=30;i++){const f=i/30;pts.push([lerp(180,900,f),lerp(640,960,f)-Math.sin(f*3.14)*160])}
  town(180,640,'LONDON',CRE,1);if(u>2.2)town(900,960,'EAST INDIES',GOLD,1,-26,'right');route(pts,(u-.6)/2,GOLD,1,5);
  headline('LONDON',290,130,CRE,u/.3);flap('31·12·1600',540,480,.1,u,92,GOLD);
  for(let i=0;i<3;i++){const f=cl((u-3.4-i*.3)/.4);if(f>0){X.save();X.translate(0,(1-back(f))*-500);sack(260+i*280,1420-40*(i%2),.9,['PEPPER','CLOVES','NUTMEG'][i]);X.restore()}}
  if(u>4.6&&u<6.4){if(u>4.6)label('A ROYAL CHARTER · TO TRADE IN THE EAST',100,820,GOLD,30)}
  if(u>5.2){shake(u,5.2,14);stamp('SPICES',540,1250,-.05,5.2,u,120,RD)}},
 diwani(u){
  card(540,860,880,740,-.012,enter(0,u),(w,h)=>{docHead(w,'THE DIWANI GRANT · 1765','Summary · Mughal grant to the Company');
   typed('THE MUGHAL EMPEROR GIVES',46,250,'38px CP',(u-.5)/.4,INK);typed('THE EAST INDIA COMPANY',46,305,'38px CP',(u-1.0)/.4,INK);
   typed('THE RIGHT TO COLLECT',46,390,'40px CP',(u-1.6)/.4,'#7a1010');typed('LAND REVENUE (DIWANI)',46,445,'40px CP',(u-2.1)/.4,'#7a1010');hl(40,407,600,54,(u-2.6)/.3);
   typed('BENGAL · BIHAR · ORISSA',46,560,'42px CP',(u-2.8)/.4,INK);hl(40,522,560,54,(u-3.3)/.3)});
  headline('1765',270,140,GOLD,u/.3);
  for(let i=0;i<10;i++){const f=cl((u-3.6-i*.08)/1.2);if(f>0&&f<1)coin(120+i*95,lerp(-60,1500,f*f),34,u*6+i,AMB)}
  polar('mohur',740,1330,380,184,.06,u,3.8,6.4,'Mughal gold mohur, 17th century','Real photo · Wikimedia Commons, CC BY-SA',.5,.5);
  if(u>4.4){shake(u,4.4,14);stamp('TAXES',300,1500,-.06,4.4,u,110,RD)}},
 army(u){
  army(540,760,u,8,4,CRE);
  const v=280000*ease(cl((u-.3)/3.2));X.save();X.fillStyle='rgba(4,16,18,.9)';X.fillRect(140,1110,800,190);X.strokeStyle='rgba(214,170,90,.6)';X.lineWidth=2;X.strokeRect(140,1110,800,190);X.restore();counter(v,540,1260,GOLD,150);
  headline('INDIAN MONEY',270,110,CRE,u/.3);headline('PAID FOR IT',390,100,RD,(u-.15)/.3);
  if(u>1.0)label('SOLDIERS · AT ITS PEAK',140,1350,GOLD,30);
  if(u>3.6){X.save();X.globalAlpha=cl((u-3.6)/.3);label('BIGGER THAN THE BRITISH ARMY (1830s–40s)',90,1420,RD,30);X.restore()}
  if(u>4.0){shake(u,4.0,16);stamp('280,000 MEN',540,1540,-.04,4.0,u,104,RD)}},
 crown(u){
  const yr=u<1.6?'1857':u<3.2?'1858':'1874';flap(yr,540,470,u<1.6?.1:u<3.2?1.6:3.2,u,120,GOLD);
  headline('THEN CAME',290,110,CRE,u/.3);
  {const k=back((u-1.5)/.4);if(u>1.5){X.save();X.translate(300,920);X.scale(k,k);crown(0,0,1.2);X.restore();txt('THE CROWN TAKES OVER',300,1060,'500 28px JB',GOLD,'center')}}
  polar('io',740,900,420,243,.05,u,1.9,4.6,'India Office, London, 1866','Real engraving · Illustrated London News (PD)',.5,.5);
  if(u>4.4){const L='EAST INDIA CO.';for(let i=0;i<L.length;i++){const f=cl((u-4.6-i*.02)/1.2);X.save();X.translate(150+i*60+Math.sin(i*2.3)*200*f,1180+f*f*700);X.rotate(f*(i%2?3:-3));txt(L[i],0,0,'90px AN',CRE,'center');X.restore()}}
  if(u>4.4){shake(u,4.4,16);stamp('DISSOLVED',540,1460,-.05,4.4,u,128,RD)}},
 twist(u){
  headline('THE TWIST',290,140,RD,u/.3);flap('2005',540,480,.1,u,120,GOLD);
  ping(540,760,(u%1),RD);txt('MUMBAI',590,772,'52px AN',RD);
  tag('THE NAME',540,1180,u,1.4);
  if(u>1.9){X.save();X.globalAlpha=cl((u-1.9)/.3);label('A MUMBAI-BORN BUSINESSMAN BUYS IT',110,1420,GOLD,30);X.restore()}
  if(u>2.8){shake(u,2.8,16);stamp('SOLD',800,960,.08,2.8,u,120,RD)}},
 end(u){
  if(u>=ENDK){const k=(u-ENDK)/1.5;heroPhoto('hq',1+k*.3);heroText(0);
   if(u<ENDK+.15){X.fillStyle=`rgba(255,255,255,${.8*(1-(u-ENDK)/.15)})`;X.fillRect(0,0,1080,1920)}
   bracket(540,930,880,.85,RD,520);
   X.fillStyle='rgba(4,16,18,.85)';X.fillRect(150,1540,780,64);txt('Follow @currentcove_ for File #118',540,1585,'38px CP',CRE,'center');X.fillStyle='rgba(4,16,18,.92)';X.fillRect(20,1622,1040,196);
   X.font='500 18px JB';X.fillStyle='rgba(243,239,230,.92)';X.textAlign='center';CRED.forEach((s,i)=>X.fillText(s,540,1646+i*28));return}
  cup(300,1150,1.3,u);headline('TODAY',290,140,CRE,u/.3);
  polar('dj',720,820,400,300,.05,u,.5,ENDK,'Tea garden, Darjeeling (2024)','Real photo · Wikimedia Commons, CC BY-SA',.5,.5);
  if(u>1.6){X.save();X.globalAlpha=cl((u-1.6)/.3);label('LONDON · TEA & FINE FOODS',120,1390,GOLD,32);X.restore()}
  if(u>3.0){shake(u,3.0,16);stamp('ONCE: AN EMPIRE',540,1520,-.04,3.0,u,100,RD)}}};
