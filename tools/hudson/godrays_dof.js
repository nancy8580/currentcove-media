// Reusable post passes from the Jantar Mantar reel (31 Dec 2026).
// Usage: import {makeGodRays,makeDOF} from '../cine3d/lib/godrays_dof.js'  (copy next to your page if import paths differ)
// comp.addPass(RenderPass) -> DOF -> god rays -> bloom -> afterimage -> OutputPass -> grade
import {Vector2} from 'three';
import {ShaderPass} from 'three/addons/postprocessing/ShaderPass.js';
import {BokehPass} from 'three/addons/postprocessing/BokehPass.js';
// Screen-space god rays: march 30 samples from each pixel toward the sun's screen position, add bright (linear HDR) pixels.
// Each frame: project the sun sprite; if -1<z<1 set pass.uniforms.sun = (x, y) in 0..1 uv, else pass.enabled=false.
// str ~1.2-2.8, thr ~0.7-1.0 (input is linear HDR before OutputPass). Costs ~+20% per frame; enable only when the sun is near frame.
export function makeGodRays(){return new ShaderPass({uniforms:{tDiffuse:{value:null},sun:{value:new Vector2(.5,.5)},str:{value:0},thr:{value:.9}},
 vertexShader:`varying vec2 vUv;void main(){vUv=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`,
 fragmentShader:`uniform sampler2D tDiffuse;uniform vec2 sun;uniform float str,thr;varying vec2 vUv;void main(){vec4 b=texture2D(tDiffuse,vUv);vec2 d=(sun-vUv)/30.;vec2 p=vUv;float dec=1.;vec3 acc=vec3(0.);for(int i=0;i<30;i++){p+=d;vec3 c=texture2D(tDiffuse,clamp(p,0.,1.)).rgb;float l=dot(c,vec3(.3,.59,.11));acc+=c*max(l-thr,0.)*dec;dec*=.94;}gl_FragColor=vec4(b.rgb+acc*str/30.,b.a);}`})}
// Depth of field with rack focus: BokehPass renders scene depth again (2x cost) so enable it only on close-ups.
// focus = camera-to-subject distance in world units; macro shots ~0.5-2 m: aperture .002-.007, maxblur .008-.016.
// Rack focus: lerp focus between two subject distances with an eased 0.7 s ramp on a spoken word.
export function makeDOF(scene,cam){const b=new BokehPass(scene,cam,{focus:2,aperture:.004,maxblur:.012});b.enabled=false;
 b.set=(on,f,ap=.004,mb=.012)=>{b.enabled=on;if(on){b.uniforms.focus.value=f;b.uniforms.aperture.value=ap;b.uniforms.maxblur.value=mb}};return b}
