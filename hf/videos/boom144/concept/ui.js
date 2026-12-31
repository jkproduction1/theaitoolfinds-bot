// boom144 shared: captions + overlay css (one caption per result)
import { ramp, sm } from './studio.js';
export const SS = +(new URLSearchParams(location.search).get('ss') || 1.25);
export const CSS2 = `<style>
.cap{position:absolute;left:60px;right:60px;top:215px;text-align:center;color:#fff;font-weight:800;font-size:80px;line-height:1.12;letter-spacing:-2px;text-shadow:0 2px 6px rgba(0,0,0,.6),0 6px 44px rgba(0,0,0,.9)}.hb{color:#ffd23f}
canvas{width:1080px!important;height:1920px!important}#ov::before{content:"";position:absolute;left:0;right:0;top:0;height:620px;background:linear-gradient(180deg,rgba(0,2,8,.5) 0%,rgba(0,2,8,.42) 55%,rgba(0,2,8,0) 100%)}
#note{position:absolute;left:50%;transform:translateX(-50%);white-space:nowrap;top:1540px;padding:7px 18px;border-radius:12px;background:rgba(0,3,9,.55);font-family:"JetBrains Mono",monospace;font-size:26px;color:#fff}
@font-face{font-family:Inter;font-weight:800;src:url(inter-latin-800-normal.woff2)}@font-face{font-family:Inter;font-weight:600;src:url(inter-latin-600-normal.woff2)}@font-face{font-family:"JetBrains Mono";src:url(jetbrains-mono-latin-400-normal.woff2)}</style>`;
export function cap(id, t, a, b = 99) { const e = document.getElementById(id), p = sm(ramp(t, a, a + .22)); e.style.opacity = p * (1 - sm(ramp(t, b - .15, b))); e.style.transform = `translateY(${(1 - p) * 30}px)`; }
