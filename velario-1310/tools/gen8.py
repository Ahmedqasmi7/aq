# v8 page: captions timed to the spoken WORD (ElevenLabs word timestamps, take B at 1.1x), smooth push-in transitions,
# no knockouts, no flashes. VELARIO appears only on "Velario Fragrances." The last frame is the question + offer.
import json, sys, html
shots=json.load(open(sys.argv[1])); T=json.load(open(sys.argv[2])); OUT=sys.argv[3]
P=T["P"]; END=T["END"]; K=1.1
def W(i,w):   # placed time of a word spoken at w (seconds in original take B) inside chunk i
    return round(P[i]["t"]+(w/K-P[i]["a"]),3)
st=lambda i: P[i]["t"]; pu=lambda i: P[i]["punch"]
nx=lambda i: P[i+1]["t"]-0.06
G=[
 (W(0,0.16),nx(0),[(W(0,0.16),"num","$1,635")]),
 (st(1),nx(1),[(st(1),"cap","FOR THREE BOTTLES OF"),(W(1,3.20),"capL","DESIGNER PERFUME.")]),
 (st(2),pu(3)-0.06,[(st(2),"cap","MOST OF IT?")]),
 (pu(3),nx(3),[(pu(3),"huge","ALCOHOL.")]),
 (st(4),pu(5)-0.06,[(st(4),"cap","THE REST?")]),
 (pu(5),pu(6)-0.06,[(pu(5),"capL","A BILLBOARD.")]),
 (pu(6),pu(7)-0.06,[(pu(6),"capL","A RED CARPET.")]),
 (pu(7),nx(7),[(pu(7),"capL","A FAMOUS FACE.")]),
 (st(8),nx(8),[(st(8),"cap","YOU'RE NOT PAYING"),(W(8,11.56)-0.25,"cap","FOR THE SCENT.")]),
 (st(9),nx(9)+0.25,[(st(9),"cap","YOU'RE PAYING FOR"),(pu(9),"huge gold","THE NAME.")]),
 (st(10),nx(10),[(W(10,14.40),"lux","WE'RE THE BRAND"),(W(10,14.72),"lux","THE DESIGNER HOUSES"),(W(10,15.68),"luxL gold","DON'T WANT"),(W(10,16.30),"luxL gold","YOU TO FIND.")]),
 (st(11),nx(11),[(pu(11),"num","35%"),(W(11,18.72)-0.2,"label","PERFUME OIL")]),
 (st(12),nx(12),[(pu(12),"luxL gold","EXTRAIT"),(pu(12)+0.25,"label","DE PARFUM")]),
 (st(13),nx(13),[(pu(13),"num","10+"),(W(13,21.20),"label","HOURS ON SKIN")]),
 (st(14),nx(14),[(W(14,22.48),"lux","INSPIRED BY"),(W(14,23.24),"lux","THE SCENTS"),(W(14,23.76),"luxL gold","YOU ALREADY LOVE.")]),
 (st(15),nx(15),[(pu(15),"num","1/6"),(W(15,25.60)-0.15,"label","OF THE COST")]),
 (pu(16),nx(17)+0.02,[(pu(16),"brand","VELARIO"),(W(16,26.88),"label","FRAGRANCES"),(W(17,28.04),"lux","DESIGNER-INSPIRED"),(W(17,28.96),"luxL gold","EXTRAITS THAT LAST.")]),
 (pu(18)-0.05,END,[(pu(18)-0.05,"lux","SO..."),(W(19,31.40),"luxL","WILL YOU STILL SPEND"),(W(19,32.60),"luxL","YOUR HARD-EARNED MONEY"),(W(19,33.24),"huge gold","ON A NAME?")]),
]
HITS=[p["punch"] for p in P if p["pw"]>=2 and p["i"]!=19]
PUSH=[0.0,st(10)-0.03,st(11)-0.03,st(16)-0.03,st(18)-0.03]          # section changes: smooth push-in landings
grp=[]; js=[]
for gi,(a,b,items) in enumerate(G):
    inner="".join(f'<div id="g{gi}-{k}" class="t {c}">{html.escape(t)}</div>' for k,(t0,c,t) in enumerate(items))
    grp.append(f'<div id="g{gi}" class="grp{" low" if gi==len(G)-1 else ""}">{inner}</div>')
    js.append(f'show("#g{gi}",{round(a,3)},{round(b,3)});')
    for k,(t0,c,t) in enumerate(items): js.append(f'rise("#g{gi}-{k}",{round(t0,3)});')
cam=[]
for s in shots:
    t=s["t"]; d=round(s["end"]-t,3)
    cam.append(f'tl.fromTo("#pic",{{scale:1.0}},{{scale:{1.06 if d>0.8 else 1.03},duration:{d},ease:"none"}},{t});')
for h in HITS: cam.append(f'tl.fromTo("#cam",{{scale:1.035}},{{scale:1.0,duration:0.25,ease:"expo.out"}},{h});')
for p in PUSH[1:]: cam.append(f'tl.fromTo("#zoom",{{scale:1.12}},{{scale:1.0,duration:0.42,ease:"power3.out"}},{round(p,3)});')
E0=round(P[19]["e"]+0.15,3)
page=f'''<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="assets/gsap.min.js"></script>
    <style>
      @font-face {{ font-family: "Cinzel"; src: url("assets/fonts/Cinzel.woff2") format("woff2"); font-weight: 400 900; }}
      @font-face {{ font-family: "Glacial Indifference"; src: url("assets/fonts/Glacial-700.woff2") format("woff2"); font-weight: 700; }}
      :root {{ --gold: #d6b26a; --ink: #f2eee6; }}
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: #030303; }}
      #root {{ position: relative; width: 100%; height: 100%; background: #030303; overflow: hidden; }}
      #zoom, #cam {{ position: absolute; inset: 0; }}
      #pic {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; }}
      #shade {{ position: absolute; inset: 0; background: linear-gradient(180deg, rgba(0,0,0,0.5) 0%, rgba(0,0,0,0.42) 36%, rgba(0,0,0,0.0) 60%, rgba(0,0,0,0.35) 100%); }}
      #vig {{ position: absolute; inset: 0; background: radial-gradient(ellipse at 50% 50%, rgba(0,0,0,0) 55%, rgba(0,0,0,0.55) 100%); }}
      #glow {{ position: absolute; inset: 0; background: radial-gradient(ellipse at 50% 38%, rgba(214,178,106,0.55) 0%, rgba(214,178,106,0) 65%); mix-blend-mode: screen; opacity: 0; }}
      .scene {{ position: absolute; inset: 0; }}
      .grp {{ position: absolute; left: 50px; right: 50px; top: 360px; height: 560px; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 14px; opacity: 0; }}
      .t {{ font-family: "Cinzel", serif; font-weight: 500; color: var(--ink); text-align: center; line-height: 1.05; white-space: nowrap; letter-spacing: 0.05em;
        text-shadow: 0 2px 18px rgba(0,0,0,0.8), 0 0 60px rgba(0,0,0,0.55); }}
      .cap {{ font-size: 70px; }}
      .capL {{ font-size: 88px; font-weight: 600; }}
      .lux {{ font-size: 62px; letter-spacing: 0.08em; }}
      .luxL {{ font-size: 74px; letter-spacing: 0.04em; font-weight: 600; }}
      .huge {{ font-size: 150px; font-weight: 600; letter-spacing: 0.03em; }}
      .num {{ font-size: 230px; font-weight: 500; color: var(--gold); letter-spacing: 0.02em; }}
      .brand {{ font-size: 168px; font-weight: 500; color: var(--gold); letter-spacing: 0.14em; padding-left: 0.14em; }}
      .gold {{ color: var(--gold); }}
      .label {{ font-family: "Glacial Indifference", sans-serif; font-weight: 700; font-size: 42px; letter-spacing: 0.36em; color: var(--ink); padding-left: 0.36em; }}
      .e {{ position: absolute; left: 0; right: 0; text-align: center; color: var(--ink); text-shadow: 0 3px 14px rgba(0,0,0,0.85); }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-layout-allow-blank data-start="0" data-duration="{END}" data-width="1080" data-height="1920">
      <div id="zoom"><div id="cam">
        <video id="pic" class="clip" src="assets/reel8_picture.mp4" muted playsinline data-start="0" data-duration="{END}" data-track-index="0"></video>
      </div></div>
      <div id="shade" class="clip" data-start="0" data-duration="{END}" data-track-index="1"></div>
      <div id="vig" class="clip" data-start="0" data-duration="{END}" data-track-index="2"></div>
      <div id="s-type" class="scene clip" data-start="0" data-duration="{END}" data-track-index="3" data-layout-allow-overlap data-layout-allow-occlusion>
        {"".join(grp)}
      </div>
      <div id="s-end" class="scene clip" data-start="{E0}" data-duration="{round(END-E0,3)}" data-track-index="4">
        <div id="e-fade" style="position:absolute;left:0;right:0;bottom:0;height:620px;background:linear-gradient(0deg,#030303 0px,#030303 300px,rgba(3,3,3,0.8) 420px,rgba(3,3,3,0) 620px)"></div>
        <div id="e-w" class="e" style="top:1430px;font-family:Cinzel,serif;font-size:76px;letter-spacing:0.18em;color:var(--gold);padding-left:0.18em">VELARIO</div>
        <div id="e-1" class="e" style="top:1540px;font-family:Cinzel,serif;font-size:52px;letter-spacing:0.08em">ANY 3 FOR $129</div>
        <div id="e-4" class="e" style="top:1614px;font-family:Cinzel,serif;font-size:40px;letter-spacing:0.14em">WEARVELARIO.COM</div>
        <div id="e-2" class="e" style="top:1680px;font-family:'Glacial Indifference',sans-serif;font-weight:700;font-size:28px;letter-spacing:0.16em;color:var(--gold)">FREE US SHIPPING ON 2+ · 30-DAY RETURNS</div>
      </div>
      <div id="glow" class="clip" data-start="0" data-duration="{END}" data-track-index="5"></div>
      <audio id="mix" src="assets/audio/reel8_mix.wav" data-start="0" data-duration="{END}"></audio>
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      tl.set("#glow", {{ opacity: 0 }}, 0); tl.set("#pic", {{ scale: 1 }}, 0); tl.set("#cam", {{ scale: 1 }}, 0); tl.set("#zoom", {{ scale: 1 }}, 0);
      function show(s, a, b) {{ tl.set(s, {{ opacity: 1 }}, a); tl.to(s, {{ opacity: 0, duration: 0.12 }}, b - 0.12); }}
      function rise(s, t) {{ tl.fromTo(s, {{ opacity: 0, y: 22, scale: 1.05 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.38, ease: "power3.out" }}, t); }}
      {chr(10).join("      "+c for c in cam)}
      {chr(10).join("      "+c for c in js)}
      tl.fromTo("#glow", {{ opacity: 0.75 }}, {{ opacity: 0, duration: 0.9, ease: "power2.out" }}, {pu(16)});
      tl.fromTo("#e-w", {{ opacity: 0, y: 14 }}, {{ opacity: 1, y: 0, duration: 0.6, ease: "power3.out" }}, {E0});
      tl.fromTo("#e-1", {{ opacity: 0, y: 14 }}, {{ opacity: 1, y: 0, duration: 0.5, ease: "power3.out" }}, {round(E0+0.25,3)});
      tl.fromTo("#e-4", {{ opacity: 0, y: 14 }}, {{ opacity: 1, y: 0, duration: 0.5, ease: "power3.out" }}, {round(E0+0.45,3)});
      tl.fromTo("#e-2", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.5 }}, {round(E0+0.65,3)});
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
'''
open(OUT,"w").write(page); print("ok groups",len(G),"E0",E0,"END",END)
