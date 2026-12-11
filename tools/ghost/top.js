// Current Cove Files #97 — The Ghost Army: inflatable tanks, sound trucks and a fake Rhine crossing — "camouflage sketchbook" style.
import {geoMercator,geoPath} from 'd3-geo';
import * as topo from 'topojson-client'; import W from '../geo/world.js';
const LANDF=topo.feature(W,W.objects.land);const CTRY=topo.feature(W,W.objects.countries).features;
const DE_=CTRY.find(f=>f.id==='276'),NL_=CTRY.find(f=>f.id==='528'),BE_=CTRY.find(f=>f.id==='056');
const C=document.getElementById('c'),X=C.getContext('2d');
const GOLD='#ffc85a',CRE='#f4efe0',CH='#d9f0c8',AMB='#ffc85a',RD='#ff4a3a',ICE='#cfe6c4',FIRE='#ffb14a',CY='#9fe0a0',SN='#fff8e8',BL='#7fb4ff',OL='#a8c070',SAND='#e3c27a',GRN='#8ff09a',CHALK='#eef4e6',ORG='#ff9a3c';
const cl=x=>Math.min(1,Math.max(0,x)),ease=x=>{x=cl(x);return 1-Math.pow(1-x,3)},eio=x=>{x=cl(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2},
 back=x=>{x=cl(x);const c=1.6;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)},lerp=(a,b,k)=>a+(b-a)*k;
let rs=131;const rnd=()=>{rs=(rs*16807)%2147483647;return rs/2147483647};
const IMG={};["hero","sherman","rhine","build"].forEach(n=>{const i=new Image();i.src='media/'+n+'.jpg';IMG[n]=i});
const has=k=>IMG[k]&&IMG[k].naturalWidth>0;
// background: camouflage sketchbook — dark olive camo blobs, chalk grid, stencil codes, paint splatters
const bg=document.createElement('canvas');bg.width=1480;bg.height=2320;{const g=bg.getContext('2d');g.fillStyle='#0a0f08';g.fillRect(0,0,1480,2320);
 const cols=['rgba(46,58,30,.55)','rgba(30,40,22,.6)','rgba(60,52,30,.4)','rgba(16,22,12,.7)'];
 for(let i=0;i<70;i++){g.fillStyle=cols[i%4];const cx=rnd()*1480,cy=rnd()*2320,r=80+rnd()*170;g.beginPath();for(let k=0;k<=14;k++){const a=k/14*Math.PI*2,rr=r*(.65+.45*Math.sin(a*3+i)+.15*rnd());k?g.lineTo(cx+Math.cos(a)*rr,cy+Math.sin(a)*rr*.7):g.moveTo(cx+Math.cos(a)*rr,cy+Math.sin(a)*rr*.7)}g.closePath();g.fill()}
 g.strokeStyle='rgba(238,244,230,.045)';g.lineWidth=1;for(let x=0;x<1480;x+=60){g.beginPath();g.moveTo(x,0);g.lineTo(x,2320);g.stroke()}for(let y=0;y<2320;y+=60){g.beginPath();g.moveTo(0,y);g.lineTo(1480,y);g.stroke()}
 g.font='28px AN';for(let i=0;i<18;i++){g.fillStyle='rgba(238,244,230,.05)';g.save();g.translate(rnd()*1400,rnd()*2300);g.rotate((rnd()-.5)*.4);g.fillText(['23RD HQ SPECIAL TROOPS','DECOY','SECRET','1944','SONIC','SPOOF RADIO','DUMMY M4'][i%7],0,0);g.restore()}
 for(let i=0;i<60;i++){g.fillStyle=`rgba(255,154,60,${.03+rnd()*.05})`;g.beginPath();g.arc(rnd()*1480,rnd()*2320,1+rnd()*7,0,7);g.fill()}}
const tex=document.createElement('canvas');tex.width=540;tex.height=960;{const g=tex.getContext('2d');const im=g.createImageData(540,960);for(let i=0;i<im.data.length;i+=4){const v=rnd()*28;im.data[i]=im.data[i+1]=im.data[i+2]=v>24?0:128;im.data[i+3]=v>24?16:5}g.putImageData(im,0,0)}
const DUST=[];for(let i=0;i<80;i++)DUST.push([rnd()*1080,rnd()*1920,1+rnd()*2.5,.3+rnd()]);
function pulses(t,a=1){X.save();X.globalAlpha=a;DUST.forEach(([x,y,r,v])=>{const xx=x+Math.sin(t*.7+y)*30,yy=(y-t*40*v+1920*4)%1920;X.fillStyle='rgba(220,240,200,.35)';X.beginPath();X.arc(xx,yy,r,0,7);X.fill()});X.restore()}
