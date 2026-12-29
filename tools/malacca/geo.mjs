import * as topo from 'topojson-client';import fs from 'fs';
const w=JSON.parse(fs.readFileSync('node_modules/world-atlas/countries-10m.json'));
const fc=topo.feature(w,w.objects.countries);
const B=[86,-6,112,18];const LON0=98,LAT0=5,K=60,CS=Math.cos(5*Math.PI/180);
const P=([lo,la])=>[+((lo-LON0)*K*CS).toFixed(2),+(-(la-LAT0)*K).toFixed(2)];
const out=[];
for(const f of fc.features){const g=f.geometry;if(!g)continue;const polys=g.type=='Polygon'?[g.coordinates]:g.coordinates;
 for(const poly of polys){const r=poly[0];let x0=1e9,x1=-1e9,y0=1e9,y1=-1e9;for(const[a,b]of r){x0=Math.min(x0,a);x1=Math.max(x1,a);y0=Math.min(y0,b);y1=Math.max(y1,b)}
  if(x1<B[0]||x0>B[2]||y1<B[1]||y0>B[3])continue;
  const s=[];let last=null;for(const p of r){if(last&&Math.hypot(p[0]-last[0],p[1]-last[1])<0.025)continue;s.push(P(p));last=p}
  if(s.length>=3)out.push({n:f.properties.name,r:s})}}
const pts={indira:P([93.826,6.781]),rondo:P([95.1125,6.075]),sing:P([103.82,1.29]),phil:P([103.8,1.18]),kl:P([101.69,3.14]),penang:P([100.33,5.41]),medan:P([98.67,3.59]),colombo:P([79.86,6.93]),banda:P([95.32,5.55])};
fs.writeFileSync('geo.js','window.GEO='+JSON.stringify({polys:out,pts}));
console.log(out.length,out.reduce((a,b)=>a+b.r.length,0),[...new Set(out.map(o=>o.n))].join(','));console.log(pts)
