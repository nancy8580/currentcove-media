import {geoMercator,geoPath} from 'd3-geo';import * as topo from 'topojson-client';import fs from 'fs';
const w=JSON.parse(fs.readFileSync('node_modules/world-atlas/countries-50m.json'));
const fc=topo.feature(w,w.objects.countries);const ind=fc.features.find(f=>f.properties.name=='India');
const pr=geoMercator().fitExtent([[0,0],[640,700]],ind);const p=geoPath(pr);
const out={india:p(ind),nbr:fc.features.filter(f=>['Pakistan','Nepal','China','Bangladesh','Myanmar','Bhutan','Sri Lanka'].includes(f.properties.name)).map(f=>p(f)),u:pr([77.772,23.537]),d:pr([77.1855,28.5245]),b:pr([77.41,23.26])};
fs.writeFileSync('india.js','window.INDIA='+JSON.stringify(out));console.log(out.u,out.d,out.india.length)
