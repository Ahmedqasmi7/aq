# v7 page (v6 + see-through knockouts, larger type, freeze fade before the reveal, caption collision fixed): restrained luxury typography (Cinzel), knockout titles only on $1,635 / ALCOHOL / VELARIO,
# hit-synced camera pops, no white flashes, no wobble.
import json, sys, html
shots=json.load(open(sys.argv[1])); T=json.load(open(sys.argv[2])); OUT=sys.argv[3]
P=T["P"]; drop=T["drop"]; climax=T["climax"]; Fe=T["Fe"]; END=T["END"]
st=lambda i: P[i]["t"]; en=lambda i: P[i]["e"]; pu=lambda i: P[i]["punch"]
# caption groups (start, end, [(t, cls, text)])
G=[
 (st(1),st(2)-0.1,[(st(1),"cap","THREE BOTTLES OF"),(st(1)+0.9,"cap","DESIGNER PERFUME.")]),
 (st(2),pu(3)-0.02,[(st(2),"cap","NOW ASK YOURSELF"),(st(3),"cap gold","WHAT DID YOU PAY FOR?")]),
 (pu(3),pu(5)-0.02,[(st(4),"cap","MOST OF WHAT'S INSIDE")]),
 (st(6),pu(7)-0.02,[(st(6),"cap","THE REST?")]),
 (pu(7),pu(8)-0.02,[(pu(7),"capL","A BILLBOARD.")]),
 (pu(8),pu(9)-0.02,[(pu(8),"capL","A RED CARPET.")]),
 (pu(9),pu(10)-0.02,[(pu(9),"capL","A FAMOUS FACE.")]),
 (pu(10),pu(12)-0.92,[(pu(10),"cap","AND A NAME"),(pu(11)-0.4,"capL gold","YOU WERE TAUGHT"),(pu(11),"capL gold","TO WANT.")]),
 (pu(12)-0.9,pu(13)-0.02,[(pu(12)-0.9,"cap","SO WHO CHOSE"),(pu(12),"capL","THAT BOTTLE?")]),
 (pu(13),pu(14)-0.02,[(pu(13),"huge","YOU...")]),
 (pu(14),en(14)+0.45,[(pu(14),"huge gold","OR THEM?")]),
 (st(16)+0.1,pu(16)+0.9,[(st(16)+0.1,"lux","THE BRAND"),(st(16)+0.9,"lux","THE DESIGNER HOUSES"),(pu(16)-0.75,"luxL gold","DON'T WANT"),(pu(16)-0.4,"luxL gold","YOU TO FIND.")]),
 (st(17),pu(18)-0.02,[(st(17),"num","35%"),(st(17)+0.6,"label","PERFUME OIL")]),
 (pu(18),st(19)-0.02,[(pu(18),"luxL gold","EXTRAIT"),(pu(18)+0.2,"label","DE PARFUM")]),
 (st(19),st(20)-0.02,[(st(19),"num","10+"),(st(19)+0.5,"label","HOURS ON SKIN")]),
 (st(20),pu(21)-0.02,[(st(20),"lux","INSPIRED BY"),(st(20)+0.7,"lux","THE SCENTS"),(pu(20)-0.5,"luxL gold","YOU ALREADY LOVE.")]),
 (pu(21)-0.3,pu(22)-0.02,[(pu(21)-0.3,"num","1/6"),(pu(21),"label","OF THE COST")]),
 (pu(22),pu(23)-0.02,[(pu(22),"num w","ANY 3")]),
 (pu(23),st(24)-0.02,[(pu(23),"num","$129")]),
 (st(24),st(25)-0.02,[(st(24)+0.1,"lux","NOW YOU KNOW.")]),
 (st(25),climax,[(st(25),"lux","SO..."),(st(26),"luxL","WHAT WILL YOU"),(st(26)+0.3,"luxL gold","PAY FOR")]),
 (climax,Fe-0.05,[(climax,"huge gold","NEXT?")]),
]
KO=[(0.0,st(1)-0.2,["$1,635"],200,"reveal"),(pu(5),en(5)+0.3,["ALCOHOL."],150,"cut"),(drop,st(16)-0.02,["VELARIO"],170,"through")]
HITS=[p["punch"] for p in P if p["pw"]>=2 and p["i"] not in (27,28)]
grp=[]; js=[]
for gi,(a,b,items) in enumerate(G):
    inner="".join(f'<div id="g{gi}-{k}" class="t {c}">{html.escape(t)}</div>' for k,(t0,c,t) in enumerate(items))
    grp.append(f'<div id="g{gi}" class="grp">{inner}</div>')
    js.append(f'show("#g{gi}",{round(a,3)},{round(b,3)});')
    for k,(t0,c,t) in enumerate(items): js.append(f'rise("#g{gi}-{k}",{round(t0,3)});')
kos=[]
for ki,(a,b,lines,px,ex) in enumerate(KO):
    txt="<br>".join(html.escape(l) for l in lines)
    bg={"reveal":"rgba(0,0,0,0.68)","cut":"rgba(0,0,0,0.62)"}.get(ex,"#000")
    kos.append(f'<div id="ko{ki}" class="ko" style="font-size:{px}px;background:{bg}">{txt}</div><div id="kl{ki}" class="kl" style="font-size:{px}px">{txt}</div>')
    js.append(f'tl.fromTo(["#ko{ki}","#kl{ki}"],{{opacity:0,scale:1.12}},{{opacity:1,scale:1,duration:{0.6 if a==0 else 0.25},ease:"expo.out"}},{round(a,3)});')
    js.append(f'tl.fromTo(["#ko{ki}","#kl{ki}"],{{scale:1}},{{scale:1.05,duration:{round(b-a-0.3-(0.35 if a==0 else 0)-(0.42 if ex=='through' else 0),3)},ease:"none",immediateRender:false}},{round(a+(0.6 if a==0 else 0.25),3)});')
    if ex=="reveal":
        js.append(f'tl.to("#ko{ki}",{{opacity:0,duration:0.5,ease:"power2.inOut"}},{round(b-0.5,3)});'); js.append(f'tl.to("#kl{ki}",{{opacity:0,duration:0.3}},{round(b,3)});')
    elif ex=="through":
        js.append(f'tl.to(["#ko{ki}","#kl{ki}"],{{scale:6,duration:0.45,ease:"expo.in",immediateRender:false}},{round(b-0.45,3)});'); js.append(f'tl.set(["#ko{ki}","#kl{ki}"],{{opacity:0}},{round(b,3)});')
    else: js.append(f'tl.set(["#ko{ki}","#kl{ki}"],{{opacity:0}},{round(b,3)});')
cam=[]
for s in shots:
    t=s["t"]; d=round(s["end"]-t,3)
    if s["src"]=="BLACK" or t>=Fe-0.01: continue   # v7: end card frame locked (label typo stays under the mask)
    cam.append(f'tl.fromTo("#pic",{{scale:1.0}},{{scale:{1.05 if d>0.6 else 1.025},duration:{d},ease:"none"}},{t});')
for h in HITS:   # punch: the frame kicks with the hit
    cam.append(f'tl.fromTo("#cam",{{scale:1.045}},{{scale:1.0,duration:0.22,ease:"expo.out"}},{h});')
ENDD=round(END-Fe,3)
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
      #cam {{ position: absolute; inset: 0; }}
      #pic {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; }}
      #shade {{ position: absolute; inset: 0; background: linear-gradient(180deg, rgba(0,0,0,0.45) 0%, rgba(0,0,0,0.42) 34%, rgba(0,0,0,0.0) 58%, rgba(0,0,0,0.30) 100%); }}
      #vig {{ position: absolute; inset: 0; background: radial-gradient(ellipse at 50% 50%, rgba(0,0,0,0) 55%, rgba(0,0,0,0.55) 100%); }}
      #glow {{ position: absolute; inset: 0; background: radial-gradient(ellipse at 50% 40%, rgba(214,178,106,0.55) 0%, rgba(214,178,106,0) 65%); mix-blend-mode: screen; opacity: 0; }}
      #hair {{ position: absolute; left: 140px; right: 140px; top: 959px; height: 2px; background: linear-gradient(90deg, rgba(214,178,106,0), #d6b26a, rgba(214,178,106,0)); transform-origin: 50% 50%; opacity: 0; }}
      .scene {{ position: absolute; inset: 0; }}
      .grp {{ position: absolute; left: 60px; right: 60px; top: 380px; height: 520px; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 14px; opacity: 0; }}
      .t {{ font-family: "Cinzel", serif; font-weight: 500; color: var(--ink); text-align: center; line-height: 1.05; white-space: nowrap; letter-spacing: 0.06em;
        text-shadow: 0 2px 18px rgba(0,0,0,0.75), 0 0 60px rgba(0,0,0,0.5); }}
      .cap {{ font-size: 68px; }}
      .capL {{ font-size: 86px; font-weight: 600; }}
      .lux {{ font-size: 62px; letter-spacing: 0.1em; }}
      .luxL {{ font-size: 76px; letter-spacing: 0.06em; font-weight: 600; }}
      .huge {{ font-size: 150px; font-weight: 600; letter-spacing: 0.04em; }}
      .num {{ font-size: 230px; font-weight: 500; color: var(--gold); letter-spacing: 0.02em; }}
      .w {{ color: var(--ink); font-size: 200px; }}
      .gold {{ color: var(--gold); }}
      .label {{ font-family: "Glacial Indifference", sans-serif; font-weight: 700; font-size: 42px; letter-spacing: 0.36em; color: var(--ink); padding-left: 0.36em; }}
      .ko {{ position: absolute; inset: 0; background: #000; color: #fff; display: flex; align-items: center; justify-content: center; text-align: center;
        font-family: "Cinzel", serif; font-weight: 800; line-height: 1.05; letter-spacing: 0.03em; mix-blend-mode: multiply; opacity: 0; padding-bottom: 260px; }}
      .kl {{ position: absolute; inset: 0; display: flex; align-items: center; justify-content: center; text-align: center; color: transparent;
        font-family: "Cinzel", serif; font-weight: 800; line-height: 1.05; letter-spacing: 0.03em; -webkit-text-stroke: 1.5px rgba(214,178,106,0.9); opacity: 0; padding-bottom: 260px; }}
      #s-end .e {{ position: absolute; left: 0; right: 0; text-align: center; color: var(--ink); text-shadow: 0 3px 14px rgba(0,0,0,0.85); }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-layout-allow-blank data-start="0" data-duration="{END}" data-width="1080" data-height="1920">
      <div id="cam">
        <video id="pic" class="clip" src="assets/reel7_picture.mp4" muted playsinline data-start="0" data-duration="{END}" data-track-index="0"></video>
      </div>
      <div id="shade" class="clip" data-start="0" data-duration="{END}" data-track-index="1"></div>
      <div id="vig" class="clip" data-start="0" data-duration="{END}" data-track-index="2"></div>
      <div id="dim" class="clip" data-start="0" data-duration="{Fe}" data-track-index="7" style="position:absolute;inset:0;background:#030303;opacity:0"></div>
      <div id="s-type" class="scene clip" data-start="0" data-duration="{Fe}" data-track-index="3" data-layout-allow-overlap data-layout-allow-occlusion>
        {"".join(grp)}
        <div id="hair"></div>
      </div>
      <div id="s-ko" class="scene clip" data-start="0" data-duration="{Fe}" data-track-index="4" data-layout-allow-overlap data-layout-allow-occlusion>
        {"".join(kos)}
      </div>
      <div id="s-end" class="scene clip" data-start="{Fe}" data-duration="{ENDD}" data-track-index="5">
        <div id="e-fade" style="position:absolute;left:0;right:0;top:0;height:700px;background:linear-gradient(180deg,#030303 0px,#030303 360px,rgba(3,3,3,0.85) 470px,rgba(3,3,3,0) 700px)"></div>
        <div id="e-mask" style="position:absolute;left:0;right:0;top:1414px;bottom:0;background:linear-gradient(180deg,rgba(3,3,3,0) 0px,#030303 12px)"></div>
        <div id="e-5" class="e" style="top:1520px;font-family:Cinzel,serif;font-size:46px;letter-spacing:0.18em;color:var(--gold);padding-left:0.18em">EXTRAIT DE PARFUM</div>
        <div id="e-6" class="e" style="top:1600px;font-family:'Glacial Indifference',sans-serif;font-weight:700;font-size:30px;letter-spacing:0.3em;padding-left:0.3em">35% PERFUME OIL · 10+ HOURS</div>
        <div id="e-w" class="e" style="top:280px;font-family:Cinzel,serif;font-size:120px;letter-spacing:0.16em;color:var(--gold);padding-left:0.16em">VELARIO</div>
        <div id="e-l" style="position:absolute;left:390px;width:300px;top:432px;height:1px;background:rgba(214,178,106,0.8)"></div>
        <div id="e-1" class="e" style="top:458px;font-family:Cinzel,serif;font-size:58px;letter-spacing:0.08em">ANY 3 FOR $129</div>
        <div id="e-4" class="e" style="top:540px;font-family:Cinzel,serif;font-size:42px;letter-spacing:0.14em">WEARVELARIO.COM</div>
        <div id="e-2" class="e" style="top:608px;font-family:'Glacial Indifference',sans-serif;font-weight:700;font-size:28px;letter-spacing:0.16em;color:var(--gold)">FREE US SHIPPING ON 2+ · 30-DAY RETURNS</div>
      </div>
      <div id="glow" class="clip" data-start="0" data-duration="{END}" data-track-index="6"></div>
      <audio id="mix" src="assets/audio/reel7_mix.wav" data-start="0" data-duration="{END}"></audio>
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      tl.set("#glow", {{ opacity: 0 }}, 0); tl.set("#dim", {{ opacity: 0 }}, 0); tl.set("#pic", {{ scale: 1 }}, 0); tl.set("#cam", {{ x: 0, y: 0, scale: 1 }}, 0);
      function show(s, a, b) {{ tl.set(s, {{ opacity: 1 }}, a); tl.to(s, {{ opacity: 0, duration: 0.12 }}, b - 0.12); }}
      function rise(s, t) {{ tl.fromTo(s, {{ opacity: 0, y: 18, scale: 1.04 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.45, ease: "power3.out" }}, t); }}
      {chr(10).join("      "+c for c in cam)}
      {chr(10).join("      "+c for c in js)}
      tl.fromTo("#hair", {{ opacity: 0, scaleX: 0.02 }}, {{ opacity: 1, scaleX: 1, duration: {round(drop-en(14)-0.5,3)}, ease: "power2.in" }}, {round(en(14)+0.5,3)});
      tl.set("#hair", {{ opacity: 0 }}, {drop});
      tl.fromTo("#dim", {{ opacity: 0.25 }}, {{ opacity: 0.9, duration: {round(drop-pu(13)-0.2,3)}, ease: "power1.in" }}, {pu(13)});
      tl.set("#dim", {{ opacity: 0 }}, {drop});
      tl.fromTo("#glow", {{ opacity: 0.7 }}, {{ opacity: 0, duration: 0.6, ease: "power2.out" }}, {drop});
      tl.fromTo("#glow", {{ opacity: 0.45 }}, {{ opacity: 0, duration: 0.5 }}, {pu(23)});
      tl.set("#cam", {{ y: 290 }}, {Fe}); tl.set("#pic", {{ scale: 1 }}, {Fe});
      tl.fromTo("#glow", {{ opacity: 0.5 }}, {{ opacity: 0, duration: 0.8 }}, {Fe});
      tl.fromTo("#e-w", {{ opacity: 0, scale: 1.08 }}, {{ opacity: 1, scale: 1, duration: 0.9, ease: "power3.out" }}, {Fe});
      tl.fromTo("#e-l", {{ opacity: 0, scaleX: 0 }}, {{ opacity: 1, scaleX: 1, duration: 0.6, ease: "power2.out" }}, {round(Fe+0.4,3)});
      tl.fromTo("#e-1", {{ opacity: 0, y: 14 }}, {{ opacity: 1, y: 0, duration: 0.5, ease: "power3.out" }}, {round(Fe+0.6,3)});
      tl.fromTo("#e-4", {{ opacity: 0, y: 14 }}, {{ opacity: 1, y: 0, duration: 0.5, ease: "power3.out" }}, {st(28)});
      tl.fromTo(["#e-5","#e-6"], {{ opacity: 0 }}, {{ opacity: 1, duration: 0.6 }}, {round(Fe+0.9,3)});
      tl.fromTo("#e-2", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.5 }}, {round(st(28)+0.3,3)});
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
'''
open(OUT,"w").write(page); print("ok groups",len(G))
