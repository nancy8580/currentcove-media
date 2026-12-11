// ---------- primitives
function shadowed(fn,blur=30,oy=14,a=.45){X.save();X.shadowColor=`rgba(0,0,0,${a})`;X.shadowBlur=blur;X.shadowOffsetY=oy;fn();X.restore()}
function enter(t0,t,dur=.4){const k=(t-t0)/dur;return{a:cl(k*3),s:lerp(1.18,1,back(k)),y:lerp(-60,0,ease(k)),k}}
function pinhead(x,y,col=RED){X.save();X.fillStyle='rgba(0,0,0,.4)';X.beginPath();X.arc(x+4,y+6,13,0,7);X.fill();const g=X.createRadialGradient(x-4,y-4,1,x,y,13);g.addColorStop(0,'#ff9a8a');g.addColorStop(1,col);X.fillStyle=g;X.beginPath();X.arc(x,y,12,0,7);X.fill();X.restore()}
function card(cx,cy,w,h,rot,en,draw,fill=PAPER){if(en.a<=0)return;X.save();X.globalAlpha=en.a;X.translate(cx,cy+en.y);X.rotate(rot);X.scale(en.s,en.s);
 shadowed(()=>{X.fillStyle=fill;X.fillRect(-w/2,-h/2,w,h)},40,18,.6);X.drawImage(tex,0,0,540,960,-w/2,-h/2,w,h);pinhead(0,-h/2+18);X.translate(-w/2,-h/2);draw&&draw(w,h);X.restore()}
function stamp(s,cx,cy,rot,t0,t,size=86,col=RED){const k=(t-t0)/.14;if(k<0)return;const sc=lerp(2.4,1,ease(k));X.save();X.globalAlpha=cl(k)*.94;X.translate(cx,cy);X.rotate(rot);X.scale(sc,sc);
 X.font=`${size}px AN`;const w=X.measureText(s).width+size*.6,h=size*1.25;X.fillStyle='rgba(10,8,6,.55)';X.fillRect(-w/2,-h/2,w,h);X.strokeStyle=col;X.lineWidth=size*.08;X.strokeRect(-w/2,-h/2,w,h);X.strokeRect(-w/2+size*.1,-h/2+size*.1,w-size*.2,h-size*.2);
 X.fillStyle=col;X.textAlign='center';X.textBaseline='middle';X.fillText(s,0,size*.04);
 X.globalCompositeOperation='destination-out';for(let i=0;i<70;i++){const r=((i*9301+49297)%233280)/233280,q=((i*4447+1931)%9973)/9973;X.globalAlpha=.5;X.fillRect(-w/2+r*w,-h/2+q*h,3+r*6,2+q*4)}X.restore()}
function txt(s,x,y,font,col=INK,align='left'){X.font=font;X.fillStyle=col;X.textAlign=align;X.textBaseline='alphabetic';X.fillText(s,x,y)}
function typed(s,x,y,font,k,col=INK,align='left'){const n=Math.floor(cl(k)*s.length);if(n>0)txt(s.slice(0,n)+(k<1&&k>0?'▌':''),x,y,font,col,align)}
function hl(x,y,w,h,k,c='rgba(255,200,60,.55)'){if(k<=0)return;X.fillStyle=c;X.fillRect(x,y,w*cl(k),h)}
function shake(t,t0,amp=14){const k=t-t0;if(k<0||k>.35)return;const a=amp*(1-k/.35);X.translate(Math.sin(k*90)*a,Math.cos(k*70)*a)}
function cover(key,x,y,w,h,fx=.5,fy=.5,z=1,filt='contrast(1.08) saturate(.95)'){const im=IMG[key];if(!has(key))return;const iw=im.naturalWidth,ih=im.naturalHeight;const sr=Math.max(w/iw,h/ih)*z;const sw=w/sr,sh=h/sr;X.save();X.filter=filt;X.drawImage(im,(iw-sw)*fx,(ih-sh)*fy,sw,sh,x,y,w,h);X.restore()}
function photo(key,x,y,w,h,rot,t,t0,t1,lab,sub,fx=.5,fy=.5,z0=1,filt){if(t<t0||t>t1+.4)return;const kin=back((t-t0)/.4),kout=eio((t-t1)/.4);X.save();X.translate(x-kout*1300,lerp(y+1100,y,kin));X.rotate(rot-kout*.35);
 shadowed(()=>{X.fillStyle='#f6f2e8';X.fillRect(-w/2-16,-h/2-16,w+32,h+96)},46,18,.6);
 cover(key,-w/2,-h/2,w,h,fx,fy,z0*(1+.06*cl((t-t0)/(t1-t0))),filt);pinhead(0,-h/2-2);
 X.font='500 23px JB';X.fillStyle='#2a1f16';X.textAlign='left';X.fillText(lab,-w/2,h/2+44);X.font='500 18px JB';X.fillStyle='#6f6253';X.fillText(sub,-w/2,h/2+70);X.font='500 22px JB';const tw=X.measureText(PTAG).width+22;X.fillStyle='rgba(10,8,6,.82)';X.fillRect(-w/2+10,-h/2+10,tw,38);X.textAlign='left';X.fillStyle='#ff6a5a';X.fillText(PTAG,-w/2+20,-h/2+37);X.restore()}
function bracket(x,y,s,a,col=RED,sy=s){X.save();X.globalAlpha=a;X.strokeStyle=col;X.lineWidth=7;const q=Math.min(s,sy)*.26;[[-1,-1],[1,-1],[1,1],[-1,1]].forEach(([i,j])=>{X.beginPath();X.moveTo(x+i*s/2,y+j*sy/2-j*q);X.lineTo(x+i*s/2,y+j*sy/2);X.lineTo(x+i*s/2-i*q,y+j*sy/2);X.stroke()});X.restore()}
function label(s,x,y,col=AMB,size=26){X.save();X.font=`500 ${size}px JB`;const w=X.measureText(s).width+28;X.fillStyle='rgba(8,12,10,.9)';X.fillRect(x,y-size-6,w,size+18);X.fillStyle=col;X.fillRect(x,y-size-6,5,size+18);X.textAlign='left';X.fillText(s,x+16,y);X.restore()}
function bigbox(s,x,y,col,size=72,w=null){X.save();X.font=`${size}px AN`;const ww=w||X.measureText(s).width+60;X.fillStyle='rgba(8,12,10,.92)';X.fillRect(x,y-size-14,ww,size+44);X.fillStyle=col;X.textAlign='left';X.fillText(s,x+30,y+6);X.restore()}
function vign(a=.6){X.save();const vg=X.createRadialGradient(540,960,350,540,960,1250);vg.addColorStop(0,'rgba(0,0,0,0)');vg.addColorStop(1,`rgba(0,0,0,${a})`);X.fillStyle=vg;X.fillRect(0,0,1080,1920);X.restore()}
function P3(p,cx,cy,s,ry,rx){let [x,y,z]=p;let x1=x*Math.cos(ry)+z*Math.sin(ry),z1=-x*Math.sin(ry)+z*Math.cos(ry);let y1=y*Math.cos(rx)-z1*Math.sin(rx),z2=y*Math.sin(rx)+z1*Math.cos(rx);const q=4/(4+z2);return[cx+x1*s*q,cy+y1*s*q,z2]}
function glow(fn,col=CH,w=4,a=1){X.save();X.globalAlpha*=a;X.strokeStyle=col;X.lineWidth=w;X.lineCap='round';X.lineJoin='round';X.shadowColor=col;X.shadowBlur=14;fn();X.restore()}
function poly(pts,close){X.beginPath();pts.forEach((p,i)=>i?X.lineTo(p[0],p[1]):X.moveTo(p[0],p[1]));if(close)X.closePath();X.stroke()}
function docHead(w,a,b){txt(a,46,80,'36px TY',INK);txt(b,46,118,'23px CP','#6f6253');X.fillStyle='#b9ad95';X.fillRect(46,136,w-92,3)}
function flap(s,x,y,t0,t,size=110,col=CRE){const ch='0123456789';let o='';for(let i=0;i<s.length;i++){const k=(t-t0-i*.08)/.5;o+=k>=1||!/[0-9]/.test(s[i])?s[i]:ch[Math.floor((t*30+i*3)%10)]}
 X.save();X.font=`${size}px AN`;const w=X.measureText(s).width+60;X.fillStyle='rgba(6,10,8,.92)';X.fillRect(x-w/2,y-size-10,w,size+40);X.strokeStyle='rgba(255,180,71,.5)';X.lineWidth=2;X.strokeRect(x-w/2,y-size-10,w,size+40);X.fillStyle='rgba(255,180,71,.15)';X.fillRect(x-w/2,y-size/2+8,w,3);txt(o,x,y+8,`${size}px AN`,col,'center');X.restore()}
// ---------- captions
function caption(sc,t){const [id,s0,s1,v0,vd,text]=sc;const words=text.split(' ');const tot=text.replace(/\*/g,'').length;let acc=0;const shown=[];
 for(const w of words){const st=v0+vd*acc/tot;acc+=w.replace(/\*/g,'').length+1;if(t>=st-.05)shown.push(w)}
 if(!shown.length)return;X.save();X.font='60px SER';X.textBaseline='alphabetic';const maxW=900;const L=[[]];let lw=0;
 const start=Math.floor((shown.length-1)/6)*6;const chunk=shown.slice(start);
 for(const w of chunk){const ww=X.measureText(w.replace(/\*/g,'')+' ').width;if(lw+ww>maxW&&L[L.length-1].length){L.push([]);lw=0}L[L.length-1].push(w);lw+=ww}
 const y0=1640-(L.length-1)*36;X.fillStyle='rgba(3,10,11,.72)';X.fillRect(70,y0-64,940,L.length*76+30);
 L.forEach((ln,i)=>{const full=ln.map(w=>w.replace(/\*/g,'')).join(' ');let x=540-X.measureText(full).width/2;
  ln.forEach(w=>{const red=w.includes('*');const s=w.replace(/\*/g,'');X.fillStyle=red?'#ff5a4a':'#fbf6ec';X.textAlign='left';X.fillText(s,x,y0+i*76);x+=X.measureText(s+' ').width})});X.restore()}
function coin(cx,cy,r,spin,col=AMB,txtc='#5a3a00',label=''){const sx=Math.cos(spin);X.save();X.translate(cx,cy);X.scale(Math.max(.06,Math.abs(sx)),1);
 const g=X.createRadialGradient(-r*.3,-r*.3,r*.1,0,0,r);g.addColorStop(0,'#fff3c4');g.addColorStop(.6,col);g.addColorStop(1,'#8a5a10');X.fillStyle=g;X.shadowColor='rgba(255,200,80,.6)';X.shadowBlur=20;X.beginPath();X.arc(0,0,Math.max(.01,r),0,7);X.fill();X.shadowBlur=0;
 X.strokeStyle=txtc;X.globalAlpha=.6;X.lineWidth=Math.max(1,r*.05);X.beginPath();X.arc(0,0,Math.max(.01,r*.8),0,7);X.stroke();if(r>40){for(let i=0;i<3;i++){X.beginPath();for(let x=-r*.5;x<=r*.5;x+=r*.05){const y=-r*.3+i*r*.3+Math.sin(x*.12+i*2)*r*.06;x>-r*.5?X.lineTo(x,y):X.moveTo(x,y)}X.stroke()}}X.restore()}
function burst(x,y,f,col=FIRE){X.save();X.globalCompositeOperation='lighter';const r=lerp(10,90,ease(f));const g=X.createRadialGradient(x,y,0,x,y,r);g.addColorStop(0,`rgba(255,240,200,${1-f})`);g.addColorStop(1,'rgba(255,140,40,0)');X.fillStyle=g;X.beginPath();X.arc(x,y,Math.max(.01,r),0,7);X.fill();
 X.strokeStyle=`rgba(255,220,150,${1-f})`;X.lineWidth=3;for(let i=0;i<8;i++){const a=i/8*Math.PI*2;X.beginPath();X.moveTo(x+Math.cos(a)*r*.5,y+Math.sin(a)*r*.5);X.lineTo(x+Math.cos(a)*r,y+Math.sin(a)*r);X.stroke()}X.restore()}
function arrow(pts,k,col=RD,w=10){if(k<=0)return;const n=pts.length-1,m=cl(k)*n;const out=[];for(let i=0;i<=Math.floor(m)&&i<=n;i++)out.push(pts[i]);if(m<n){const i=Math.floor(m),f=m-i;out.push([lerp(pts[i][0],pts[i+1][0],f),lerp(pts[i][1],pts[i+1][1],f)])}
 glow(()=>{poly(out)},col,w);const a=out[out.length-1],b=out[Math.max(0,out.length-2)];const ang=Math.atan2(a[1]-b[1],a[0]-b[0]);X.save();X.fillStyle=col;X.shadowColor=col;X.shadowBlur=14;X.translate(a[0],a[1]);X.rotate(ang);X.beginPath();X.moveTo(26,0);X.lineTo(-14,-22);X.lineTo(-14,22);X.closePath();X.fill();X.restore()}
function town(x,y,name,col=CH,big=0,dx=26,align='left'){X.save();X.fillStyle=col;X.shadowColor=col;X.shadowBlur=16;X.beginPath();X.arc(x,y,big?14:10,0,7);X.fill();X.restore();txt(name,x+dx,y+10,`500 ${big?32:26}px JB`,col,align)}
function ping(x,y,f,col=RD){if(f<0)return;for(let i=0;i<2;i++){const k=((f+i*.5)%1);X.save();X.strokeStyle=col;X.globalAlpha=1-k;X.lineWidth=4;X.beginPath();X.arc(x,y,Math.max(.01,10+k*70),0,7);X.stroke();X.restore()}X.save();X.fillStyle=col;X.shadowColor=col;X.shadowBlur=16;X.beginPath();X.arc(x,y,11,0,7);X.fill();X.restore()}
// ---------- line-art helpers
function figure(x,y,s,col=ICE,a=1,walk=null){X.save();X.translate(x,y);X.scale(s,s);X.globalAlpha*=a;
 X.fillStyle='rgba(6,8,15,.92)';X.beginPath();X.moveTo(-70,40);X.lineTo(-95,260);X.lineTo(95,260);X.lineTo(70,40);X.quadraticCurveTo(0,10,-70,40);X.fill();X.beginPath();X.arc(0,-20,46,0,7);X.fill();X.beginPath();X.ellipse(0,-52,78,14,0,0,7);X.fill();X.fillRect(-44,-110,88,58);
 glow(()=>{X.beginPath();X.moveTo(-70,40);X.lineTo(-95,260);X.lineTo(95,260);X.lineTo(70,40);X.quadraticCurveTo(0,10,-70,40);X.stroke();X.beginPath();X.arc(0,-20,46,.15*Math.PI,.85*Math.PI);X.stroke();X.beginPath();X.ellipse(0,-52,78,14,0,0,7);X.stroke();X.strokeRect(-44,-110,88,58);X.beginPath();X.moveTo(-30,40);X.lineTo(0,110);X.lineTo(30,40);X.stroke()},col,4);
 txt('?',0,0,'64px AN',col,'center');X.restore()}
function walker(x,y,s,ph,col=CH){X.save();X.translate(x,y);X.scale(s,s);glow(()=>{X.beginPath();X.arc(0,-70,12,0,7);X.stroke();poly([[0,-58],[0,-10]]);const l=Math.sin(ph)*16;poly([[0,-10],[l,30]]);poly([[0,-10],[-l,30]]);poly([[0,-46],[l*.8,-20]]);poly([[0,-46],[-l*.8,-20]]);poly([[-l*.8,-20],[-l*.8-6,30]])},col,3);X.restore()}
function ridge(u,cy=1060,a=1){const rows=11;for(let r=0;r<rows;r++){const z=-1+r/(rows-1)*2;const pts=[];for(let i=0;i<=60;i++){const x=-2+i/60*4;const h=.55*Math.exp(-Math.pow(x-.3,2)*1.5)*(1-.3*z)+.25*Math.sin(x*3.1+z*2)+.12*Math.sin(x*7+z*5)+.4*Math.exp(-Math.pow(x+1.1,2)*3);pts.push(P3([x,-Math.max(0,h),z],540,cy,300,-.25+u*.04,.42))}
  glow(()=>poly(pts),r===rows-1?'#e6f1ff':'rgba(159,212,255,'+(.25+.06*r)+')',r===rows-1?3.5:2,a)}}
function speech(x,y,k){if(k<=0)return;X.save();X.translate(x,y);X.scale(back(k),back(k));X.fillStyle='rgba(6,8,15,.9)';X.beginPath();X.roundRect(-150,-90,300,150,30);X.fill();glow(()=>{X.beginPath();X.roundRect(-150,-90,300,150,30);X.moveTo(-40,60);X.lineTo(-80,120);X.lineTo(10,60);X.stroke()},CH,4);
 txt('· · ·',0,10,'80px AN',CH,'center');if(k>.6)glow(()=>{poly([[-120,-70],[120,40]]);poly([[120,-70],[-120,40]])},RD,10);X.restore()}
function tile(s,x,y,k,col){if(k<=0)return;X.save();X.translate(x,y);X.scale(back(k),back(k));X.fillStyle='rgba(6,8,15,.92)';X.fillRect(-200,-70,400,140);glow(()=>X.strokeRect(-200,-70,400,140),col,3);txt(s,0,22,'66px AN',col,'center');X.restore()}
const IND=LAND.features.filter(f=>f.id==='356');
let PTAG='● REAL PHOTO';
function callout(n,s,x,y,px,py,k){if(k<=0)return;X.save();X.globalAlpha=cl(k*3);glow(()=>poly([[px,py],[lerp(px,x,ease(k)),lerp(py,y,ease(k))]]),CRE,2);X.fillStyle=RD;X.beginPath();X.arc(px,py,9,0,7);X.fill();
 X.translate(x,y);X.scale(back(k),back(k));X.font='500 30px JB';const w=X.measureText(s).width+90;X.fillStyle='rgba(16,10,8,.93)';X.fillRect(0,-34,w,58);X.strokeStyle=GOLD;X.lineWidth=2;X.strokeRect(0,-34,w,58);X.fillStyle=RD;X.fillRect(0,-34,52,58);txt(n,26,6,'34px AN',CRE,'center');X.fillStyle=CRE;X.textAlign='left';X.fillText(s,68,6);X.restore()}
