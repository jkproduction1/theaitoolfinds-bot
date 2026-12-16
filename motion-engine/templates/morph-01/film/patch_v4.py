from pathlib import Path
p = Path("build.py"); s = p.read_text()


def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:80])
    s = s.replace(a, b)


def cut(a, b, new):
    global s
    i = s.index(a); j = s.index(b, i)
    s = s[:i] + new + s[j:]


# ---------------- timing
rep("GAPS = {4: 0.60, 9: 0.75, 10: 0.55}", "GAPS = {4: 0.60, 9: 0.99, 10: 0.55}")
rep('T["type1"] = round(T["cutIn"] + 0.55, 3)          # close-up finishes "a lake"\nT["cutOut"] = round(T["type1"] + 0.16, 3)',
    'T["type1"] = round(T["cutIn"] + 0.50, 3)          # close-up finishes "a lake"\nT["cutOut"] = round(T["cutIn"] + 0.80, 3)          # mirrored push-out hand-over')
rep('T["love"] = round(S["love"] - 0.02, 3)            # Lakeside lights up on "love"',
    'T["hl0"] = round(S["place"] - 0.02, 3)            # highlight lights on row 1\n'
    'T["glide"] = round(S["love"] - 0.25, 3)           # highlight glides to row 2, lands on "love"\n'
    'T["love"] = round(S["love"] + 0.05, 3)            # Guest favorite pops on row 2')
cut('T["mph"] = round(S["reserve"] - 0.50, 3)', 'T["press"]',
    'T["rowtap"] = round(S["reserve"] - 1.12, 3)       # 1) tap on the chosen row\n'
    'T["so"] = round(T["rowtap"] + 0.10, 3)            # 2) other rows + query line slide out right (masked by panel edge)\n'
    'T["shell"] = round(T["rowtap"] + 0.40, 3)         # 3) panel shell recedes\n'
    'T["cout"] = round(T["rowtap"] + 0.50, 3)          # 4) row content out in place\n'
    'T["mph"] = round(S["reserve"] - 0.50, 3)          # 5) container morph row -> pill, lands on "Reserve"\n')
rep('T["badge"] = round(T["press"] + 0.18, 3)', 'T["badge"] = round(T["press"] + 0.30, 3)')

# ---------------- sound
cut('EV += [[T["love"], "ping_done"', '[S["reserve"] - 0.02, "snap_soft"',
    'EV += [[T["hl0"], "pop_soft_2", -18, 5, -0.15], [T["glide"], "click_soft", -16, 6, 0.1], [T["love"], "ping_done", -12, 0, 0.0], [T["love"] + 0.1, "pop_soft_2", -14, 3, 0.25],\n'
    '       [T["rowtap"], "click_soft", -8, 1, -0.1]] + [[T["so"] + i * 0.07 + 0.04, "whoosh_soft_a", -18 - 2 * i, 2 + 2 * i, 0.3 + 0.15 * i] for i in range(3)] + [\n'
    '       [T["mph"] + 0.05, "whoosh_soft_a", -19, -2, 0.0],\n       ')
rep('[T["cutIn"] - 0.12, "whoosh_soft_a", -12, 3, 0.15],', '[T["cutIn"] - 0.16, "whoosh_soft_a", -12, 3, 0.15],')
rep('[T["cutOut"] - 0.05, "whoosh_soft_a", -13, -3, -0.15],', '[T["cutOut"] - 0.12, "whoosh_soft_a", -13, -3, -0.15],')

# ---------------- rows markup: equal rows, glide highlight, tag on row 2
cut('rows = [("Lakeside cabin"', 'GRAIN = (',
    'rows = [("Lakeside cabin", "Jun 12–15", "$240", False), ("A-frame in the pines", "Jun 12–15", "$210", True), ("Beach house", "Jun 13–16", "$265", False)]\n'
    'TAG = f\'<div class="tag" id="tag">{SPARK}<span>Guest favorite</span></div>\'\n'
    'RH = \'<div id="hl"></div>\' + "".join(f\'\'\'<div class="row" id="row{i}"><div class="rl"><div class="rt">{n}</div><div class="rm"><span>{m}</span>{TAG if h else ""}</div></div>\n'
    '<div class="pr"><span class="pv">{p}</span><span class="pn">/ night</span></div></div>\'\'\' for i, (n, m, p, h) in enumerate(rows))\n')
cut("ROWC = (f'", "CHECK = ",
    "ROWC = (f'<div class=\"rl\"><div class=\"rt\">A-frame in the pines</div><div class=\"rm\"><span>Jun 12–15</span><div class=\"tag on\">{SPARK}<span>Guest favorite</span></div></div></div>'\n"
    "        '<div class=\"pr\"><span class=\"pv\">$210</span><span class=\"pn\">/ night</span></div>')\n")
rep('<div class="xin"><span class="xs blur" id="xb"></span>', '<div class="xin"><div id="xi">{SEARCH}</div><span class="xs blur" id="xb"></span>')

# ---------------- CSS
rep(".row.hot{{height:240px}}\n", "")
rep(".hotg{{position:absolute;inset:0;border-radius:40px;opacity:0;background:linear-gradient(90deg,rgba(255,90,95,.16),rgba(255,90,95,.05));box-shadow:inset 0 0 0 1.5px rgba(255,120,115,.7),0 0 60px rgba(255,90,95,.35)}}",
    "#hl{{position:absolute;left:28px;right:28px;top:128px;height:190px;border-radius:40px;opacity:0;background:linear-gradient(90deg,rgba(255,90,95,.18),rgba(255,90,95,.05));box-shadow:inset 0 0 0 1.5px rgba(255,120,115,.75),0 0 60px rgba(255,90,95,.35)}}")
rep(".rm{{white-space:nowrap;font-size:34px;color:rgba(255,255,255,.8);margin-top:10px}}",
    ".rm{{white-space:nowrap;font-size:32px;color:rgba(255,255,255,.8);margin-top:12px;display:flex;align-items:center;gap:16px}}")
rep(".tag{{position:relative;margin-top:16px;width:fit-content;display:flex;align-items:center;gap:8px;padding:12px 22px;border-radius:34px;font-size:36px;font-weight:500;",
    ".tag{{position:relative;width:fit-content;display:flex;align-items:center;gap:6px;padding:6px 16px 6px 12px;border-radius:30px;font-size:27px;font-weight:500;")
rep(".row.hot .pv{{font-size:88px;text-shadow:0 0 30px rgba(255,90,95,.35)}}\n", "")
rep("#bc{{position:absolute;left:0;top:0;width:744px;height:240px;", "#bc{{position:absolute;left:0;top:0;width:744px;height:190px;")
rep("#bc .pv{{font-size:88px;text-shadow:0 0 30px rgba(255,90,95,.35)}}\n", "")
rep("#xcu{{position:absolute;inset:0;opacity:0;transform-origin:760px 960px}}", "#xcu{{position:absolute;inset:0;opacity:0}}")
rep(".xband{{position:absolute;left:-40px;right:-40px;top:660px;height:600px;", ".xband{{position:absolute;left:-40px;right:-40px;top:__BT__px;height:__BH__px;")
rep(".xedge.t{{top:660px;", ".xedge.t{{top:__BT__px;")
rep(".xedge.b{{top:1257px}}", ".xedge.b{{top:__BB__px}}")
rep("font-size:230px;font-weight:400;letter-spacing:-.045em}}", "font-size:230px;font-weight:400;letter-spacing:-.015em}}\n#xi{{width:270px;height:270px;flex:none;margin-right:150px;transform:translate(__XIX__px,__XIY__px)}}")
rep("-webkit-mask-image:linear-gradient(90deg,transparent 0,transparent 30%,#000 58%);mask-image:linear-gradient(90deg,transparent 0,transparent 30%,#000 58%);",
    "--m:1;-webkit-mask-image:linear-gradient(90deg,transparent 0,transparent calc(var(--m)*30%),#000 calc(var(--m)*58%));mask-image:linear-gradient(90deg,transparent 0,transparent calc(var(--m)*30%),#000 calc(var(--m)*58%));")
rep(".xcar{{display:inline-block;width:10px;height:230px;margin-left:18px;", ".xcar{{display:inline-block;width:20px;height:260px;margin-left:25px;")

# ---------------- measured geometry baked in (measure.json from measure.py; defaults on first pass)
rep("ROW = dict(left=168, top=648, width=744, height=240, br=40)",
    'MS = json.loads((HERE / "measure.json").read_text()) if (HERE / "measure.json").exists() else {}\n'
    'ROW = dict(left=168, top=MS.get("row1_top", 860), width=744, height=190, br=40)\n'
    'AW1, AW2, AC1, AC2 = (MS.get(k, [400, 978]) for k in ("aw1", "aw2", "ac1", "ac2"))\n'
    'HERO_T = MS.get("hero_top", 880)\n'
    'BT = round(AC1[1] + 5 * (HERO_T - AW1[1]), 1); BH = 5 * 196\n'
    'CSS = (CSS.replace("__BT__", str(BT)).replace("__BH__", str(BH)).replace("__BB__", str(round(BT + BH - 3, 1)))\n'
    '       .replace("__XIX__", str(MS.get("xi_dx", 0))).replace("__XIY__", str(MS.get("xi_dy", 0))))')
rep('.replace("__ROW__", json.dumps(ROW))', '.replace("__ROW__", json.dumps(ROW)).replace("__MM__", json.dumps(dict(aw1=AW1, aw2=AW2, ac1=AC1, ac2=AC2)))')
rep("BTN=__BTN__, ROW=__ROW__,", "BTN=__BTN__, MM=__MM__, ROW=__ROW__,")

# ---------------- JS
rep("const NI={immediateRender:false}; const F2=(s,f,t,at)=>tl.fromTo(s,f,Object.assign({},t,NI),at);",
    "const NI={immediateRender:false}; const F2=(s,f,t,at)=>tl.fromTo(s,f,Object.assign({},t,NI),at);\n"
    "// spring ease: under-damped step response, zero start velocity, overshoot set by zeta (0.72 ~ 4 %)\n"
    "const SPR=(z,w)=>{const wd=w*Math.sqrt(1-z*z), x=t=>1-Math.exp(-z*w*t)*(Math.cos(wd*t)+z*w/wd*Math.sin(wd*t)), n=x(1); return t=>x(t)/n;};\n"
    "const SP=SPR(.72,9), SPB=SPR(.6,10);")
rep("F2('#hero',{y:0},{y:-8,duration:1.0,ease:'sine.inOut',yoyo:true,repeat:1},T.rise+1.05);\n", "")
cut("// ---- match cut:", "// ---- container transform pill -> panel", r"""// ---- match cut = seamless hand-over: wide push-in (power4.in) toward the last typed glyph; at peak velocity the close-up
// takes over with that SAME glyph at the SAME screen position and size (close-up = 5x replica), and keeps pushing (expo.out). Mirrored on the way out.
const KW=3.5, RT=5, C0=KW/RT, PD=.36, CD=.30;
tl.set('#wide',{transformOrigin:`${MM.aw1[0]}px ${MM.aw1[1]}px`},0); tl.set('#xcu',{transformOrigin:`${MM.ac1[0]}px ${MM.ac1[1]}px`},0);
tl.set('#xs',{'--m':0},0); tl.set('#xb',{opacity:0},0);
F2('#wide',{scale:1,x:0,y:0},{scale:KW,x:MM.ac1[0]-MM.aw1[0],y:MM.ac1[1]-MM.aw1[1],duration:PD,ease:'power4.in'},T.cutIn-PD);
F2('#wide',{filter:'blur(0px)'},{filter:'blur(1px)',duration:PD,ease:'power4.in'},T.cutIn-PD);
tl.set('#wide',{opacity:0},T.cutIn); tl.set('#xcu',{opacity:1},T.cutIn);
F2('#xcu',{scale:C0},{scale:1,duration:CD,ease:'expo.out'},T.cutIn);
F2('#xcu',{filter:'blur(5px)'},{filter:'blur(0px)',duration:CD,ease:'expo.out'},T.cutIn);
// depth of field grows in only after the hand-over
F2('#xs',{'--m':0},{'--m':1,duration:.4,ease:'power2.out'},T.cutIn+.06);
F2('#xb',{opacity:0},{opacity:.8,duration:.4,ease:'power2.out'},T.cutIn+.06);
F2('#xi',{filter:'blur(0px)',opacity:1},{filter:'blur(10px)',opacity:.55,duration:.4,ease:'power2.out'},T.cutIn+.06);
// out
F2('#xs',{'--m':1},{'--m':0,duration:.22,ease:'power2.in'},T.cutOut-CD-.02);
F2('#xb',{opacity:.8},{opacity:0,duration:.22,ease:'power2.in'},T.cutOut-CD-.02);
F2('#xi',{filter:'blur(10px)',opacity:.55},{filter:'blur(0px)',opacity:1,duration:.22,ease:'power2.in'},T.cutOut-CD-.02);
tl.set('#xcu',{transformOrigin:`${MM.ac2[0]}px ${MM.ac2[1]}px`},T.cutOut-CD-.01);
F2('#xcu',{scale:1},{scale:C0,duration:CD,ease:'expo.in'},T.cutOut-CD);
F2('#xcu',{filter:'blur(0px)'},{filter:'blur(5px)',duration:CD,ease:'expo.in'},T.cutOut-CD);
tl.set('#wide',{transformOrigin:`${MM.aw2[0]}px ${MM.aw2[1]}px`},T.cutOut-.01);
tl.set('#xcu',{opacity:0},T.cutOut); tl.set('#wide',{opacity:1},T.cutOut);
F2('#wide',{scale:KW,x:MM.ac2[0]-MM.aw2[0],y:MM.ac2[1]-MM.aw2[1]},{scale:1,x:0,y:0,duration:PD,ease:'power4.out'},T.cutOut);
F2('#wide',{filter:'blur(1px)'},{filter:'blur(0px)',duration:PD,ease:'power4.out'},T.cutOut);
// carets hide across both hand-overs
[T.cutIn,T.cutOut].forEach(c=>{ tl.set(['#caret','.xcar'],{opacity:0},c-.07); tl.set(['#caret','.xcar'],{opacity:1},c+.07); });
""")
rep("['#row0','#row1','#row2'].forEach((r,i)=>{ F2(r,{opacity:0,y:-36,filter:'blur(10px)'},{opacity:i<2?1:.45,y:0,filter:'blur(0px)',duration:.75,ease:'expo.out'},T.rows+i*.09); });",
    "['#row0','#row1','#row2'].forEach((r,i)=>{ F2(r,{opacity:0,y:-36,filter:'blur(10px)'},{opacity:i<2?1:.55,y:0,filter:'blur(0px)',duration:.75,ease:'expo.out'},T.rows+i*.09); });")
cut("// \"love\": Lakeside lights up", "// ---- row -> Reserve", r"""// highlight lights on row 1, then glides down to row 2 (the chosen one); Guest favorite pops on "love"
F2('#hl',{opacity:0,scale:.96},{opacity:1,scale:1,duration:.35,ease:'power2.out'},T.hl0);
F2('#hl',{y:0},{y:212,duration:.32,ease:SP},T.glide);
F2('#hl',{scaleY:1},{scaleY:1.06,duration:.16,ease:'sine.inOut',yoyo:true,repeat:1},T.glide);
F2('#tag',{opacity:0,scale:.7},{opacity:1,scale:1,duration:.4,ease:SPB},T.love);
F2('#tag',{filter:'blur(6px)'},{filter:'blur(0px)',duration:.25,ease:'power2.out'},T.love);
F2('#row1 .pv',{scale:1},{scale:1.05,duration:.35,ease:'sine.inOut',yoyo:true,repeat:1},T.love);
F2('#rows',{y:0},{y:-10,duration:1.2,ease:'sine.inOut'},T.rows+.8);
""")
cut("// ---- row -> Reserve:", "// ---- press Reserve", r"""// ---- row -> Reserve: tap, others slide out right (clipped by the panel edge), shell recedes, content out, spring morph, label in
const g=(o)=>({left:o.left,top:o.top,width:o.width,height:o.height,borderRadius:o.br});
const gl=(o,k)=>({left:o.left+o.width*.5-o.width*k*.5,top:o.top+o.height*.55-o.height*k*.35,width:o.width*k,height:o.height*k*.7});
const R=T.rowtap, SO=T.so, SH=T.shell, CO=T.cout, M2=T.mph, MD2=.5;
tl.set('#btn',g(ROW),0);
// 1) tap: swap to the identical free copy (highlight + row content), press 0.97, stronger rim, tap ring
tl.set('#btn',{opacity:1},R-.02); tl.set(['#row1','#hl'],{opacity:0},R-.02);
tl.set('#tap',{left:ROW.left+ROW.width*.7-48,top:ROW.top+ROW.height*.5-48},R-.2); tl.set('#tapw',{left:ROW.left+ROW.width*.7-80,top:ROW.top+ROW.height*.5-80},R-.2);
F2('#tap',{opacity:0,scale:.5},{opacity:1,scale:.86,duration:.08,ease:'power2.out'},R-.05);
F2('#tap',{opacity:1,scale:.86},{opacity:0,scale:1.1,duration:.22,ease:'power2.in'},R+.04);
F2('#tapw',{opacity:.7,scale:.6},{opacity:0,scale:1.4,duration:.45,ease:'expo.out'},R);
F2('#btn',{scale:1},{scale:.97,duration:.08,ease:'power2.out'},R);
F2('#btn',{scale:.97},{scale:1.02,duration:.3,ease:SP},R+.08);
F2('#bhot',{boxShadow:'inset 0 0 0 1.5px rgba(255,120,115,.75)'},{boxShadow:'inset 0 0 0 3px rgba(255,110,105,1)',duration:.12,ease:'power2.out'},R);
F2('#btn',{boxShadow:'0 0 60px rgba(255,90,95,.35),0 10px 20px -10px rgba(0,0,0,.4)'},{boxShadow:'0 0 60px rgba(255,90,95,.45),0 40px 70px -20px rgba(0,0,0,.9)',duration:.3,ease:'power2.out'},R+.08);
// 2) query line + other rows slide out to the right one after another from the top; the panel edge clips them
['#qline','#row0','#row2'].forEach((r,i)=>F2(r,{x:0},{x:820,duration:.34,ease:'power3.in'},SO+i*.07));
// 3) the empty shell recedes
F2('#hero',{scale:1,opacity:1},{scale:.92,opacity:0,duration:.26,ease:'power2.in'},SH);
F2('#under',{opacity:1},{opacity:0,duration:.26,ease:'power2.in'},SH);
// 4) content out in place
F2('#bc',{opacity:1,y:0},{opacity:0,y:2,duration:.15,ease:'power1.in'},CO);
// 5) container morph (spring, zero start velocity, ~4 % overshoot on the shape only); radius +40 ms, fill +80 ms, gentle arc, glow grows
F2('#btn',{left:ROW.left,top:ROW.top,width:ROW.width,height:ROW.height},{left:BTN.left,top:BTN.top,width:BTN.width,height:BTN.height,duration:MD2,ease:SP},M2);
F2('#btn',{borderRadius:ROW.br},{borderRadius:BTN.br,duration:MD2,ease:SP},M2+.04);
F2('#btn',{scale:1.02},{scale:1,duration:MD2,ease:'sine.inOut'},M2);
F2('#btn',{x:0},{x:-14,duration:MD2*.5,ease:'sine.inOut',yoyo:true,repeat:1},M2);
F2('#bfill',{opacity:0},{opacity:1,duration:.3,ease:'power2.inOut'},M2+.08);
F2('#bhot',{opacity:1},{opacity:0,duration:.3,ease:'power2.inOut'},M2+.08);
F2('#btn',{boxShadow:'0 0 60px rgba(255,90,95,.45),0 40px 70px -20px rgba(0,0,0,.9)'},{boxShadow:'0 0 80px rgba(255,90,95,.6),0 30px 60px -20px rgba(0,0,0,.8)',duration:MD2,ease:'power2.out'},M2);
F2('#bglow',Object.assign(gl(ROW,1),{opacity:.3}),Object.assign(gl(BTN,1.25),{opacity:.9,duration:MD2+.3,ease:'power2.inOut'}),SH);
// 6) label in once the pill has settled
F2('#blbl',{opacity:0,y:10},{opacity:1,y:0,duration:.15,ease:'power2.out'},M2+.35);
""")
# press + badge + tile: continuous (no instant-velocity eases)
rep("F2('#btn',{scale:1},{scale:.94,duration:.12,ease:'power2.out'},T.press-.03);\nF2('#btn',{scale:.94},{scale:1,duration:.3,ease:'back.out(2.2)'},T.press+.09);",
    "F2('#btn',{scale:1},{scale:.94,duration:.12,ease:'sine.inOut'},T.press-.03);\nF2('#btn',{scale:.94},{scale:1,duration:.32,ease:SP},T.press+.09);")
rep("duration:KD,ease:'back.out(1.35)'},K);", "duration:KD,ease:SPB},K);")
rep("F2('#bglow',Object.assign(gl(BTN,1.25),{scale:1.35}),Object.assign(gl(BADGE,1.6),{scale:1,duration:KD,ease:'power3.out'}),K);",
    "F2('#bglow',Object.assign(gl(BTN,1.25),{scale:1.35}),Object.assign(gl(BADGE,1.6),{scale:1,duration:KD,ease:'power2.inOut'}),K);")
rep("F2('#bglow',{opacity:.9,scale:1},{opacity:1,scale:1.35,duration:.3,ease:'power2.out'},T.press+.04);",
    "F2('#bglow',{opacity:.9,scale:1},{opacity:1,scale:1.35,duration:.3,ease:'power2.inOut'},T.press+.04);")
rep("F2('#btn',{scale:1},{scale:1.03,duration:Math.max(.4,(T.tile-K-KD)/2),ease:'sine.inOut',yoyo:true,repeat:1},K+KD);",
    "F2('#btn',{scale:1},{scale:1.03,duration:Math.max(.4,(T.tile-K-KD)/2),ease:'sine.inOut',yoyo:true,repeat:1},K+KD-.1);")
rep("duration:.6,ease:'back.out(1.4)'},T.tile);", "duration:.6,ease:SPB},T.tile);")
p.write_text(s)
print("ok")
