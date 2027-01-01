// Stateless GPU particle pools (1 Jan 2027, Basantar tank reel). Deterministic from t, so stills == video frames.
// Usage:
//   import {makeParticles} from './particles.js';
//   const P=makeParticles(THREE,scene);            // P.SMOKE (normal blend, fbm sprite), P.FIRE (additive)
//   each frame: P.begin(); P.column(x,y,z,t,...); P.flames(...); P.burst(...); P.sparks(...); P.end(scene.fog, cam, H)
// Per-particle size (world units), colour and alpha; manual exp2 fog so smoke fades with the scene.
// Lessons: mean sprite alpha must be ~0.17+ or smoke is invisible; keep set dressing inside the portrait view cone.
export function makeParticles(THREE,scene,{nSmoke=3200,nFire=2000}={}){
 const cl=x=>Math.min(1,Math.max(0,x)),lerp=(a,b,k)=>a+(b-a)*k,sst=(a,b,x)=>{x=cl((x-a)/(b-a));return x*x*(3-2*x)};
 const hsh=(x,y)=>{const s=Math.sin(x*127.1+y*311.7)*43758.5453;return s-Math.floor(s)};
 const vn=(x,y)=>{const i=Math.floor(x),j=Math.floor(y),f=x-i,g=y-j,u=f*f*(3-2*f),v=g*g*(3-2*g);return lerp(lerp(hsh(i,j),hsh(i+1,j),u),lerp(hsh(i,j+1),hsh(i+1,j+1),u),v)};
 const fbm=(x,y)=>{let a=0,m=.5,s=1;for(let i=0;i<5;i++){a+=vn(x*s,y*s)*m;s*=2.03;m*=.5}return a};
 const SMK=(()=>{const s=256,c=document.createElement('canvas');c.width=c.height=s;const g=c.getContext('2d'),im=g.createImageData(s,s);for(let y=0;y<s;y++)for(let x=0;x<s;x++){const dx=(x-128)/128,dy=(y-128)/128,d=Math.sqrt(dx*dx+dy*dy);const n=fbm(x/38+3,y/38+7);const f=cl((1-d)*1.5);const a=Math.pow(f,1.3)*cl(.25+(n-.3)*2.2);const i=(y*s+x)*4;im.data[i]=im.data[i+1]=im.data[i+2]=255;im.data[i+3]=Math.floor(a*255)}g.putImageData(im,0,0);return new THREE.CanvasTexture(c)})();
 const DOT=(()=>{const c=document.createElement('canvas');c.width=c.height=128;const g=c.getContext('2d');const gr=g.createRadialGradient(64,64,0,64,64,64);gr.addColorStop(0,'rgba(255,255,255,1)');gr.addColorStop(.15,'rgba(255,255,255,.6)');gr.addColorStop(.5,'rgba(255,255,255,.12)');gr.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=gr;g.fillRect(0,0,128,128);return new THREE.CanvasTexture(c)})();
 function pSys(n,map,add){const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.BufferAttribute(new Float32Array(n*3),3));g.setAttribute('col',new THREE.BufferAttribute(new Float32Array(n*4),4));g.setAttribute('sz',new THREE.BufferAttribute(new Float32Array(n),1));
  const m=new THREE.ShaderMaterial({transparent:true,depthWrite:false,blending:add?THREE.AdditiveBlending:THREE.NormalBlending,uniforms:{map:{value:map},fogD:{value:0},fogC:{value:new THREE.Color()},sH:{value:1000}},
   vertexShader:`attribute float sz;attribute vec4 col;varying vec4 vC;varying float vF;uniform float fogD,sH;void main(){vec4 mv=modelViewMatrix*vec4(position,1.);gl_Position=projectionMatrix*mv;gl_PointSize=min(900.,sz*sH/max(.1,-mv.z));vC=col;float d=length(mv.xyz)*fogD;vF=exp(-d*d);}`,
   fragmentShader:add?`uniform sampler2D map;varying vec4 vC;varying float vF;void main(){vec4 t=texture2D(map,gl_PointCoord);gl_FragColor=vec4(vC.rgb*t.a*vC.a*vF,1.);}`:`uniform sampler2D map;uniform vec3 fogC;varying vec4 vC;varying float vF;void main(){vec4 t=texture2D(map,gl_PointCoord);gl_FragColor=vec4(mix(fogC,vC.rgb,vF),t.a*vC.a);}`});
  const p=new THREE.Points(g,m);p.frustumCulled=false;p.renderOrder=5;scene.add(p);return{p,g,m,n,k:0}}
 const SMOKE=pSys(nSmoke,SMK,false),FIRE=pSys(nFire,DOT,true);
 const put=(s,x,y,z,size,r,g,b,a)=>{if(s.k>=s.n)return;const i=s.k++;s.g.attributes.position.array.set([x,y,z],i*3);s.g.attributes.col.array.set([r,g,b,a],i*4);s.g.attributes.sz.array[i]=size};
 const P={SMOKE,FIRE,put,tint:{r:.2,g:.19,b:.18},
  begin(){SMOKE.k=0;FIRE.k=0},
  end(fog,cam,H){for(const s of[SMOKE,FIRE]){const a=s.g.attributes.col.array;for(let i=s.k;i<s.n;i++)a[i*4+3]=0;for(const k of['position','col','sz'])s.g.attributes[k].needsUpdate=true;s.g.setDrawRange(0,Math.max(s.k,1));s.m.uniforms.fogD.value=fog?fog.density:0;if(fog)s.m.uniforms.fogC.value.copy(fog.color);s.m.uniforms.sH.value=cam.projectionMatrix.elements[5]*H/2}},
  // continuous rising column (burning vehicle): n particles, life seconds, dark 0..1, wind [x,0,z], big = size scale
  column(x,y,z,t,n,life,seed,dark=1,wind=[2.2,0,.6],big=1){const T=P.tint;for(let j=0;j<n;j++){const ph=hsh(j,seed);const age=((t+ph*life)%life+life)%life;const k=age/life;const r1=hsh(j,seed+1)-.5,r2=hsh(j,seed+2)-.5;
   const a=sst(0,.08,k)*(1-sst(.55,1,k))*.92;const c=lerp(.06,.24,k)*dark;put(SMOKE,x+wind[0]*age+r1*(1.5+age*.9),y+age*(2.2+hsh(j,seed+3)*1.6)*big,z+wind[2]*age+r2*(1.5+age*.9),(1.6+age*1.5)*big,c+T.r*.3*k,c*.96+T.g*.3*k,c*.92+T.b*.3*k,a)}},
  flames(x,y,z,t,n,seed,s=1){for(let j=0;j<n;j++){const ph=hsh(j,seed);const life=.7+ph*.5;const age=((t+ph*3)%life);const k=age/life;put(FIRE,x+(hsh(j,seed+1)-.5)*1.4*s,y+age*2.6*s,z+(hsh(j,seed+2)-.5)*1.2*s,(1.5-k)*1.3*s,1,.45+.2*(1-k),.12,(1-k)*.9)}},
  // one-shot puff (muzzle blast / impact) at time t0 along dir
  burst(x,y,z,t,t0,n,seed,dir,spd,life,size,grey,a0=.7){const age=t-t0;if(age<0||age>life)return;for(let j=0;j<n;j++){const sp=spd*(.35+hsh(j,seed+3)*.9);const e=1-Math.exp(-age*2.2);const r1=hsh(j,seed)-.5,r2=hsh(j,seed+1)-.5,r3=hsh(j,seed+2)-.5;const k=age/life;
   put(SMOKE,x+(dir[0]*sp+r1*spd*.8)*e,y+(dir[1]*sp+Math.abs(r2)*spd*.5)*e+age*.6,z+(dir[2]*sp+r3*spd*.8)*e,size*(.5+k*2.2+hsh(j,seed+4)*.5),grey,grey*.97,grey*.92,a0*(1-k)*sst(0,.04,age))}},
  sparks(x,y,z,t,t0,n,seed,spd=9){const age=t-t0;if(age<0||age>1.1)return;for(let j=0;j<n;j++){const sp=spd*(.4+hsh(j,seed+3));const k=age/(.5+hsh(j,seed+4)*.6);if(k>1)continue;put(FIRE,x+(hsh(j,seed)-.5)*sp*age,y+hsh(j,seed+1)*sp*age-4.9*age*age,z+(hsh(j,seed+2)-.5)*sp*age,.18,1,.7,.35,1-k)}}};
 return P}
