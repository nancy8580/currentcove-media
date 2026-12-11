// Current Cove Files #96 — Operation Brasstacks: the 1987 near-war stopped by a cricket match — "war-room sand table" style.
import {geoMercator,geoPath} from 'd3-geo';
import * as topo from 'topojson-client'; import W from '../geo/world.js';
const LANDF=topo.feature(W,W.objects.land);const CTRY=topo.feature(W,W.objects.countries).features;
const IN_=CTRY.find(f=>f.id==='356'),PK_=CTRY.find(f=>f.id==='586');
const C=document.getElementById('c'),X=C.getContext('2d');
const GOLD='#ffd36a',CRE='#fbf3df',CH='#ffe2a0',AMB='#ffd36a',RD='#ff4a3a',ICE='#cfe6c4',FIRE='#ffb14a',CY='#9fe0a0',SN='#fff8e8',BL='#7fb4ff',OL='#b8c98a',SAND='#e3c27a',GRN='#7fe08a';
const cl=x=>Math.min(1,Math.max(0,x)),ease=x=>{x=cl(x);return 1-Math.pow(1-x,3)},eio=x=>{x=cl(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2},
 back=x=>{x=cl(x);const c=1.6;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)},lerp=(a,b,k)=>a+(b-a)*k;
let rs=97;const rnd=()=>{rs=(rs*16807)%2147483647;return rs/2147483647};
const IMG={};["hero","dunes","stad","exer"].forEach(n=>{const i=new Image();i.src='media/'+n+'.jpg';IMG[n]=i});
const has=k=>IMG[k]&&IMG[k].naturalWidth>0;
// background: war-room sand table — dark olive-khaki felt, hex grid, wavy dune contours, grid references
const bg=document.createElement('canvas');bg.width=1480;bg.height=2320;{const g=bg.getContext('2d');const gr=g.createLinearGradient(0,0,0,2320);gr.addColorStop(0,'#0d0f06');gr.addColorStop(.5,'#22220e');gr.addColorStop(1,'#0b0c05');g.fillStyle=gr;g.fillRect(0,0,1480,2320);
 g.lineWidth=1.3;for(let r=0;r<46;r++){g.strokeStyle=`rgba(227,194,122,${.05+.03*(r%4==0)})`;g.beginPath();for(let x=0;x<=1480;x+=10){const y=r*52+26*Math.sin(x*.006+r*.9)+12*Math.sin(x*.021-r*.5);x?g.lineTo(x,y):g.moveTo(x,y)}g.stroke()}
 g.strokeStyle='rgba(184,201,138,.07)';g.lineWidth=1;const R=46;for(let row=0;row<34;row++)for(let col=0;col<20;col++){const cx=col*R*1.5,cy=row*R*1.732+(col%2)*R*.866;g.beginPath();for(let k=0;k<6;k++){const a=k*Math.PI/3;g.lineTo(cx+R*Math.cos(a),cy+R*Math.sin(a))}g.closePath();g.stroke()}
 g.fillStyle='rgba(251,243,223,.06)';g.font='24px monospace';for(let i=0;i<16;i++)g.fillText(['GRID 4'+Math.floor(rnd()*900+100),'SECTOR '+'ABCDEF'[i%6],'1986','HQ-'+i,'RJ'][i%5],rnd()*1400,rnd()*2300)}
const tex=document.createElement('canvas');tex.width=540;tex.height=960;{const g=tex.getContext('2d');const im=g.createImageData(540,960);for(let i=0;i<im.data.length;i+=4){const v=rnd()*28;im.data[i]=im.data[i+1]=im.data[i+2]=v>24?0:128;im.data[i+3]=v>24?16:5}g.putImageData(im,0,0)}
const DUST=[];for(let i=0;i<90;i++)DUST.push([rnd()*1080,rnd()*1920,1+rnd()*2.5,.3+rnd()]);
function pulses(t,a=1){X.save();X.globalAlpha=a;DUST.forEach(([x,y,r,v])=>{const xx=(x+t*70*v+1080*4)%1080,yy=y+Math.sin(t*.9+x)*20;X.fillStyle='rgba(240,210,140,.45)';X.beginPath();X.arc(xx,yy,r,0,7);X.fill()});X.restore()}
