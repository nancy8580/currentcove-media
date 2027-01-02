// World-space facade shader for InstancedMesh cities (Hudson / Flight 1549 reel, 1 Jan 2027).
// Usage: import {cityMat} from '../cine3d/lib/city_facade.js';
//   const m=cityMat(THREE,61,'#4a5664','#23364a','#9aa6b2',.3,.7,new THREE.Vector2(36,34)); // glass tower
//   const im=new THREE.InstancedMesh(new THREE.BoxGeometry(1,1,1).translate(0,.5,0),m,N); // scale each instance to w,h,d
// Windows keep their real size on any box scale (UVs come from world position, not the stretched box UVs),
// each instance gets its own window offset, roofs get a plain grey. Set m.emissiveIntensity (0 day, ~0.2-1 night)
// to light a random 35% of windows; at 5+ km lit windows alias into noise, so use point lights (additive Points with
// a hard-core dot texture, size ~60) for city lights in very high shots instead.
function cvs(THREE,w,h,f){const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);const t=new THREE.CanvasTexture(c);t.wrapS=t.wrapT=THREE.RepeatWrapping;t.anisotropy=8;t.colorSpace=THREE.SRGBColorSpace;return t}
function R(a){return()=>{a|=0;a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
export function facade(THREE,seed,base,glass,frame){return cvs(THREE,512,512,(g,w,h)=>{const r=R(seed);g.fillStyle=base;g.fillRect(0,0,w,h);
 for(let i=0;i<9000;i++){const v=r();g.fillStyle=`rgba(${v<.5?0:255},${v<.5?0:255},${v<.5?0:255},${r()*.08})`;g.fillRect(r()*w,r()*h,1+r()*3,1+r()*3)}
 for(let j=0;j<8;j++)for(let i=0;i<8;i++){const v=r();g.fillStyle=glass;g.globalAlpha=.75+v*.25;g.fillRect(i*64+9,j*64+12,46,40);g.globalAlpha=1;g.fillStyle=frame;g.fillRect(i*64+9,j*64+50,46,4)}
 g.fillStyle='rgba(0,0,0,.18)';for(let j=0;j<8;j++)g.fillRect(0,j*64,w,5)})}
export function facadeEm(THREE,seed,lit){const t=cvs(THREE,512,512,(g,w,h)=>{const r=R(seed);g.fillStyle='#000';g.fillRect(0,0,w,h);for(let j=0;j<8;j++)for(let i=0;i<8;i++){if(r()<lit){const v=150+r()*105;g.fillStyle=`rgb(${v},${v*.82},${v*.55})`;g.fillRect(i*64+9,j*64+12,46,40)}}});return t}
export function cityMat(THREE,seed,base,glass,frame,rough,metal,cell){const m=new THREE.MeshStandardMaterial({map:facade(THREE,seed,base,glass,frame),emissiveMap:facadeEm(THREE,seed+9,.35),emissive:0xffffff,emissiveIntensity:0,roughness:rough,metalness:metal});
 m.onBeforeCompile=s=>{s.uniforms.cellS={value:cell};
  s.vertexShader=s.vertexShader.replace('void main() {','varying vec3 vWP;varying vec3 vWN;varying vec3 vIP;\nvoid main() {').replace('#include <worldpos_vertex>','#include <worldpos_vertex>\n vWP=(modelMatrix*instanceMatrix*vec4(transformed,1.)).xyz; vWN=normalize(mat3(modelMatrix*instanceMatrix)*objectNormal); vIP=(modelMatrix*instanceMatrix*vec4(0.,0.,0.,1.)).xyz;');
  s.fragmentShader=s.fragmentShader.replace('void main() {','varying vec3 vWP;varying vec3 vWN;varying vec3 vIP;uniform vec2 cellS;float hh(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}\nvoid main() {')
  .replace('#include <map_fragment>',`vec2 wuv=abs(vWN.x)>.5?vWP.zy:vWP.xy;float roof=step(.5,abs(vWN.y));wuv+=vec2(hh(vIP.xz)*25.6,floor(hh(vIP.zx)*8.)*3.6);vec4 tcol=texture2D(map,wuv/cellS);
   vec3 rc=vec3(.32,.32,.33)*(.75+.5*hh(floor(vWP.xz*.5)));diffuseColor.rgb*=mix(tcol.rgb,rc,roof)*(.8+.4*hh(vIP.xz+3.));`)
  .replace('#include <emissivemap_fragment>',`totalEmissiveRadiance*=texture2D(emissiveMap,wuv/cellS).rgb*(1.-roof)*step(.25,hh(vIP.xz+7.));`)}
 return m}
