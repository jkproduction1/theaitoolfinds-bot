// spin140: ray-traced Earth (one fullscreen shader). Imagery: NASA Blue Marble / Black Marble / topography (public domain).
import * as THREE from 'three';
export const SS = +(new URLSearchParams(location.search).get('ss') || 1.6);
export const D2R = Math.PI / 180;
export function ll(lat, lon, r = 1) { const a = lat * D2R, o = lon * D2R; return new THREE.Vector3(r * Math.cos(a) * Math.sin(o), r * Math.sin(a), r * Math.cos(a) * Math.cos(o)); }
const load = (f, srgb) => new Promise((ok, no) => new THREE.TextureLoader().load(f, t => { t.wrapS = THREE.RepeatWrapping; t.anisotropy = 8; t.colorSpace = THREE.NoColorSpace; t.generateMipmaps = true; t.minFilter = THREE.LinearMipmapLinearFilter; ok(t); }, undefined, no));
const FS = `precision highp float; precision highp sampler2D;
uniform sampler2D tDay,tNight,tTopo,tCloud,tWater; uniform mat4 uInv,uCam; uniform vec3 uSun; uniform vec2 uRes;
uniform float uSpin,uCloudOff,uGreen,uDesert,uDry,uCloud,uB1a,uB2a,uTime,uFade,uExpo; uniform vec4 uB1,uB2,uStorm;uniform float uOff,uPl,uHot,uNightB;uniform sampler2D tPlate;uniform mat3 uRot[7]; out vec4 o;
float h31(vec3 p){p=fract(p*.1031);p+=dot(p,p.zyx+31.32);return fract((p.x+p.y)*p.z);}
float n3(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);
 return mix(mix(mix(h31(i),h31(i+vec3(1,0,0)),f.x),mix(h31(i+vec3(0,1,0)),h31(i+vec3(1,1,0)),f.x),f.y),mix(mix(h31(i+vec3(0,0,1)),h31(i+vec3(1,0,1)),f.x),mix(h31(i+vec3(0,1,1)),h31(i+vec3(1,1,1)),f.x),f.y),f.z);}
float fbm(vec3 p){float a=.5,s=0.;for(int i=0;i<5;i++){s+=a*n3(p);p=p*2.03+7.1;a*=.5;}return s;}
vec2 sph(vec3 ro,vec3 rd,vec3 c,float r){vec3 q=ro-c;float b=dot(q,rd);vec3 k=q-b*rd;float h=r*r-dot(k,k);if(h<0.)return vec2(-1.);h=sqrt(h);return vec2(-b-h,-b+h);}
vec3 lin(vec3 c){return pow(c,vec3(2.2));}
vec2 uvOf(vec3 n){return vec2(atan(n.x,n.z)/6.2831853+.5,asin(clamp(n.y,-1.,1.))/3.14159265+.5);}
vec3 rotY(vec3 p,float a){float c=cos(a),s=sin(a);return vec3(c*p.x+s*p.z,p.y,-s*p.x+c*p.z);}
vec3 T(sampler2D t,vec2 uv,float l){return textureLod(t,uv,l).rgb;}
float box(float x,float a,float b,float w){return smoothstep(a-w,a+w,x)*(1.-smoothstep(b-w,b+w,x));}
float bathy(vec2 uv,float l){vec3 d=T(tDay,uv,l);return clamp(dot(d,vec3(.1,.35,.55))*2.1,0.,1.);}
float hgt(vec2 uv,float l){float w=T(tWater,uv,l+1.).r;float tp=T(tTopo,uv,max(l-1.,0.)).r;float land=tp*1.0;
 return mix(land,mix(land,-.95+bathy(uv,l)*.95,uDry),smoothstep(.25,.75,w));}
// cyclone: x = cloud density, y = lit relief helper. uStorm = centre dir (earth frame) + angular radius
float cyc(vec3 m){float cr=dot(m,uStorm.xyz);if(cr<.9)return 0.;vec3 c=uStorm.xyz,E=normalize(cross(vec3(0,1,0),c)),N=cross(c,E);vec2 p=vec2(dot(m,E),dot(m,N))/uStorm.w*.90;float r=length(p);if(r>1.5)return 0.;
 float th=atan(p.y,p.x)-uTime*.16;float lr=log(r+.02);vec2 q=vec2(cos(th),sin(th));
 // mild shear for the puffy detail, stronger shear only for faint streaks
 float w1=1.05*lr,w2=2.3*lr;vec2 s1=mat2(cos(w1),-sin(w1),sin(w1),cos(w1))*q*r,s2=mat2(cos(w2),-sin(w2),sin(w2),cos(w2))*q*r;
 vec2 wp=s1+.10*vec2(fbm(vec3(s1*5.,1.))-.5,fbm(vec3(s1*5.,6.))-.5);
 float big=fbm(vec3(s1*2.6,2.)),puf=fbm(vec3(wp*9.,4.)),fin=fbm(vec3(wp*30.,8.)),fil=fbm(vec3(p*85.,5.)),str=fbm(vec3(s2*vec2(11.),3.));
 float ph=2.*th+3.9*lr+3.0*(big-.5);float a=.5+.5*cos(ph),b2=.5+.5*cos(3.*th+5.0*lr+4.*(big-.5)+1.);
 float cdo=1.-smoothstep(.20,.58,r+.45*(big-.5));
 float arm=(pow(a,1.3)*.85+pow(b2,2.)*.32)*(1.-smoothstep(.50,1.08,r+.25*(big-.5)));
 float cov=max(cdo*1.12,arm);float body=smoothstep(.34,.86,cov+1.05*(puf-.5)+.42*(fin-.5)+.16*(fil-.5));
 float veil=.42*smoothstep(.30,.70,str+.25*(big-.5))*(1.-smoothstep(.72,1.15,r));
 float d=max(body*(.66+.42*puf+.30*(fin-.3)+.12*(str-.5)),veil);
 float groove=exp(-pow((r-.16-.03*(big-.5))/.022,2.))+.7*exp(-pow((r-.30-.10*(a-.5))/.035,2.))*a;d-=.20*groove*(.5+puf);
 d=mix(d,1.02,(1.-smoothstep(.055,.12,r))*.75);d*=smoothstep(.022,.046,r+.012*(fin-.5));return clamp(d,0.,1.15);}
vec3 surf(vec3 n,vec3 rd,float lod){ // n = world normal, shaded linear colour
 vec3 m0=rotY(n,-uSpin),m=m0;float hit=0.,edge=0.;
 if(uPl>.5){vec3 mm=m0;for(int i=0;i<7;i++){vec3 q=uRot[i]*m0;vec2 u=uvOf(q);if(abs(T(tPlate,u,0.).r*255./30.-float(i))<.5&&T(tWater,u,1.).r<.5){if(hit<.5)mm=q;hit+=1.;}}m=mm;}
 vec2 uv=uvOf(m);float lat=asin(clamp(m.y,-1.,1.))*57.29578,lon=atan(m.x,m.z)*57.29578;
 vec3 raw=T(tDay,uv,lod);vec3 day=lin(raw);float w=smoothstep(.35,.65,T(tWater,uv,lod).r);
 if(uPl>.5){w=hit>.5?0.:1.;if(hit<.5){float bb=fbm(m0*5.);raw=vec3(.030,.065,.16)*(.7+.7*bb);day=lin(raw)*1.6;}}
 float fb=fbm(m*9.),fb2=fbm(m*34.);
 // --- Sahara + Arabia turn green (mask from the real sand colour, so the edges are natural)
 float lum=dot(raw,vec3(.33));float sand=smoothstep(.30,.46,raw.r)*smoothstep(.03,.14,raw.r-raw.b);
 float reg=box(lat+6.*(fb-.5),12.,34.5,2.)*box(lon,-19.,58.,2.);
 float g=sand*reg*(1.-w);float gT=smoothstep(0.,1.,(uGreen*1.5-(1.-fb)*.9)*2.2)*g;
 float fb3=fbm(m*90.);float tx=clamp((dot(raw,vec3(.33))-dot(T(tDay,uv,5.),vec3(.33)))*5.,-1.,1.);
 vec3 veg=mix(vec3(.012,.040,.009),vec3(.095,.110,.030),smoothstep(.30,.75,fb*.45+fb2*.35+fb3*.25-tx*.0))*(.85+.55*tx+.3*(fb3-.5));
 day=mix(day,veg,gT*.95);
 // --- large parts of the Americas dry out (south-east South America + southern North America strongest)
 float am=box(lon,-128.,-33.,2.)*max(box(lat+8.*(fb-.5),-50.,-1.,5.),box(lat+26.*(fb-.5)+6.*(fb2-.5),13.,41.,5.)*.96)*(1.-w);
 am*=1.-.75*box(lat,-9.,7.,4.)*box(lon,-80.,-62.,4.);
 float snow=smoothstep(.62,.8,raw.b);float dT=smoothstep(0.,1.,(uDesert*1.5-(1.-fb)*.9)*2.2)*am*(1.-snow);
 vec3 dst=mix(vec3(.30,.135,.055),vec3(.60,.39,.20),smoothstep(.28,.72,fb*.55+fb2*.35+fb3*.15))*(.80+.75*tx+.35*(fb3-.5)+.25*(fb2-.5));
 day=mix(day,dst,dT*.95);
 if(uPl>.5&&hit>.5){float ht=clamp(uHot*1.5-(1.-fb)*.6,0.,1.)*(1.-smoothstep(52.,66.,abs(asin(m0.y)*57.3)));float fb4=fbm(m*90.);vec3 hs=mix(vec3(.26,.095,.035),vec3(.58,.34,.15),smoothstep(.28,.72,fb*.55+fb2*.45))*(.7+.6*fb4);day=mix(day,hs,ht*.93);
  if(hit>1.5){float rg=1.-abs(2.*fbm(m0*26.)-1.);day=mix(day,mix(vec3(.16,.105,.065),vec3(.60,.55,.50),smoothstep(.72,1.,rg)),.75);}}
 // --- ocean / dry sea floor
 float b=bathy(uv,lod);vec3 sea=day*1.25+vec3(.002,.007,.018);
 vec3 bed=mix(vec3(.052,.036,.026),vec3(.40,.29,.19),pow(b,1.1))*(.78+.5*fb2);
 float dr=smoothstep(0.,1.,uDry*2.4-b*0.-(1.-b)*1.2);
 vec3 alb=mix(day,mix(sea,bed,dr),w);
 // --- relief from height gradient
 vec2 e=vec2(1./2048.,1./1024.)*max(1.,exp2(lod-1.));float cl=max(.15,cos(lat/57.29578));
 float hx=hgt(uv+vec2(e.x,0),lod)-hgt(uv-vec2(e.x,0),lod),hy=hgt(uv+vec2(0,e.y),lod)-hgt(uv-vec2(0,e.y),lod);
 vec3 E=normalize(vec3(m.z,0,-m.x)+1e-5),N=cross(m,E);
 vec3 bn=normalize(m-(E*hx/cl+N*hy)*mix(3.2,3.1,uDry));bn=rotY(bn,uSpin);
 float nl=dot(bn,uSun),n0=dot(n,uSun);float dayF=smoothstep(-.10,.16,n0);
 vec3 warm=mix(vec3(1.25,.55,.26),vec3(1.,.97,.92),smoothstep(-.02,.34,n0));
 if(uPl>.5&&hit>1.5){vec3 z=m0*26.;float a0=fbm(z);vec3 g=vec3(fbm(z+vec3(.12,0,0))-a0,fbm(z+vec3(0,.12,0))-a0,fbm(z+vec3(0,0,.12))-a0);nl=dot(normalize(n-rotY(g,uSpin)*4.),uSun);}if(uPl>.5&&hit<.5)nl=n0;
 vec3 c=alb*max(nl,0.)*warm*3.1*smoothstep(-.06,.05,n0)+alb*vec3(.012,.018,.03)*uNightB;
 // sun glint on water
 vec3 hv=normalize(uSun-rd);float sp=pow(max(dot(n,hv),0.),260.)*.55+pow(max(dot(n,hv),0.),40.)*.13;
 c+=w*(1.-dr)*sp*warm*vec3(1.,.93,.82)*dayF*.9;
 // city lights
 vec3 nr=T(tNight,uv,lod*.6),nq=T(tNight,uv,3.2),nz=T(tNight,uv,5.);float nt=pow(max(max(nr.r,nr.g)-.13,0.)*1.35,1.35)*1.6*smoothstep(-.06,.03,nr.r-nr.b)+pow(max(nq.r-.10,0.),1.4)*.95+pow(max(nz.r-.08,0.),1.3)*.5;{float cell=h31(floor(m*52.))*.55+fbm(m*7.)*.5;float on=1.-smoothstep(0.,.05,uOff*1.25-cell);nt*=on;}c+=nt*mix(vec3(1.,.50,.17),vec3(1.,.80,.50),clamp(nt*.8,0.,1.))*3.6*sqrt(uNightB)*(1.-w)*(uPl>.5?0.:1.)*(1.-smoothstep(-.18,.04,n0));
 // clouds + their shadow
 float stS=0.,stL=1.;vec3 mc=rotY(n,-uSpin-uCloudOff);vec2 uc=uvOf(mc);
 vec3 ms=rotY(normalize(n+uSun*.012),-uSpin-uCloudOff);
 float clr=1.-.75*max(gT*.4,dT);float cd=smoothstep(.16,.92,T(tCloud,uc,lod).r)*uCloud*clr,cs=smoothstep(.16,.92,T(tCloud,uvOf(ms),lod+1.).r)*uCloud*clr;
 if(uStorm.w>0.){vec3 mz=rotY(normalize(n+uSun*.0045),-uSpin);float s0=cyc(m0),s1=cyc(mz),s2=cyc(rotY(normalize(n+uSun*.013),-uSpin));float near=smoothstep(1.35,.85,acos(clamp(dot(m0,uStorm.xyz),-1.,1.))/uStorm.w);cd*=1.-near*.85;cs*=1.-near*.85;stS=s0;stL=clamp(.93-1.9*(s1-s0)-1.6*(s2-s0),.30,1.22);cs=max(cs,s1);}
 c*=1.-.55*cs*dayF;
 vec3 cc=warm*(max(n0,0.)*2.1+.02)*smoothstep(-.08,.06,n0);c=mix(c,cc,cd*.93);if(stS>0.)c=mix(c,cc*vec3(1.,1.,1.02)*stL*mix(.62,1.05,smoothstep(.2,1.,stS)),smoothstep(.10,.62,stS)*.985);
 // aerial haze
 float mu=max(dot(n,-rd),0.);float fr=pow(1.-mu,4.2);
 c=mix(c,vec3(.16,.40,1.)*1.5*dayF*mix(vec3(1.5,.7,.45),vec3(1.),smoothstep(-.02,.3,n0)),clamp(fr*.74+.03,0.,1.)*(.25+.75*dayF));
 return c;}
vec3 bgc(vec3 rd){vec3 c=vec3(.0012,.0016,.003);
 for(int k=0;k<2;k++){float s=k==0?210.:95.;vec3 p=rd*s,i=floor(p);float h=h31(i+float(k)*17.);if(h>.9955){vec3 q=fract(p)-.5-(vec3(h31(i+3.),h31(i+5.),h31(i+9.))-.5)*.5;
  float br=pow(h31(i+11.),5.)*2.4+.10;c+=br*exp(-dot(q,q)*(k==0?55.:150.))*mix(vec3(1.,.8,.6),vec3(.65,.8,1.),h31(i+2.));}}
 float mw=fbm(rd*3.+4.);c+=vec3(.010,.011,.018)*smoothstep(.45,.8,mw)*exp(-pow(dot(rd,normalize(vec3(.35,.75,.3)))*2.6,2.));return c;}
vec3 world(vec3 ro,vec3 rd,float lodb){vec2 e=sph(ro,rd,vec3(0),1.);vec3 c;
 float tc=-dot(ro,rd);vec3 pc=ro+rd*max(tc,0.);float d=length(pc);
 if(e.x>0.){vec3 n=ro+rd*e.x;float mu=max(dot(normalize(n),-rd),.08);c=surf(normalize(n),rd,lodb+clamp(-log2(mu)*.6,0.,3.));}
 else c=bgc(rd);
 // atmosphere limb glow
 float hh=max(d-1.,0.);float s=dot(normalize(pc),uSun);float lit=smoothstep(-.28,.35,s);
 if(e.x<=0.&&tc>0.){float gl=exp(-hh*95.)*.85+exp(-hh*26.)*.10;vec3 ac=mix(vec3(.75,.32,.20),vec3(.22,.50,1.15),smoothstep(-.18,.18,s));c+=ac*gl*lit*1.1;}
 return c;}
vec3 ball(vec3 ro,vec3 rd,vec4 B,float t0,vec3 back){vec3 p=ro+rd*t0,n=(p-B.xyz)/B.w;
 // gentle surface swell
 vec3 q=n*7.+vec3(0,uTime*.35,uTime*.2);float a=n3(q),bx=n3(q+vec3(.15,0,0))-a,by=n3(q+vec3(0,.15,0))-a,bz=n3(q+vec3(0,0,.15))-a;
 vec3 q2=n*22.+uTime*.5;float a2=n3(q2);vec3 g2=vec3(n3(q2+vec3(.15,0,0)),n3(q2+vec3(0,.15,0)),n3(q2+vec3(0,0,.15)))-a2;
 vec3 nn=normalize(n-vec3(bx,by,bz)*.42-g2*.16);
 float mu=max(dot(nn,-rd),0.);float F=.02+.98*pow(1.-mu,5.);
 vec3 r1=refract(rd,nn,.752);vec2 ins=sph(p-nn*1e-4,r1,B.xyz,B.w);float len=max(ins.y,0.);vec3 p2=p+r1*len,n2=-(p2-B.xyz)/B.w;
 vec3 r2=refract(r1,n2,1.33);if(dot(r2,r2)<.01)r2=reflect(r1,n2);
 vec3 tr=world(p2,normalize(r2),1.)*1.5;float L=len/B.w;
 vec3 ab=exp(-L*vec3(1.5,.36,.09));
 float sun=dot(n,uSun);vec3 sc=vec3(.004,.085,.34)*(.12+.62*smoothstep(-.35,1.,sun))*(1.-exp(-L*.8));
 // forward caustic opposite the sun
 float cau=pow(max(dot(normalize(p2-B.xyz),-uSun),0.),5.)*(.6+1.1*a);sc+=vec3(.10,.50,.62)*cau*.55;
 vec3 rf=world(p,reflect(rd,nn),2.5);vec3 hv=normalize(uSun-rd);float sp=pow(max(dot(nn,hv),0.),420.)*14.+pow(max(dot(nn,hv),0.),40.)*.35;
 vec3 c=mix(tr*ab+sc,rf+vec3(.12,.28,.48)*smoothstep(-.4,.6,sun),F)+sp*vec3(1.,.96,.9);
 return c;}
void main(){vec2 u=gl_FragCoord.xy/uRes*2.-1.;vec4 v=uInv*vec4(u,1.,1.);vec3 rd=normalize((uCam*vec4(normalize(v.xyz/v.w),0.)).xyz),ro=(uCam*vec4(0,0,0,1)).xyz;
 vec2 e=sph(ro,rd,vec3(0),1.);float te=e.x>0.?e.x:1e9;
 // texel footprint -> lod
 float lod=clamp(log2(max(length(ro)-1.,.02)*2.*tan(.279)/uRes.y*652.*1.5),0.,5.);
 vec3 c=world(ro,rd,lod);
 for(int k=0;k<2;k++){vec4 B=k==0?uB1:uB2;float al=k==0?uB1a:uB2a;if(al<=.001)continue;
  // soft contact shadow of the ball on the ground
  if(e.x>0.){vec3 pg=ro+rd*e.x;vec3 qq=B.xyz-pg;float bb=dot(qq,uSun);if(bb>0.){float dd=length(qq-uSun*bb);c*=1.-al*.62*(1.-smoothstep(B.w*.72,B.w*1.12,dd));
    float ca=1.-smoothstep(0.,B.w*.42,dd);c+=al*vec3(.10,.30,.40)*ca*ca*ca*.45*(.6+.8*fbm(pg*60.+uTime*.3))*max(dot(normalize(pg),uSun),0.);}}
  vec2 b=sph(ro,rd,B.xyz,B.w);if(b.x>0.&&b.x<te){c=mix(c,ball(ro,rd,B,b.x,c),al);}}
 c*=uExpo*uFade;vec3 x=max(c,0.);x=(x*(2.51*x+.03))/(x*(2.43*x+.59)+.14);x=pow(clamp(x,0.,1.),vec3(1./2.2));
 x+=(h31(vec3(gl_FragCoord.xy,uTime*60.))-.5)/160.;o=vec4(x,1.);}`;
// plate ids painted as lon/lat polygons (0 N.America+Greenland, 1 S.America, 2 Africa, 3 Eurasia, 4 Arabia, 5 Australia+NZ, 6 Antarctica)
const POLY = [[-180, 90, -180, 48, -120, 10, -84, 7, -77.3, 7.6, -70, 14, -50, 25, -40, 55, -10, 72, -8, 90], [-84, 7, -77.3, 7.6, -70, 14, -45, 14, -30, 0, -30, -58, -80, -58, -95, 0], [-30, 40, -10, 36, -5.6, 35.9, 11, 38, 20, 34, 32, 31.6, 33, 28, 43.2, 12.2, 55, 12, 62, -30, 30, -45, -30, -45], [-8, 90, -10, 72, -30, 60, -30, 40, -10, 36, -5.6, 35.9, 11, 38, 20, 34, 32, 31.6, 36, 37, 44, 37, 48.5, 30, 57, 26, 62, 22, 70, -2, 95, -12, 125, -11, 131, -2, 131, 5, 180, 48, 180, 90], [32, 31.6, 33, 28, 43.2, 12.2, 55, 12, 62, 22, 57, 26, 48.5, 30, 44, 37, 36, 37], [95, -12, 125, -11, 131, -2, 131, 5, 180, 5, 180, -56, 95, -56], [-180, -59, 180, -59, 180, -90, -180, -90]];
function plateTex() { const c = document.createElement('canvas'); c.width = 2048; c.height = 1024; const g = c.getContext('2d', { colorSpace: 'srgb' }); g.fillStyle = 'rgb(240,240,240)'; g.fillRect(0, 0, 2048, 1024); POLY.forEach((p, i) => { g.fillStyle = `rgb(${i * 30},${i * 30},${i * 30})`; g.beginPath(); for (let k = 0; k < p.length; k += 2) g.lineTo((p[k] + 180) / 360 * 2048, (90 - p[k + 1]) / 180 * 1024); g.fill(); if (i === 3) { g.fillRect(0, (90 - 73) / 180 * 1024, 11 / 360 * 2048, 9 / 180 * 1024); } }); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.NoColorSpace; t.generateMipmaps = false; t.minFilter = t.magFilter = THREE.NearestFilter; t.wrapS = THREE.RepeatWrapping; return t; }
// inverse rotation that carries a plate from (lat,lon) to (lat2,lon2) with a twist; k = 0..1 progress
export function plateRot(out, rots, k) { const q = new THREE.Quaternion(); for (const [la, lo, an] of rots) q.premultiply(new THREE.Quaternion().setFromAxisAngle(ll(la, lo), an * D2R)); const qk = new THREE.Quaternion().slerp(q, k).invert(); out.setFromMatrix4(new THREE.Matrix4().makeRotationFromQuaternion(qk)); }
export const mv = (la, lo, la2, lo2, tw = 0) => { const a = ll(la, lo), b = ll(la2, lo2), x = a.clone().cross(b), an = Math.atan2(x.length(), a.dot(b)) / D2R; x.normalize(); return [[Math.asin(x.y) / D2R, Math.atan2(x.x, x.z) / D2R, an], [la2, lo2, tw]]; };
export async function makeEarth(renderer) {
  const [day, night, topo, cloud, water] = await Promise.all(['day.jpg', 'night.jpg', 'topo.png', 'clouds.jpg', 'water.png'].map(f => load(f)));
  const U = { tDay: day, tNight: night, tTopo: topo, tCloud: cloud, tWater: water, uInv: new THREE.Matrix4(), uCam: new THREE.Matrix4(), uSun: new THREE.Vector3(-.5, .3, .8).normalize(), uRes: new THREE.Vector2(1080 * SS, 1920 * SS),
    uSpin: 0, uCloudOff: 0, uGreen: 0, uDesert: 0, uDry: 0, uCloud: 1, uB1a: 0, uB2a: 0, uTime: 0, uOff: 0, uPl: 0, uHot: 0, uNightB: 1, uStorm: new THREE.Vector4(0, 0, 1, 0), tPlate: plateTex(), uRot: Array.from({ length: 7 }, () => new THREE.Matrix3()), uFade: 1, uExpo: 1, uB1: new THREE.Vector4(9, 9, 9, .1), uB2: new THREE.Vector4(9, 9, 9, .1) };
  const uni = {}; for (const k in U) uni[k] = { value: U[k] };
  const mat = new THREE.RawShaderMaterial({ glslVersion: THREE.GLSL3, uniforms: uni, vertexShader: 'in vec3 position;void main(){gl_Position=vec4(position.xy,0.,1.);}', fragmentShader: FS, depthTest: false, depthWrite: false, toneMapped: false });
  const quad = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), mat); quad.frustumCulled = false; const sc = new THREE.Scene(); sc.add(quad);
  renderer.setPixelRatio(SS); renderer.setSize(1080, 1920);
  const dc = new THREE.Camera();
  return { u: uni, mat, draw(cam, t) { cam.updateMatrixWorld(); uni.uInv.value.copy(cam.projectionMatrixInverse); uni.uCam.value.copy(cam.matrixWorld); uni.uTime.value = t; renderer.render(sc, dc); } };
}
export const CAPCSS = `
.cap{position:absolute;left:60px;right:60px;top:215px;text-align:center;color:#fff;font-weight:800;font-size:76px;line-height:1.14;letter-spacing:-2px;opacity:0;text-shadow:0 2px 6px rgba(0,0,0,.55),0 6px 44px rgba(0,0,0,.85)}
.hb{color:#ffd23f}
canvas{width:1080px!important;height:1920px!important}
#ov::before{content:"";position:absolute;left:0;right:0;top:0;height:620px;background:linear-gradient(180deg,rgba(0,2,8,.62) 0%,rgba(0,2,8,.58) 58%,rgba(0,2,8,0) 100%)}
#note{position:absolute;left:50%;transform:translateX(-50%);white-space:nowrap;top:1540px;padding:7px 18px;border-radius:12px;background:rgba(0,3,9,.55);text-align:center;font-family:"JetBrains Mono",monospace;font-size:26px;color:#fff;text-shadow:0 0 4px #000,0 1px 6px #000,0 0 18px #000}
@font-face{font-family:Inter;font-weight:800;src:url(inter-latin-800-normal.woff2)}@font-face{font-family:Inter;font-weight:600;src:url(inter-latin-600-normal.woff2)}@font-face{font-family:"JetBrains Mono";src:url(jetbrains-mono-latin-400-normal.woff2)}`;
