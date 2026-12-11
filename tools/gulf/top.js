// Current Cove Files #95 — The Gulf rupee: India's money printed NOT for India — "banknote engraver" style.
import {geoMercator,geoPath} from 'd3-geo';
import * as topo from 'topojson-client'; import W from '../geo/world.js';
const LANDF=topo.feature(W,W.objects.land);
const C=document.getElementById('c'),X=C.getContext('2d');
const GOLD='#ffc85a',CRE='#fff6ee',CH='#ffd98a',AMB='#ffc85a',RD='#ff4a4a',ICE='#ffd0c8',FIRE='#ffb14a',CY='#ffb0a0',SN='#fff4ec',BL='#4f8dff',ROSE='#ff7a8a',OR='#ff9a3c',GRN='#6fe0a0';
const cl=x=>Math.min(1,Math.max(0,x)),ease=x=>{x=cl(x);return 1-Math.pow(1-x,3)},eio=x=>{x=cl(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2},
 back=x=>{x=cl(x);const c=1.6;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)},lerp=(a,b,k)=>a+(b-a)*k;
let rs=95;const rnd=()=>{rs=(rs*16807)%2147483647;return rs/2147483647};
const IMG={};["hero","deira","rbi","souk"].forEach(n=>{const i=new Image();i.src='media/'+n+'.jpg';IMG[n]=i});
const has=k=>IMG[k]&&IMG[k].naturalWidth>0;
// background: banknote engraver — crimson-to-black, guilloche rosettes and fine wave lines like a currency plate
const bg=document.createElement('canvas');bg.width=1480;bg.height=2320;{const g=bg.getContext('2d');const gr=g.createLinearGradient(0,0,0,2320);gr.addColorStop(0,'#12030a');gr.addColorStop(.5,'#2a0714');gr.addColorStop(1,'#0d0207');g.fillStyle=gr;g.fillRect(0,0,1480,2320);
 g.lineWidth=1.2;for(let r=0;r<70;r++){g.strokeStyle=`rgba(255,120,140,${.05+.03*(r%3)})`;g.beginPath();for(let x=0;x<=1480;x+=8){const y=r*34+18*Math.sin(x*.012+r*.4)+10*Math.sin(x*.031-r*.7);x?g.lineTo(x,y):g.moveTo(x,y)}g.stroke()}
 [[300,500,240],[1180,1300,300],[420,1950,220]].forEach(([cx,cy,R])=>{for(let k=0;k<9;k++){g.strokeStyle=`rgba(255,200,120,${.07})`;g.beginPath();for(let a=0;a<=Math.PI*2+.01;a+=.01){const r=R*(.55+.06*k)+R*.12*Math.sin(a*18+k*.7);const x=cx+Math.cos(a)*r,y=cy+Math.sin(a)*r;a?g.lineTo(x,y):g.moveTo(x,y)}g.stroke()}});
 g.fillStyle='rgba(255,230,220,.05)';g.font='26px monospace';for(let i=0;i<14;i++)g.fillText(['Z 0'+Math.floor(rnd()*90000+10000),'₹','RBI','1959','GULF'][i%5],rnd()*1400,rnd()*2300)}
const tex=document.createElement('canvas');tex.width=540;tex.height=960;{const g=tex.getContext('2d');const im=g.createImageData(540,960);for(let i=0;i<im.data.length;i+=4){const v=rnd()*28;im.data[i]=im.data[i+1]=im.data[i+2]=v>24?0:128;im.data[i+3]=v>24?16:5}g.putImageData(im,0,0)}
const DUST=[];for(let i=0;i<90;i++)DUST.push([rnd()*1080,rnd()*1920,1+rnd()*2.5,.3+rnd()]);
function pulses(t,a=1){X.save();X.globalAlpha=a;DUST.forEach(([x,y,r,v])=>{const yy=(y-t*40*v+1920*4)%1920,xx=x+Math.sin(t*.8+y)*25;X.fillStyle='rgba(255,210,140,.5)';X.beginPath();X.arc(xx,yy,r,0,7);X.fill()});X.restore()}
