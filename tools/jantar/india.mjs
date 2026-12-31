import {geoMercator,geoPath} from 'd3-geo';import * as topo from 'topojson-client';import fs from 'fs';
const w=JSON.parse(fs.readFileSync('node_modules/world-atlas/countries-50m.json'));
const fc=topo.feature(w,w.objects.countries);const ind=fc.features.find(f=>f.properties.name=='India');
const pr=geoMercator().fitExtent([[0,0],[640,700]],ind);const p=geoPath(pr);
const mer=lon=>[pr([lon,6]),pr([lon,37])];
const out={india:p(ind),nbr:fc.features.filter(f=>['Pakistan','Nepal','China','Bangladesh','Myanmar','Bhutan','Sri Lanka'].includes(f.properties.name)).map(f=>p(f)),jai:pr([75.8244,26.9247]),mJ:mer(75.8244),mI:mer(82.5),mirz:pr([82.5,25.15])};
fs.writeFileSync('/home/claude/currentcove-media/tools/jantar/india.js','window.INDIA='+JSON.stringify(out));console.log(out.jai,out.mJ,out.mI)
