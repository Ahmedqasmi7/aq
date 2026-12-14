import json, sys, html
shots=json.load(open(sys.argv[1])); END=42.35
O=[0.0]*0
def T(vo,off): return round(vo+off,3)
G=[
(T(0.40,0),T(3.52,0),[(T(0.48,0),"big","WHY DID YOU PAY"),(T(1.04,0),"huge serif gold","$1,635"),(T(2.24,0),"mid","FOR PERFUME?")]),
(T(3.52,0),T(5.60,0),[(T(3.52,0),"mid","DID YOU KNOW"),(T(4.04,0),"big","MOST OF IT IS"),(T(4.56,0),"huge2 serif steel","ALCOHOL?")]),
(T(5.60,0),T(7.84,0),[(T(5.80,0),"big","THE BILLBOARD?"),(T(6.64,0),"mid gold","YOU PAID FOR THAT.")]),
(T(7.84,0),T(10.28,0),[(T(7.84,0),"big","THE RED CARPET?"),(T(8.88,0),"mid2 gold","YOU PAID FOR THAT TOO.")]),
(T(10.28,0),T(13.20,0),[(T(10.28,0),"mid2","THE NAME ON THE BOTTLE?"),(T(11.52,0),"big","THAT'S MOST"),(T(12.08,0),"big gold","OF THE PRICE.")]),
(T(13.20,0),15.05,[(T(13.20,0),"big","STILL THINK"),(T(13.60,0),"serifL serif","THAT'S LUXURY?")]),
(T(14.80,.27),17.0,[(T(14.80,.27),"mid2","WHAT IF YOU'D BOUGHT"),(T(15.52,.27),"big gold","THIS INSTEAD?")]),
(17.0,T(17.96,.2),[(T(16.88,.2),"word serif gold","VELARIO")]),
(T(17.96,.2),T(19.96,.2),[(T(17.96,.2),"huge serif gold","35%"),(T(18.88,.2),"label","PERFUME OIL")]),
(T(19.96,.2),T(21.12,.2),[(T(19.96,.2),"big","TRUE"),(T(20.24,.2),"huge2 serif","EXTRAIT")]),
(T(21.12,.2),T(23.08,.2),[(T(21.12,.2),"huge serif gold","10+"),(T(21.68,.2),"label","HOURS ON SKIN")]),
(T(23.08,.2),25.45,[(T(23.08,.2),"big","SMALL BATCH."),(T(24.08,.2),"label","MADE IN USA")]),
(25.45,T(28.36,.3),[(T(25.60,.3),"big","INSPIRED BY"),(T(26.12,.3),"mid","THE DESIGNER SCENTS"),(T(27.04,.3),"mid gold","YOU ALREADY LOVE.")]),
(T(28.36,.3),30.65,[(T(28.64,.3),"huge serif gold","1/6"),(T(29.04,.3),"big","OF THE COST.")]),
(30.65,31.625,[(T(30.12,.7),"huge serif","ANY 3")]),
(31.625,32.925,[(31.66,"huge serif gold","$129"),(32.0,"label","FREE US SHIPPING ON 2+")]),
(32.925,34.55,[(32.925,"mid","DON'T LOVE IT?"),(T(32.92,.7),"big gold","SEND IT BACK.")]),
(T(33.96,.85),37.15,[(T(33.96,.85),"mid","SO WHY ARE YOU"),(T(34.56,.85),"big","STILL PAYING"),(T(35.24,.85),"serifL serif gold","FOR THE LOGO?")]),
]
groups_html=[]; js=[]
for gi,(a,b,items) in enumerate(G):
    inner="".join(f'<div id="g{gi}-{k}" class="t {c}">{html.escape(t)}</div>' for k,(t0,c,t) in enumerate(items))
    groups_html.append(f'<div id="g{gi}" class="grp">{inner}</div>')
    js.append(f'show("#g{gi}",{a},{b});')
    for k,(t0,c,t) in enumerate(items):
        js.append(f'up("#g{gi}-{k}",{t0});' if "label" in c else f'slam("#g{gi}-{k}",{t0});')
cam=[]; jl=[1.0,1.16,1.07]; jk=0
for s in shots:
    t=s["t"]; d=round(s["end"]-t,3); kind=s["kind"]
    if s["clip"]=="BLACK": continue
    if kind=="freeze":
        cam.append(f'tl.fromTo("#pic",{{x:0,rotation:0,scale:1.0}},{{scale:1.16,duration:{d},ease:"power1.inOut"}},{t});')
        cam.append(f'tl.fromTo("#flash",{{opacity:0.45}},{{opacity:0,duration:0.18}},{t});'); cam.append(f'shake({t},0.12,6);')
    elif s["clip"] in ("AZU","IMA"):
        cam.append(f'tl.fromTo("#pic",{{x:-40,rotation:-1.6,scale:1.06}},{{x:40,rotation:1.6,scale:1.14,duration:{d},ease:"sine.inOut"}},{t});')
    elif kind=="slow":
        cam.append(f'tl.fromTo("#pic",{{x:0,rotation:0,scale:1.02}},{{scale:1.12,duration:{d},ease:"none"}},{t});')
    elif s["whip"]:
        cam.append(f'tl.fromTo("#pic",{{x:-80,rotation:0,scale:1.12}},{{x:0,scale:1.03,duration:{min(.16,d)},ease:"expo.out"}},{t});')
        if d>0.18: cam.append(f'tl.fromTo("#pic",{{scale:1.03}},{{scale:1.07,duration:{round(d-.16,3)},ease:"none",immediateRender:false}},{round(t+.16,3)});')
    elif s["first"]:
        cam.append(f'tl.fromTo("#pic",{{x:0,rotation:0,scale:1.18}},{{x:0,scale:1.0,duration:{min(.3,d)},ease:"expo.out"}},{t});')
        if d>0.32: cam.append(f'tl.fromTo("#pic",{{scale:1.0}},{{scale:1.05,duration:{round(d-.3,3)},ease:"none",immediateRender:false}},{round(t+.3,3)});')
    else:
        jk+=1; a=jl[jk%3]
        cam.append(f'tl.fromTo("#pic",{{x:0,rotation:0,scale:{a}}},{{scale:{round(a+0.035,3)},duration:{d},ease:"none"}},{t});')
page=f'''<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="assets/gsap.min.js"></script>
    <style>
      @font-face {{ font-family: "Cinzel"; src: url("assets/fonts/Cinzel.woff2") format("woff2"); font-weight: 400 900; }}
      @font-face {{ font-family: "Glacial Indifference"; src: url("assets/fonts/Glacial-700.woff2") format("woff2"); font-weight: 700; }}
      :root {{ --ground: #050505; --gold: #d4ae66; --ink: #f4f1ea; --steel: #9fc0dc; }}
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: var(--ground); }}
      #root {{ position: relative; width: 100%; height: 100%; background: var(--ground); overflow: hidden; }}
      #cam {{ position: absolute; inset: 0; }}
      #pic {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; }}
      #shade {{ position: absolute; inset: 0;
        background: linear-gradient(180deg, rgba(0,0,0,0.30) 0%, rgba(0,0,0,0.55) 18%, rgba(0,0,0,0.45) 40%, rgba(0,0,0,0.05) 62%, rgba(0,0,0,0.35) 100%); }}
      #flash {{ position: absolute; inset: 0; background: #fff; opacity: 0; }}
      #gflash {{ position: absolute; inset: 0; background: radial-gradient(ellipse at 50% 30%, #f3d48f 0%, #d4ae66 45%, rgba(212,174,102,0) 80%); opacity: 0; mix-blend-mode: screen; }}
      .scene {{ position: absolute; inset: 0; }}
      .grp {{ position: absolute; left: 70px; right: 70px; top: 300px; height: 560px; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 6px; opacity: 0; }}
      .t {{ font-family: "Glacial Indifference", sans-serif; font-weight: 700; color: var(--ink); text-align: center; line-height: 1.0; white-space: nowrap;
        text-shadow: 0 4px 10px rgba(0,0,0,0.65), 0 0 50px rgba(0,0,0,0.6); }}
      .big {{ font-size: 98px; letter-spacing: 0.01em; }}
      .mid {{ font-size: 80px; }}
      .mid2 {{ font-size: 66px; }}
      .serifL {{ font-size: 104px; }}
      .huge {{ font-size: 190px; }}
      .huge2 {{ font-size: 150px; }}
      .word {{ font-size: 168px; letter-spacing: 0.1em; }}
      .serif {{ font-family: "Cinzel", serif; font-weight: 500; }}
      .gold {{ color: var(--gold); }}
      .steel {{ color: var(--steel); }}
      .label {{ font-size: 46px; letter-spacing: 0.3em; color: var(--gold); margin-top: 18px; }}
      .small {{ font-size: 32px; letter-spacing: 0.12em; color: var(--ink); }}
      #strike {{ position: absolute; left: 190px; width: 700px; top: 576px; height: 12px; background: rgba(212,174,102,0.95); transform-origin: left center; box-shadow: 0 3px 14px rgba(0,0,0,0.7); }}
      #s-end .e {{ position: absolute; left: 0; right: 0; text-align: center; color: var(--ink); text-shadow: 0 3px 12px rgba(0,0,0,0.8); }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-layout-allow-blank data-start="0" data-duration="{END}" data-width="1080" data-height="1920">
      <div id="cam">
        <video id="pic" class="clip" src="assets/reel4_picture.mp4" muted playsinline data-start="0" data-duration="{END}" data-track-index="0"></video>
      </div>
      <div id="shade" class="clip" data-start="0" data-duration="{END}" data-track-index="1"></div>
      <div id="s-type" class="scene clip" data-start="0" data-duration="37.15" data-track-index="2" data-layout-allow-overlap data-layout-allow-occlusion>
        {"".join(groups_html)}
      </div>
      <div id="s-end" class="scene clip" data-start="37.15" data-duration="{round(END-37.15,2)}" data-track-index="3">
        <div id="e-fade" style="position:absolute;left:0;right:0;top:0;height:640px;background:linear-gradient(180deg,#050505 0px,#050505 330px,rgba(5,5,5,0.85) 420px,rgba(5,5,5,0) 640px)"></div>
        <div id="e-w" class="e" style="top:290px;font-family:Cinzel,serif;font-size:124px;letter-spacing:0.12em;color:var(--gold)">VELARIO</div>
        <div id="e-1" class="e" style="top:440px;font-family:Cinzel,serif;font-size:66px">ANY 3 FOR $129</div>
        <div id="e-4" class="e" style="top:530px;font-family:Cinzel,serif;font-size:46px;letter-spacing:0.12em">WEARVELARIO.COM</div>
        <div id="e-2" class="e" style="top:598px;font-family:'Glacial Indifference',sans-serif;font-weight:700;font-size:26px;letter-spacing:0.14em;color:var(--gold)">FREE US SHIPPING ON 2+ · 30-DAY RETURNS</div>
      </div>
      <div id="flash" class="clip" data-start="0" data-duration="{END}" data-track-index="4"></div>
      <div id="gflash" class="clip" data-start="0" data-duration="{END}" data-track-index="5"></div>
      <audio id="mix" src="assets/audio/reel4_mix.wav" data-start="0" data-duration="{END}"></audio>
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      const F = 1 / 30;
      tl.set("#flash", {{ opacity: 0 }}, 0); tl.set("#gflash", {{ opacity: 0 }}, 0); tl.set("#cam", {{ x: 0, y: 0 }}, 0);
      function show(s, a, b) {{ tl.set(s, {{ opacity: 1 }}, a); tl.set(s, {{ opacity: 0 }}, b - 0.001); }}
      function slam(s, t) {{ tl.fromTo(s, {{ opacity: 0, scale: 1.7 }}, {{ opacity: 1, scale: 1, duration: 0.12, ease: "back.out(2.2)" }}, t); }}
      function up(s, t) {{ tl.fromTo(s, {{ opacity: 0, y: 24 }}, {{ opacity: 1, y: 0, duration: 0.2, ease: "power3.out" }}, t); }}
      function pop(s, t, a) {{ tl.fromTo(s, {{ opacity: a }}, {{ opacity: 0, duration: 0.14, ease: "power2.out" }}, t); }}
      function shake(t, d, amp) {{ const n = Math.round(d / F); for (let i = 0; i < n; i++) {{ const k = amp * (1 - i / n);
        tl.set("#cam", {{ x: (i % 2 ? 1 : -1) * k * ((i * 7) % 3 + 1) / 3, y: (i % 3 - 1) * k * 0.7 }}, t + i * F); }} tl.set("#cam", {{ x: 0, y: 0 }}, t + n * F); }}
      {chr(10).join("      "+c for c in cam)}
      {chr(10).join("      "+c for c in js)}
      tl.fromTo("#flash", {{ opacity: 0.85 }}, {{ opacity: 0, duration: 0.35, ease: "power2.out" }}, 17.0); shake(17.0, 0.35, 14);
      tl.fromTo("#flash", {{ opacity: 0.6 }}, {{ opacity: 0, duration: 0.25 }}, 30.65); shake(30.65, 0.25, 10);
      tl.fromTo("#gflash", {{ opacity: 0.7 }}, {{ opacity: 0, duration: 0.4, ease: "power2.out" }}, 31.66);
      tl.set("#cam", {{ x: 0, y: 300 }}, 37.15); tl.set("#pic", {{ x: 0, rotation: 0 }}, 37.15);
      tl.fromTo("#flash", {{ opacity: 0.5 }}, {{ opacity: 0, duration: 0.3 }}, 37.15);
      tl.fromTo("#e-w", {{ opacity: 0, scale: 1.3 }}, {{ opacity: 1, scale: 1, duration: 0.4, ease: "expo.out" }}, 37.4);
      up("#e-1", 38.28); up("#e-4", 40.18); up("#e-2", 40.5);
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
'''
open(sys.argv[2],"w").write(page)
