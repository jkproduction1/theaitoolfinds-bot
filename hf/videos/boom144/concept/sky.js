// saturn141: fullscreen shader helper + shared GLSL
import * as THREE from 'three';
export const SS = +(new URLSearchParams(location.search).get('ss') || 1.5);
export const GL = `precision highp float;precision highp sampler2D;uniform vec2 uRes;uniform float uT,uFade,uExpo;uniform mat4 uInv,uCam;uniform vec3 uSun;out vec4 o;
float h31(vec3 p){p=fract(p*.1031);p+=dot(p,p.zyx+31.32);return fract((p.x+p.y)*p.z);}
float n3(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(mix(h31(i),h31(i+vec3(1,0,0)),f.x),mix(h31(i+vec3(0,1,0)),h31(i+vec3(1,1,0)),f.x),f.y),mix(mix(h31(i+vec3(0,0,1)),h31(i+vec3(1,0,1)),f.x),mix(h31(i+vec3(0,1,1)),h31(i+vec3(1,1,1)),f.x),f.y),f.z);}
float fbm(vec3 p){float a=.5,s=0.;for(int i=0;i<5;i++){s+=a*n3(p);p=p*2.03+7.1;a*=.5;}return s;}
float fbm3(vec3 p){float a=.5,s=0.;for(int i=0;i<3;i++){s+=a*n3(p);p=p*2.13+7.1;a*=.5;}return s;}
vec2 sph(vec3 ro,vec3 rd,vec3 c,float r){vec3 q=ro-c;float b=dot(q,rd);vec3 k=q-b*rd;float h=r*r-dot(k,k);if(h<0.)return vec2(-1.);h=sqrt(h);return vec2(-b-h,-b+h);}
vec3 lin(vec3 c){return pow(c,vec3(2.2));}
vec2 uvOf(vec3 n){return vec2(atan(n.x,n.z)/6.2831853+.5,asin(clamp(n.y,-1.,1.))/3.14159265+.5);}
vec3 rotY(vec3 p,float a){float c=cos(a),s=sin(a);return vec3(c*p.x+s*p.z,p.y,-s*p.x+c*p.z);}
vec3 bgc(vec3 rd){vec3 c=vec3(.0010,.0013,.0026);for(int k=0;k<2;k++){float s=k==0?210.:95.;vec3 p=rd*s,i=floor(p);float h=h31(i+float(k)*17.);if(h>.9955){vec3 q=fract(p)-.5-(vec3(h31(i+3.),h31(i+5.),h31(i+9.))-.5)*.5;c+=(pow(h31(i+11.),5.)*2.4+.10)*exp(-dot(q,q)*(k==0?55.:150.))*mix(vec3(1.,.8,.6),vec3(.65,.8,1.),h31(i+2.));}}return c;}
void ray(out vec3 ro,out vec3 rd){vec2 u=gl_FragCoord.xy/uRes*2.-1.;vec4 v=uInv*vec4(u,1.,1.);rd=normalize((uCam*vec4(normalize(v.xyz/v.w),0.)).xyz);ro=(uCam*vec4(0,0,0,1)).xyz;}
void fin(vec3 c){c*=uExpo*uFade;c=max(c,0.);c=(c*(2.51*c+.03))/(c*(2.43*c+.59)+.14);c=pow(clamp(c,0.,1.),vec3(1./2.2));c+=(h31(vec3(gl_FragCoord.xy,uT*60.))-.5)/130.;o=vec4(c,1.);}
`;
export const tex = f => new Promise((ok, no) => new THREE.TextureLoader().load(f, t => { t.wrapS = THREE.RepeatWrapping; t.colorSpace = THREE.NoColorSpace; t.anisotropy = 8; ok(t); }, undefined, no));
export function pass(renderer, body, extra = {}, transparent = false) {
  const uni = { uRes: { value: new THREE.Vector2(1080 * SS, 1920 * SS) }, uT: { value: 0 }, uFade: { value: 1 }, uExpo: { value: 1 }, uInv: { value: new THREE.Matrix4() }, uCam: { value: new THREE.Matrix4() }, uSun: { value: new THREE.Vector3(-.6, .3, .7).normalize() } }; for (const k in extra) uni[k] = { value: extra[k] };
  const m = new THREE.RawShaderMaterial({ glslVersion: THREE.GLSL3, uniforms: uni, vertexShader: 'in vec3 position;void main(){gl_Position=vec4(position.xy,0.,1.);}', fragmentShader: GL + body, depthTest: false, depthWrite: false, transparent, toneMapped: false });
  const q = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), m); q.frustumCulled = false; const s = new THREE.Scene(); s.add(q); const c = new THREE.Camera();
  return { u: uni, draw(cam, t) { cam.updateMatrixWorld(); uni.uInv.value.copy(cam.projectionMatrixInverse); uni.uCam.value.copy(cam.matrixWorld); uni.uT.value = t; renderer.render(s, c); } };
}
