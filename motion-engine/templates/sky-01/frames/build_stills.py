"""Sky Keynote #4 — SKY TEST (unofficial Framer spec ad, template sky-01). 2 stills, 1 s each.
Everything is drawn in code: WebGL fragment shader for sky / volumetric-looking cumulus (billow fbm + self-shadowing toward the sun,
several depth layers with haze) and the grassy hill (procedural blades + rim light). Laptop and prompt bar = HTML/CSS (our own
generic design, no Apple logo). No photos, no stock, no AI images.
Render: python3 build_stills.py && cd s && npx -y hyperframes@0.8.192 snapshot --at 0.5,1.5 ; python3 sheet.py
"""
from pathlib import Path

HERE = Path(__file__).parent / "s"

FRAG = r"""
precision highp float;
uniform vec2 R; uniform float MODE; uniform float SEED;
float h(vec2 p){ p=fract(p*vec2(123.34,456.21)); p+=dot(p,p+45.32); return fract(p.x*p.y); }
float vn(vec2 p){ vec2 i=floor(p), f=fract(p); vec2 u=f*f*f*(f*(f*6.-15.)+10.);
  return mix(mix(h(i),h(i+vec2(1,0)),u.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),u.x),u.y); }
float fbm(vec2 p){ float a=.5,s=0.; mat2 m=mat2(1.6,1.2,-1.2,1.6); for(int i=0;i<6;i++){ s+=a*vn(p); p=m*p+vec2(3.1,1.7); a*=.5;} return s; }
float billow(vec2 p){ float a=.5,s=0.; mat2 m=mat2(1.6,1.2,-1.2,1.6); for(int i=0;i<6;i++){ s+=a*abs(vn(p)*2.-1.); p=m*p+vec2(5.3,2.9); a*=.5;} return s; }
// cloud density for one layer: cumulus heaps (soft metaballs on a base line) eroded by fbm
float dens(vec2 p, float base, float top, float scale, float cover, float seed){
  float H=top-base, d=0.;
  for(int i=0;i<9;i++){
    float fi=float(i);
    float cx=h(vec2(fi*1.37+seed,seed*3.1))*2.6-.8;
    float r=H*(.45+.75*h(vec2(fi+seed*5.,2.7)));
    vec2 c=vec2(cx, base+r*.55);
    vec2 q=(p-c)/vec2(r*1.35,r);
    d=max(d,1.-dot(q,q));
  }
  vec2 w=vec2(fbm(p*scale*2.+seed),fbm(p*scale*2.+seed+3.3));
  float n=fbm(p*scale*3.2+w*.9+seed*2.);
  float b=1.-billow(p*scale*6.+w);
  d=d+ (n-.5)*.9 + (b-.5)*.35 - cover;
  d*=smoothstep(base-.01,base+.035,p.y+ (n-.5)*.02);   // flat-ish bottoms
  return clamp(d*2.4,0.,1.);
}
vec3 sky(vec2 uv){
  vec3 top=vec3(.17,.42,.86), mid=vec3(.38,.63,.95), hor=vec3(.80,.89,.98);
  float y=uv.y;
  vec3 c=mix(hor,mid,smoothstep(.0,.55,y)); c=mix(c,top,smoothstep(.5,1.,y));
  vec2 sun=vec2(.80,.95); float sd=length((uv-sun)*vec2(R.x/R.y,1.));
  c+=vec3(1.,.93,.80)*(.30*exp(-sd*7.)+.18*exp(-sd*1.8));
  return c;
}
vec4 cloudLayer(vec2 uv, float base, float top, float scale, float cover, float seed, float haze, float aspect){
  vec2 p=vec2(uv.x*aspect,uv.y);
  float d=dens(p,base,top,scale,cover,seed);
  if(d<=0.001) return vec4(0.);
  // self shadow: march a few steps toward the sun (up-right)
  vec2 L=normalize(vec2(.35,1.))*.022;
  float occ=0.; for(int i=1;i<=5;i++){ occ+=dens(p+L*float(i),base,top,scale,cover,seed); }
  occ/=5.;
  float lit=exp(-occ*2.3);
  float edge=1.-smoothstep(.0,.35,d); // silver lining at thin edges
  vec3 shade=vec3(.62,.71,.86), white=vec3(1.,.99,.97);
  vec3 col=mix(shade,white,lit)+vec3(1.,.97,.9)*edge*.18*lit;
  col=mix(col,vec3(.80,.88,.98),haze);
  return vec4(col, smoothstep(0.,.35,d));
}
void main(){
  vec2 uv=gl_FragCoord.xy/R; float asp=R.x/R.y;
  vec3 c=sky(uv);
  if(MODE<.5){
    // T1: cloud world, laptop floats above a cloud bank in the lower half
    vec4 l;
    l=cloudLayer(uv,.58,.72,1.2,.55,1.+SEED,.55,asp); c=mix(c,l.rgb,l.a*.8);   // far small heaps
    l=cloudLayer(uv,.70,.84,1.6,.60,5.+SEED,.45,asp); c=mix(c,l.rgb,l.a*.6);   // high
    l=cloudLayer(uv,.40,.60,1.3,.42,2.+SEED,.28,asp); c=mix(c,l.rgb,l.a*.95);  // mid
    l=cloudLayer(uv,.12,.40,1.0,.36,3.+SEED,.06,asp); c=mix(c,l.rgb,l.a);      // near bank (laptop sits on it)
    l=cloudLayer(uv,-.30,.10,.85,.38,4.+SEED,.0,asp); c=mix(c,l.rgb,l.a);       // foreground heaps (break up)
  } else {
    // T2: grassy hill under the sky, a few clouds behind
    vec4 l;
    l=cloudLayer(uv,.50,.66,1.2,.50,7.+SEED,.50,asp); c=mix(c,l.rgb,l.a*.85);
    l=cloudLayer(uv,.62,.78,1.6,.58,9.+SEED,.40,asp); c=mix(c,l.rgb,l.a*.6);
    l=cloudLayer(uv,.38,.56,1.3,.45,8.+SEED,.22,asp); c=mix(c,l.rgb,l.a*.95);
    float x=(uv.x-.5)*asp;
    float crest=.43-x*x*.95;                                     // dome
    float px=gl_FragCoord.x;
    float bl=pow(vn(vec2(px*.30,3.)),2.)*.6+pow(vn(vec2(px*.09,9.)),2.)*.9; // blade fringe
    float edge=crest+bl*.010;
    float dy=edge-uv.y;
    if(dy>0.){
      float depth=clamp(dy/.45,0.,1.);
      vec3 g=mix(vec3(.20,.46,.12),vec3(.06,.20,.05),depth);
      c=mix(c,g,smoothstep(0.,.002,dy));
    } else {
      c+=vec3(1.,.98,.85)*exp(dy*55.)*.10;
    }
  }
  // grain 2 %
  float gr=h(gl_FragCoord.xy+SEED*31.)-.5; c+=gr*.035;
  // gentle vignette
  vec2 v=uv-.5; c*=1.-dot(v,v)*.25;
  gl_FragColor=vec4(c,1.);
}
"""

CSS = r"""
@font-face{font-family:Geist;src:url(assets/geist-latin-400-normal.woff2) format('woff2');font-weight:400}
@font-face{font-family:Geist;src:url(assets/geist-latin-500-normal.woff2) format('woff2');font-weight:500}
html,body{margin:0;background:#9cc3f0}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:Geist,Inter,system-ui,sans-serif}
.sc{position:absolute;inset:0;opacity:0}
canvas{position:absolute;inset:0;width:1080px;height:1920px}
/* laptop (generic, our own) */
.lap{position:absolute;left:50%;top:640px;width:760px;transform:translateX(-50%);perspective:2200px}
.scr{position:relative;width:760px;height:488px;margin:0 auto;border-radius:30px 30px 10px 10px;
 background:linear-gradient(160deg,#2a2d33,#0c0d10 60%,#1b1d22);padding:20px 20px 30px;box-sizing:border-box;
 transform:rotateX(14deg);transform-origin:50% 100%;
 box-shadow:0 2px 0 rgba(255,255,255,.25) inset,0 0 0 2px #9aa1ab,0 30px 60px -20px rgba(20,40,80,.35)}
.disp{position:absolute;inset:20px 20px 30px;border-radius:12px;overflow:hidden;
 background:linear-gradient(180deg,#fbfcfe 0%,#eef3fa 100%);box-shadow:0 0 60px rgba(210,230,255,.7)}
.disp .nav{position:absolute;left:28px;right:28px;top:22px;height:14px;display:flex;gap:12px}
.disp .nav i{display:block;height:10px;border-radius:5px;background:#dfe6f0}
.disp .hero{position:absolute;left:28px;top:80px;width:300px}
.disp .hero b{display:block;height:22px;border-radius:6px;background:#d6dfeb;margin-bottom:12px}
.disp .card{position:absolute;right:28px;top:76px;width:300px;height:190px;border-radius:14px;
 background:linear-gradient(135deg,#dbe8fb,#eaf0fa);box-shadow:0 10px 24px -12px rgba(60,90,140,.35)}
.disp .shine{position:absolute;inset:0;background:linear-gradient(115deg,rgba(255,255,255,0) 30%,rgba(255,255,255,.55) 42%,rgba(255,255,255,0) 54%)}
.cam{position:absolute;left:50%;top:7px;width:7px;height:7px;margin-left:-3.5px;border-radius:50%;background:#2c3138}
.deck{position:relative;width:860px;height:150px;margin:-6px auto 0;transform:rotateX(68deg);transform-origin:50% 0;border-radius:18px;
 background:linear-gradient(180deg,#e9ecf0,#cdd2d9);box-shadow:0 1px 0 #fff inset}
.deck .kb{position:absolute;left:70px;right:70px;top:16px;height:78px;border-radius:8px;background:repeating-linear-gradient(90deg,#c3c8cf 0 34px,#d7dbe0 34px 38px),#c9ced5;opacity:.7}
.deck .tp{position:absolute;left:50%;width:220px;margin-left:-110px;top:104px;height:36px;border-radius:6px;background:#d3d8de;box-shadow:0 0 0 1px #bfc5cc inset}
.base{position:relative;width:880px;height:20px;margin:-58px auto 0;border-radius:4px 4px 22px 22px;
 background:linear-gradient(180deg,#eef0f3 0%,#c9ced5 45%,#9ea5ae 100%);
 box-shadow:0 1px 0 rgba(255,255,255,.9) inset,0 -2px 0 rgba(0,0,0,.08) inset}
.notch{position:absolute;left:50%;top:0;width:150px;height:9px;margin-left:-75px;border-radius:0 0 10px 10px;
 background:linear-gradient(180deg,#b9bfc7,#d6dade)}
.cshadow{position:absolute;left:50%;top:1215px;width:900px;height:90px;margin-left:-450px;border-radius:50%;
 background:radial-gradient(closest-side,rgba(70,95,140,.32),rgba(70,95,140,0));filter:blur(8px)}
.lglow{position:absolute;left:50%;top:560px;width:1000px;height:700px;margin-left:-500px;border-radius:50%;
 background:radial-gradient(closest-side,rgba(255,255,255,.55),rgba(255,255,255,0));filter:blur(20px)}
/* prompt bar on the hill */
.bar{position:absolute;left:90px;width:900px;top:985px;height:150px;border-radius:75px;
 background:linear-gradient(180deg,rgba(255,255,255,.92),rgba(246,249,252,.82));
 box-shadow:0 1px 0 #fff inset,0 -1px 0 rgba(150,170,200,.25) inset,0 30px 50px -18px rgba(30,70,30,.45),0 6px 14px rgba(30,60,90,.12);
 backdrop-filter:blur(14px);display:flex;align-items:center;padding:0 26px 0 52px;box-sizing:border-box}
.bar .t{font-size:42px;color:#1b2330;letter-spacing:-.01em;white-space:nowrap}
.bar .car{display:inline-block;width:3px;height:46px;background:#1b2330;vertical-align:-9px;margin-left:3px}
.bar .send{margin-left:auto;width:96px;height:96px;border-radius:50%;background:#111418;display:flex;align-items:center;justify-content:center;
 box-shadow:0 8px 18px -6px rgba(0,0,0,.45)}
.bshadow{position:absolute;left:150px;width:780px;top:1110px;height:60px;border-radius:50%;
 background:radial-gradient(closest-side,rgba(20,50,15,.45),rgba(20,50,15,0));filter:blur(6px)}
"""

ARROW = '<svg viewBox="0 0 24 24" width="44" height="44"><path d="M12 19V5M6 11l6-6 6 6" fill="none" stroke="#fff" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>'

LAPTOP = ('<div class="lglow"></div><div class="cshadow"></div><div class="lap"><div class="scr"><span class="cam"></span><div class="disp">'
          '<div class="nav"><i style="width:70px"></i><i style="width:40px;margin-left:auto"></i><i style="width:40px"></i><i style="width:40px"></i></div>'
          '<div class="hero"><b style="width:280px"></b><b style="width:220px"></b><b style="width:150px;height:14px;background:#e3e9f2"></b></div>'
          '<div class="card"></div><div class="shine"></div></div></div><div class="deck"><div class="kb"></div><div class="tp"></div></div><div class="base"><span class="notch"></span></div></div>')

BAR = (f'<div class="bshadow"></div><div class="bar"><span class="t">Build a site for my coffee shop<span class="car"></span></span>'
       f'<span class="send">{ARROW}</span></div>')


def scene(i, mode, overlay):
    g = '<canvas class="grass" width="1080" height="1920"></canvas>' if mode == 1 else ''
    return (f'<div class="sc" id="s{i}"><canvas id="c{i}" width="1080" height="1920" data-mode="{mode}"></canvas>{g}{overlay}</div>')


JS = r"""
const FRAG=__FRAG__;
const VERT='attribute vec2 a;void main(){gl_Position=vec4(a,0.,1.);}';
document.querySelectorAll('canvas[data-mode]').forEach(cv=>{
  const gl=cv.getContext('webgl',{preserveDrawingBuffer:true,antialias:false});
  if(!gl){cv.style.background='#f00';return;}
  const sh=(t,s)=>{const o=gl.createShader(t);gl.shaderSource(o,s);gl.compileShader(o);
    if(!gl.getShaderParameter(o,gl.COMPILE_STATUS)) console.error(gl.getShaderInfoLog(o)); return o;};
  const p=gl.createProgram();gl.attachShader(p,sh(gl.VERTEX_SHADER,VERT));gl.attachShader(p,sh(gl.FRAGMENT_SHADER,FRAG));gl.linkProgram(p);gl.useProgram(p);
  const b=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,b);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,1,-1,-1,1,1,1]),gl.STATIC_DRAW);
  const a=gl.getAttribLocation(p,'a');gl.enableVertexAttribArray(a);gl.vertexAttribPointer(a,2,gl.FLOAT,false,0,0);
  gl.uniform2f(gl.getUniformLocation(p,'R'),1080,1920);
  gl.uniform1f(gl.getUniformLocation(p,'MODE'),+cv.dataset.mode);
  gl.uniform1f(gl.getUniformLocation(p,'SEED'),0.37);
  gl.viewport(0,0,1080,1920);gl.drawArrays(gl.TRIANGLE_STRIP,0,4);
});

// grass blades (canvas 2D), back to front; crest = same dome as the shader: uvY = .43 - x*x*.95, x=(u-.5)*aspect
(function(){
 const cv=document.querySelector('canvas.grass'); if(!cv) return; const g=cv.getContext('2d');
 let sd=12345; const rnd=()=>{sd=(sd*16807)%2147483647;return (sd-1)/2147483646;};
 const W=1080,Hh=1920,asp=W/Hh;
 const crestY=u=>{const x=(u-.5)*asp; return (1-(.43-x*x*.95))*Hh;};
 const N=42000, bl=[];
 for(let i=0;i<N;i++){ const u=rnd(); const cy=crestY(u*1.0); const t=Math.pow(rnd(),1.6);   // more blades near the crest
   const y=cy+t*(Hh-cy+40); bl.push([u*W,y,(y-cy)/(Hh-cy)]); }
 bl.sort((a,b)=>a[1]-b[1]);
 for(const [x,y,d] of bl){
   const len=8+d*70+rnd()*10*(1+d*3), wid=.6+d*3.2;
   const lean=(rnd()-.5)*len*.5 + (x/W-.5)*len*.15;
   const slope=Math.min(1,Math.max(0,.5+(x/W-.5)*.8));
   const base=[30+20*d*0+rnd()*12, 70+rnd()*40, 20+rnd()*15];
   const lum=.55+.45*rnd(); const lit=(1-d)*.35+slope*.25;
   const r=Math.round((base[0]+60*lit)*lum*(1-d*.35)+ (1-d)*40*lit), gg=Math.round((base[1]+90*lit)*lum*(1-d*.3)+60*(1-d)*lit), b=Math.round((base[2]+30*lit)*lum*(1-d*.4));
   g.strokeStyle=`rgb(${r},${gg},${b})`; g.lineWidth=wid; g.lineCap='round';
   g.beginPath(); g.moveTo(x,y); g.quadraticCurveTo(x+lean*.2,y-len*.6,x+lean,y-len); g.stroke();
   if(d<.25 && rnd()<.25){ g.strokeStyle=`rgba(235,245,170,${.55*(1-d*3)*slope+.1})`; g.lineWidth=wid*.7;
     g.beginPath(); g.moveTo(x+lean*.6,y-len*.75); g.lineTo(x+lean,y-len); g.stroke(); }
 }
 // soft rim glow along the crest
 const gr=g.createLinearGradient(0,crestY(.5)-30,0,crestY(.5)+60); gr.addColorStop(0,'rgba(240,250,190,0)'); gr.addColorStop(.4,'rgba(240,250,190,.18)'); gr.addColorStop(1,'rgba(240,250,190,0)');
 g.globalCompositeOperation='screen'; g.fillStyle=gr; g.fillRect(0,crestY(.5)-30,W,90); g.globalCompositeOperation='source-over';
})();

const tl=gsap.timeline({paused:true});
tl.set('#s0',{opacity:1},0);tl.set('#s0',{opacity:0},1);tl.set('#s1',{opacity:0},0);tl.set('#s1',{opacity:1},1);
tl.to({},{duration:0.001},2-0.001);
window.__timelines=window.__timelines||{};window.__timelines['main']=tl;tl.seek(0);
"""

import json
html = ('<!doctype html><html lang="en" data-resolution="portrait"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920">'
        '<script src="assets/gsap.min.js"></script><style>' + CSS + '</style></head><body>'
        '<div id="root" data-composition-id="main" data-start="0" data-duration="2" data-width="1080" data-height="1920" data-motion-blur="off">'
        '<div class="clip" data-start="0" data-duration="2" data-track-index="1" style="position:absolute;inset:0">'
        + scene(0, 0, LAPTOP) + scene(1, 1, BAR) +
        '</div></div><script>' + JS.replace("__FRAG__", json.dumps(FRAG)) + '</script></body></html>')
(HERE / "index.html").write_text(html)
print("ok")
