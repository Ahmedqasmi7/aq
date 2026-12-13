# v9 "THE RECEIPT" page: kinetic captions synced to words, a designer receipt that prints, gets zoomed, ripped,
# then Velario's black-and-gold receipt slams in. Beat zooms, shakes and flashes on every hit.
import json, sys, html
shots=json.load(open(sys.argv[1])); T=json.load(open(sys.argv[2])); OUT=sys.argv[3]
P=T["P"]; END=T["END"]; BT=T["BT"]; G=T["G"]; K=1.12
def W(i,w): return round(P[i]["t"]+(w/K-P[i]["a"]),3)       # word w (seconds in take A) of chunk i, placed
pu=lambda i: P[i]["punch"]; st=lambda i: P[i]["t"]; en=lambda i: P[i]["e"]
OFF=round(en(17)-0.03,3)
CAP=[  # (start, end, [(t, cls, text)])
 (pu(0),st(1)-0.05,[(pu(0),"k xl","POV:")]),
 (st(1),st(2)-0.05,[(st(1),"k m","YOU JUST SPENT"),(pu(1),"num","$1,635"),(W(1,3.05),"k s","ON 3 DESIGNER PERFUMES")]),
 (st(2),pu(3)-0.03,[(st(2),"k m","LET'S CHECK THE RECEIPT.")]),
 (pu(3),pu(4)-0.03,[(pu(3),"k l","ALCOHOL.")]),(pu(4),pu(5)-0.03,[(pu(4),"k l","BILLBOARD.")]),
 (pu(5),pu(6)-0.03,[(pu(5),"k l","CELEBRITY.")]),(pu(6),st(7)-0.03,[(pu(6),"k l","FANCY BOX.")]),
 (st(7),pu(8)-0.03,[(st(7),"k m","AND THE ACTUAL"),(W(7,10.1),"k m gold","PERFUME?")]),
 (pu(8),st(9)-0.05,[(pu(8),"k m dk","THE SMALLEST LINE.")]),
 (st(9),pu(10)-0.03,[(st(9),"k l","NOW CHECK"),(pu(9),"k l gold","OURS.")]),
 (pu(10),st(11)-0.03,[(pu(10),"num","35%"),(W(10,14.5),"k s","PERFUME OIL")]),
 (pu(11),st(12)-0.03,[(pu(11),"k l gold","EXTRAIT"),(W(11,15.7),"k s","DE PARFUM")]),
 (pu(12),st(13)-0.03,[(pu(12),"num","10+"),(W(12,17.4),"k s","HOURS")]),
 (st(13),pu(14)-0.03,[(st(13),"k m","INSPIRED BY THE"),(W(13,19.0),"k m gold","SCENTS YOU LOVE.")]),
 (pu(14),pu(16)-0.03,[(pu(14),"k l","ANY 3."),(pu(15),"num","$129")]),
 (pu(16),en(16)+0.08,[(pu(16),"brand","VELARIO")]),
 (st(17),OFF,[(st(17),"k m","THE RECEIPT"),(W(17,23.92),"k m","THEY DON'T WANT"),(W(17,24.41),"k m gold","YOU TO SEE.")]),
]
HITS=[pu(i) for i in (0,1,3,4,5,6,8,9,10,11,12,14,15,16)]
BIG=[pu(0),pu(1),pu(10),pu(15),pu(16)]
t_rc=st(2); t_rip=pu(9)-0.12; t_v=pu(10); t_out=pu(16)-0.05
ENDS=OFF
cap=[];js=[]
for gi,(a,b,items) in enumerate(CAP):
    inner="".join(f'<div id="c{gi}-{k}" class="{c}">{html.escape(t)}</div>' for k,(t0,c,t) in enumerate(items))
    cap.append(f'<div id="c{gi}" class="cg{" mid" if gi==0 else (" top" if gi==15 else "")}">{inner}</div>')
    js.append(f'show("#c{gi}",{round(a,3)},{round(b,3)});')
    for k,(t0,c,t) in enumerate(items): js.append(f'slam("#c{gi}-{k}",{round(t0,3)},{1.6 if ("num" in c or "brand" in c or "xl" in c) else 1.35});')
# receipt 1 (designer) lines, printed on the words
L1=[("ALCOHOL",pu(3)),("BILLBOARD",pu(4)),("CELEBRITY",pu(5)),("FANCY BOX",pu(6))]
def rows1():
    r="".join(f'<div id="r1l{i}" class="row"><span>{n}</span><i></i><span>$$$</span></div>' for i,(n,t) in enumerate(L1))
    return ('<div class="rh">* * *  RECEIPT  * * *</div><div class="row dim"><span>3 x DESIGNER PERFUME</span></div>'
            '<div class="row tot"><span>TOTAL</span><i></i><span>$1,635.00</span></div><div class="dash"></div><div class="row dim"><span>WHAT YOU PAID FOR:</span></div>'
            +r+'<div id="r1tiny" class="row tiny"><span>perfume</span><i></i><span>.</span></div><div class="dash"></div><div class="row dim c"><span>THANK YOU FOR YOUR MONEY</span></div>')
L2=[("PERFUME OIL","35%",pu(10)),("EXTRAIT DE PARFUM","YES",pu(11)),("LONGEVITY","10+ HRS",pu(12)),("INSPIRED BY YOUR FAVORITES","YES",W(13,19.0)),("ANY 3","$129",pu(14))]
r2="".join(f'<div id="r2l{i}" class="row g"><span>{n}</span><i></i><span id="r2v{i}">{v}</span></div>' for i,(n,v,t) in enumerate(L2))
for i,(n,t) in enumerate(L1): js.append(f'tl.fromTo("#r1l{i},#q1l{i}",{{opacity:0,x:-30}},{{opacity:1,x:0,duration:0.12,ease:"power2.out"}},{round(t-0.02,3)});')
js.append(f'tl.fromTo("#r1tiny,#q1tiny",{{opacity:0}},{{opacity:1,duration:0.1}},{round(st(7),3)});')
for i,(n,v,t) in enumerate(L2): js.append(f'tl.fromTo("#r2l{i}",{{opacity:0,x:-30}},{{opacity:1,x:0,duration:0.12,ease:"power2.out"}},{round(t-0.02,3)});')
cam=[]
for s in shots:
    d=round(s["end"]-s["t"],3); cam.append(f'tl.fromTo("#pic",{{scale:1.0}},{{scale:{1.08 if d>0.9 else 1.04},duration:{d},ease:"none"}},{s["t"]});')
drops=[g for g in G if (pu(3)-0.02<=g<st(7)-0.05) or (t_v-0.02<=g<t_out)]
for g in drops: cam.append(f'tl.fromTo("#zoom",{{scale:1.06}},{{scale:1.0,duration:0.22,ease:"expo.out"}},{g});')
for h in HITS:
    amp=24 if h in BIG else 12
    seq=[(amp,-amp*0.6),(-amp*0.8,amp*0.5),(amp*0.5,-amp*0.3),(-amp*0.25,amp*0.15),(0,0)]
    for k,(x,y) in enumerate(seq): cam.append(f'tl.to("#shake",{{x:{round(x,1)},y:{round(y,1)},duration:0.033,ease:"none"}},{round(h+k*0.033,3)});')
for h in BIG+[t_rip]: cam.append(f'tl.fromTo("#flash",{{opacity:{0.55 if h in BIG else 0.35}}},{{opacity:0,duration:0.16,ease:"power2.out"}},{round(h,3)});')
page=f'''<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="assets/gsap.min.js"></script>
    <style>
      @font-face {{ font-family: "Cinzel"; src: url("assets/fonts/Cinzel.woff2") format("woff2"); font-weight: 400 900; }}
      @font-face {{ font-family: "Glacial Indifference"; src: url("assets/fonts/Glacial-700.woff2") format("woff2"); font-weight: 700; }}
      :root {{ --gold: #d6b26a; --ink: #f4f0e8; }}
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: #030303; }}
      #root {{ position: relative; width: 100%; height: 100%; background: #030303; overflow: hidden; }}
      #zoom, #shake, #cam {{ position: absolute; inset: 0; }}
      #pic {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; }}
      #dark {{ position: absolute; inset: 0; background: #030303; opacity: 0.3; }}
      #vig {{ position: absolute; inset: 0; background: radial-gradient(ellipse at 50% 45%, rgba(0,0,0,0) 50%, rgba(0,0,0,0.6) 100%); }}
      #flash {{ position: absolute; inset: 0; background: #fff6e2; opacity: 0; }}
      .layer {{ position: absolute; inset: 0; }}
      .cg {{ position: absolute; left: 90px; right: 150px; top: 270px; height: 340px; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 6px; opacity: 0; }}
      .cg.mid {{ top: 640px; height: 520px; }}
      .cg.top {{ top: 205px; height: 170px; }}
      .k {{ font-family: "Glacial Indifference", sans-serif; font-weight: 700; color: var(--ink); text-align: center; line-height: 1.0; white-space: nowrap; letter-spacing: 0.02em;
        text-shadow: 0 4px 0 rgba(0,0,0,0.55), 0 0 40px rgba(0,0,0,0.7); }}
      .xl {{ font-size: 240px; }} .l {{ font-size: 112px; }} .m {{ font-size: 76px; }} .s {{ font-size: 50px; letter-spacing: 0.12em; }}
      .gold {{ color: var(--gold); }}
      .dk {{ color: #14110d; text-shadow: none; background: rgba(214,178,106,0.92); padding: 10px 26px; }}
      .num {{ font-family: "Cinzel", serif; font-weight: 700; font-size: 210px; color: var(--gold); line-height: 1; text-shadow: 0 6px 0 rgba(0,0,0,0.6), 0 0 50px rgba(0,0,0,0.7); }}
      .brand {{ font-family: "Cinzel", serif; font-weight: 600; font-size: 118px; letter-spacing: 0.1em; padding-left: 0.1em; color: var(--gold); text-shadow: 0 6px 0 rgba(0,0,0,0.6), 0 0 60px rgba(0,0,0,0.8); }}
      .rc {{ position: absolute; left: 110px; width: 720px; top: 680px; height: 640px; padding: 34px 40px; font-family: "IBM Plex Mono", monospace; font-weight: 500; opacity: 0;
        clip-path: polygon(0 0,100% 0,100% 97%,96% 100%,92% 97%,88% 100%,84% 97%,80% 100%,76% 97%,72% 100%,68% 97%,64% 100%,60% 97%,56% 100%,52% 97%,48% 100%,44% 97%,40% 100%,36% 97%,32% 100%,28% 97%,24% 100%,20% 97%,16% 100%,12% 97%,8% 100%,4% 97%,0 100%); }}
      #r1a, #r1b {{ background: #f3efe6; color: #1c1a17; box-shadow: 0 30px 80px rgba(0,0,0,0.6); }}
      #r1a {{ clip-path: polygon(0 0,100% 0,100% 52%,90% 49%,78% 54%,66% 50%,52% 55%,40% 49%,28% 54%,14% 50%,0 53%); }}
      #r1b {{ clip-path: polygon(0 53%,14% 50%,28% 54%,40% 49%,52% 55%,66% 50%,78% 54%,90% 49%,100% 52%,100% 97%,96% 100%,92% 97%,88% 100%,84% 97%,80% 100%,76% 97%,72% 100%,68% 97%,64% 100%,60% 97%,56% 100%,52% 97%,48% 100%,44% 97%,40% 100%,36% 97%,32% 100%,28% 97%,24% 100%,20% 97%,16% 100%,12% 97%,8% 100%,4% 97%,0 100%); }}
      #zm {{ position: absolute; inset: 0; transform-origin: 300px 1204px; }}
      .row {{ opacity: 0; }} .row.dim, .row.tot {{ opacity: 1; }} .row.dim {{ opacity: 0.6; }}
      #ring {{ position: absolute; left: 122px; top: 1172px; width: 150px; height: 32px; border: 3px solid #b8892f; border-radius: 20px; opacity: 0; }}
      #r2 {{ background: #0c0b0a; color: var(--gold); border: 2px solid rgba(214,178,106,0.7); box-shadow: 0 30px 90px rgba(0,0,0,0.7), 0 0 60px rgba(214,178,106,0.15); }}
      .rh {{ text-align: center; font-size: 34px; letter-spacing: 0.12em; margin-bottom: 18px; }}
      .row {{ display: flex; align-items: baseline; gap: 12px; font-size: 34px; line-height: 1.55; white-space: nowrap; }}
      .row i {{ flex: 1; border-bottom: 3px dotted currentColor; opacity: 0.5; transform: translateY(-8px); }}
      .row.dim {{ opacity: 0.6; font-size: 28px; }} .row.c {{ justify-content: center; }} .row.tot {{ font-weight: 700; font-size: 38px; }}
      .row.tiny {{ font-size: 15px; line-height: 2.2; opacity: 0; color: #8a1c1c; }}
      .row.g span:first-child {{ color: var(--ink); }}
      .dash {{ border-top: 3px dashed currentColor; opacity: 0.35; margin: 12px 0; }}
      #stamp {{ position: absolute; left: 500px; top: 1110px; width: 300px; height: 300px; border-radius: 50%; border: 8px solid var(--gold); color: var(--gold); display: flex; flex-direction: column; align-items: center; justify-content: center;
        font-family: "Cinzel", serif; font-weight: 700; opacity: 0; background: rgba(12,11,10,0.85); }}
      #stamp b {{ font-size: 46px; letter-spacing: 0.08em; }} #stamp span {{ font-size: 96px; line-height: 1; }}
      .e {{ position: absolute; left: 90px; right: 150px; text-align: center; color: var(--ink); }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-layout-allow-blank data-start="0" data-duration="{END}" data-width="1080" data-height="1920">
      <div id="zoom"><div id="shake"><div id="cam">
        <video id="pic" class="clip" src="assets/reel9_picture.mp4" muted playsinline data-start="0" data-duration="{END}" data-track-index="0"></video>
      </div></div></div>
      <div id="dark" class="clip" data-start="0" data-duration="{END}" data-track-index="1"></div>
      <div id="vig" class="clip" data-start="0" data-duration="{END}" data-track-index="2"></div>
      <div id="s-r1" class="layer clip" data-start="{round(t_rc,3)}" data-duration="{round(pu(10)-t_rc,3)}" data-track-index="3" data-layout-allow-overlap data-layout-allow-occlusion data-layout-allow-overflow>
        <div id="zm"><div id="r1a" class="rc">{rows1()}</div><div id="r1b" class="rc">{rows1().replace('id="r1','id="q1')}</div><div id="ring"></div></div>
      </div>
      <div id="s-r2" class="layer clip" data-start="{round(t_v-0.05,3)}" data-duration="{round(t_out-t_v+0.07,3)}" data-track-index="4" data-layout-allow-overlap data-layout-allow-occlusion data-layout-allow-overflow>
        <div id="r2" class="rc"><div class="rh" style="font-family:Cinzel,serif;font-weight:700">OUR RECEIPT</div><div class="dash"></div>{r2}<div class="dash"></div><div class="row dim c"><span>SMALL BATCH  ·  MADE IN USA</span></div></div>
        <div id="stamp"><b>ANY 3</b><span>$129</span></div>
      </div>
      <div id="s-cap" class="layer clip" data-start="0" data-duration="{END}" data-track-index="5" data-layout-allow-overlap data-layout-allow-occlusion>
        {"".join(cap)}
      </div>
      <div id="s-end" class="layer clip" data-start="{ENDS}" data-duration="{round(END-ENDS,3)}" data-track-index="6">
        <div id="e-band" style="position:absolute;left:0;right:0;top:220px;height:420px;background:linear-gradient(180deg,rgba(3,3,3,0) 0%,rgba(3,3,3,0.8) 25%,rgba(3,3,3,0.8) 75%,rgba(3,3,3,0) 100%)"></div>
        <div id="e-1" class="e" style="top:300px;font-family:Cinzel,serif;font-weight:700;font-size:70px;letter-spacing:0.06em;color:var(--gold)">ANY 3 FOR $129</div>
        <div id="e-2" class="e" style="top:400px;font-family:Cinzel,serif;font-size:44px;letter-spacing:0.14em">WEARVELARIO.COM</div>
        <div id="e-3" class="e" style="top:475px;font-family:'Glacial Indifference',sans-serif;font-weight:700;font-size:28px;letter-spacing:0.06em;color:var(--gold)">FREE US SHIPPING ON 2+ · 30-DAY RETURNS</div>
      </div>
      <div id="flash" class="clip" data-start="0" data-duration="{END}" data-track-index="7"></div>
      <audio id="mix" src="assets/audio/reel9_mix.wav" data-start="0" data-duration="{END}"></audio>
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      tl.set("#flash", {{ opacity: 0 }}, 0); tl.set("#pic", {{ scale: 1 }}, 0); tl.set("#zoom", {{ scale: 1 }}, 0); tl.set("#shake", {{ x: 0, y: 0 }}, 0); tl.set("#dark", {{ opacity: 0.3 }}, 0); tl.set("#zm", {{ scale: 1 }}, 0);
      function show(s, a, b) {{ tl.set(s, {{ opacity: 1 }}, a); tl.to(s, {{ opacity: 0, duration: 0.06 }}, b - 0.06); }}
      function slam(s, t, f) {{ tl.fromTo(s, {{ opacity: 0, scale: f }}, {{ opacity: 1, scale: 1, duration: 0.16, ease: "expo.out" }}, t); }}
      {chr(10).join("      "+c for c in cam)}
      {chr(10).join("      "+c for c in js)}
      // receipt 1: slides up, darkens the world, zooms onto the smallest line, rips
      tl.fromTo(["#r1a","#r1b"], {{ opacity: 1, y: 1400, rotation: 4 }}, {{ y: 0, rotation: -1.5, duration: 0.35, ease: "power3.out" }}, {round(t_rc,3)});
      tl.to("#dark", {{ opacity: 0.62, duration: 0.3 }}, {round(t_rc,3)});
      tl.fromTo("#zm", {{ scale: 1 }}, {{ scale: 2.6, transformOrigin: "150px 1190px", duration: 0.45, ease: "power3.inOut" }}, {round(pu(8)-0.25,3)});
      tl.fromTo("#ring", {{ opacity: 0, scale: 1.4 }}, {{ opacity: 1, scale: 1, duration: 0.15, ease: "expo.out" }}, {round(pu(8),3)});
      tl.to("#ring", {{ opacity: 0, duration: 0.1 }}, {round(st(9)-0.25,3)});
      tl.to("#zm", {{ scale: 1, duration: 0.3, ease: "power2.inOut" }}, {round(st(9)-0.25,3)});
      tl.to("#r1a", {{ x: -420, y: -520, rotation: -24, opacity: 0, duration: 0.42, ease: "power3.in" }}, {round(t_rip,3)});
      tl.to("#r1b", {{ x: 420, y: 700, rotation: 18, opacity: 0, duration: 0.42, ease: "power3.in" }}, {round(t_rip,3)});
      // receipt 2: Velario slams in on the drop
      tl.fromTo("#r2", {{ opacity: 0, scale: 1.35, rotation: -6 }}, {{ opacity: 1, scale: 1, rotation: 1.5, duration: 0.2, ease: "expo.out" }}, {round(t_v,3)});
      tl.fromTo("#stamp", {{ opacity: 0, scale: 2.4, rotation: 10 }}, {{ opacity: 1, scale: 1, rotation: -14, duration: 0.14, ease: "power4.in" }}, {round(pu(15)-0.14,3)});
      tl.to(["#r2","#stamp"], {{ y: -1500, rotation: -8, duration: 0.3, ease: "power3.in" }}, {round(t_out-0.3,3)});
      tl.to("#dark", {{ opacity: 0.25, duration: 0.2 }}, {round(t_out,3)});
      tl.fromTo("#e-band", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.25 }}, {ENDS});
      tl.fromTo("#e-1", {{ opacity: 0, scale: 1.4 }}, {{ opacity: 1, scale: 1, duration: 0.18, ease: "expo.out" }}, {ENDS});
      tl.fromTo("#e-2", {{ opacity: 0, y: 16 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }}, {round(ENDS+0.2,3)});
      tl.fromTo("#e-3", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3 }}, {round(ENDS+0.4,3)});
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
'''
open(OUT,"w").write(page); print("ok caps",len(CAP),"END",END,"ENDS",ENDS)
