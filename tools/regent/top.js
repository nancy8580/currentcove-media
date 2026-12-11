// Current Cove Files #98 — The Regent diamond: Kollur mine -> Pitt -> the Regent -> 1792 theft -> Napoleon -> left behind in the 2025 Louvre heist — "gem vault" style.
import {geoMercator,geoPath} from 'd3-geo';
import * as topo from 'topojson-client'; import W from '../geo/world.js';
const LANDF=topo.feature(W,W.objects.land);const CTRY=topo.feature(W,W.objects.countries).features;
const IN_=CTRY.find(f=>f.id==='356');
const C=document.getElementById('c'),X=C.getContext('2d');
const GOLD='#ffcf6a',CRE='#f4efe0',CH='#dff4ff',AMB='#ffcf6a',RD='#ff4a3a',ICE='#bfe8ff',FIRE='#ffb14a',CY='#8fe6ff',SN='#fff8e8',BL='#7fb4ff',OL='#a8c070',SAND='#e3c27a',GRN='#8ff09a',CHALK='#eaf6ff',ORG='#ff9a3c',VIO='#c9a6ff';
const cl=x=>Math.min(1,Math.max(0,x)),ease=x=>{x=cl(x);return 1-Math.pow(1-x,3)},eio=x=>{x=cl(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2},
 back=x=>{x=cl(x);const c=1.6;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)},lerp=(a,b,k)=>a+(b-a)*k;
let rs=977;const rnd=()=>{rs=(rs*16807)%2147483647;return rs/2147483647};
const IMG={};["hero","fort","garde","gallery"].forEach(n=>{const i=new Image();i.src='media/'+n+'.jpg';IMG[n]=i});
const has=k=>IMG[k]&&IMG[k].naturalWidth>0;
// background: gem vault — sapphire-black gradient, faint facet lattice, gold dust, engraved labels
const bg=document.createElement('canvas');bg.width=1480;bg.height=2320;{const g=bg.getContext('2d');const gr=g.createLinearGradient(0,0,0,2320);gr.addColorStop(0,'#060a1c');gr.addColorStop(.5,'#0a1230');gr.addColorStop(1,'#04060f');g.fillStyle=gr;g.fillRect(0,0,1480,2320);
 for(let i=0;i<26;i++){const x=rnd()*1480,y=rnd()*2320,r=200+rnd()*300;const rg=g.createRadialGradient(x,y,0,x,y,r);rg.addColorStop(0,`rgba(${60+rnd()*60|0},${80+rnd()*60|0},200,.10)`);rg.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=rg;g.fillRect(x-r,y-r,2*r,2*r)}
 g.strokeStyle='rgba(191,232,255,.05)';g.lineWidth=1.2;const s=120;for(let y=-s;y<2320+s;y+=s*.866){for(let x=-s;x<1480+s;x+=s){const o=(Math.round(y/(s*.866))%2)*s/2;g.beginPath();g.moveTo(x+o,y);g.lineTo(x+o+s,y);g.lineTo(x+o+s/2,y+s*.866);g.closePath();g.stroke()}}
 g.font='26px AN';for(let i=0;i<16;i++){g.fillStyle='rgba(255,207,106,.05)';g.save();g.translate(rnd()*1400,rnd()*2300);g.rotate((rnd()-.5)*.3);g.fillText(['GOLCONDA','140.64 CT','KOLLUR','LE RÉGENT','CROWN JEWELS','1698','LOT 1717'][i%7],0,0);g.restore()}
 for(let i=0;i<120;i++){g.fillStyle=`rgba(255,220,150,${.03+rnd()*.07})`;g.beginPath();g.arc(rnd()*1480,rnd()*2320,1+rnd()*3,0,7);g.fill()}}
