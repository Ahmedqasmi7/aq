import json, sys, html
cuts=json.load(open(sys.argv[1])); END=32.5
# groups: (t_in, t_out, [ (t, cls, text) ... ])  text may contain <g>..</g> for gold
G=[
(0.00,1.30,[(0.00,"big","YOU PAID"),(0.65,"huge serif gold","$1,635")]),
(1.30,2.60,[(1.30,"big","MOSTLY"),(1.625,"huge2 serif steel","ALCOHOL.")]),
(2.60,3.90,[(2.60,"big","THE"),(2.763,"big","BILLBOARD?")]),
(3.90,5.20,[(3.90,"big","YOU PAID"),(4.225,"big gold","FOR IT.")]),
(5.20,6.50,[(5.20,"big","THE RED"),(5.363,"big","CARPET?")]),
(6.50,7.80,[(6.50,"big","YOU PAID"),(6.825,"big gold","FOR IT.")]),
(7.80,9.10,[(7.80,"big","THE"),(7.963,"huge serif gold","NAME?")]),
(9.10,10.40,[(9.10,"big","THAT'S MOST"),(9.263,"big gold","OF THE PRICE.")]),
(10.40,11.70,[(10.40,"mid","SO WHAT'S ACTUALLY"),(10.563,"big gold","IN THE BOTTLE?")]),
(11.70,12.967,[(11.70,"huge2 serif","WATCH.")]),
(13.00,14.30,[(13.00,"word serif gold","VELARIO")]),
(14.30,15.60,[(14.30,"huge serif gold","35%"),(14.45,"label","PERFUME OIL")]),
(15.60,16.90,[(15.60,"huge2 serif","EXTRAIT"),(15.75,"label","DE PARFUM")]),
(16.90,18.20,[(16.90,"huge serif gold","10+"),(17.05,"label","HOURS ON SKIN")]),
(18.20,19.50,[(18.20,"big","SMALL BATCH"),(18.363,"label","MADE IN USA")]),
(19.50,20.80,[(19.50,"big","INSPIRED BY"),(19.825,"mid gold","YOUR FAVORITES.")]),
(20.80,21.45,[(20.80,"huge serif strikeme","$1,635")]),
(21.45,22.10,[(21.45,"huge serif","ANY 3")]),
(22.10,23.40,[(22.10,"huge serif gold","$129"),(22.45,"label","FREE US SHIPPING ON 2+")]),
(23.40,24.70,[(23.40,"mid","DON'T LOVE IT?"),(23.725,"big gold","SEND IT BACK.")]),
(24.70,26.00,[(24.70,"big","PAY FOR"),(24.863,"big gold","THE PERFUME.")]),
(26.00,27.30,[(26.00,"big","NOT"),(26.325,"huge2 serif gold","THE LOGO.")]),
]
groups_html=[]; js=[]
for gi,(a,b,items) in enumerate(G):
    inner="".join(f'<div id="g{gi}-{k}" class="t {c}">{html.escape(t)}</div>' for k,(t0,c,t) in enumerate(items))
    groups_html.append(f'<div id="g{gi}" class="grp">{inner}</div>')
    js.append(f'show("#g{gi}",{a},{b});')
    for k,(t0,c,t) in enumerate(items):
        if "label" in c: js.append(f'up("#g{gi}-{k}",{t0});')
        else: js.append(f'slam("#g{gi}-{k}",{t0});')
# strike on $1,635
js.append('tl.fromTo("#strike",{scaleX:0},{scaleX:1,duration:0.12,ease:"power3.in"},21.125);')
js.append('tl.set("#strike",{opacity:0},21.449);')
# camera moves per cut
cam=[]
for i,(t,clip,fl) in enumerate(cuts):
    t2=cuts[i+1][0] if i+1<len(cuts) else END; d=round(t2-t,3)
    if clip=="BLACK": continue
    down=abs((t/2.6)-round(t/2.6))<1e-3
    if "w" in fl:
        cam.append(f'tl.fromTo("#pic",{{x:-90,scale:1.14}},{{x:0,scale:1.04,duration:{min(0.18,d)},ease:"expo.out"}},{t});')
        if d>0.2: cam.append(f'tl.fromTo("#pic",{{scale:1.04}},{{scale:1.09,duration:{round(d-0.18,3)},ease:"none",immediateRender:false}},{round(t+0.18,3)});')
    elif down or t in (13.0,):
        cam.append(f'tl.fromTo("#pic",{{x:0,scale:1.22}},{{x:0,scale:1.0,duration:{min(0.3,d)},ease:"expo.out"}},{t});')
        if d>0.3: cam.append(f'tl.fromTo("#pic",{{scale:1.0}},{{scale:1.05,duration:{round(d-0.3,3)},ease:"none",immediateRender:false}},{round(t+0.3,3)});')
    else:
        a,b=(1.0,1.07) if i%2 else (1.1,1.02)
        cam.append(f'tl.fromTo("#pic",{{x:0,scale:{a}}},{{x:0,scale:{b},duration:{d},ease:"none"}},{t});')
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
      .big {{ font-size: 112px; letter-spacing: 0.01em; }}
      .mid {{ font-size: 92px; }}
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
        <video id="pic" class="clip" src="assets/reel3_picture.mp4" muted playsinline data-start="0" data-duration="{END}" data-track-index="0"></video>
      </div>
      <div id="shade" class="clip" data-start="0" data-duration="{END}" data-track-index="1"></div>
      <div id="s-type" class="scene clip" data-start="0" data-duration="28.6" data-track-index="2" data-layout-allow-overlap data-layout-allow-occlusion>
        {"".join(groups_html)}
        <div id="strike" data-layout-allow-overlap></div>
      </div>
      <div id="s-end" class="scene clip" data-start="28.6" data-duration="{round(END-28.6,2)}" data-track-index="3">
        <div id="e-fade" style="position:absolute;left:0;right:0;top:0;height:640px;background:linear-gradient(180deg,#050505 0px,#050505 330px,rgba(5,5,5,0.85) 420px,rgba(5,5,5,0) 640px)"></div>
        <div id="e-w" class="e" style="top:290px;font-family:Cinzel,serif;font-size:124px;letter-spacing:0.12em;color:var(--gold)">VELARIO</div>
        <div id="e-1" class="e" style="top:440px;font-family:Cinzel,serif;font-size:66px">ANY 3 FOR $129</div>
        <div id="e-4" class="e" style="top:530px;font-family:Cinzel,serif;font-size:46px;letter-spacing:0.12em">WEARVELARIO.COM</div>
        <div id="e-2" class="e" style="top:598px;font-family:'Glacial Indifference',sans-serif;font-weight:700;font-size:26px;letter-spacing:0.14em;color:var(--gold)">FREE US SHIPPING ON 2+ · 30-DAY RETURNS</div>
      </div>
      <div id="flash" class="clip" data-start="0" data-duration="{END}" data-track-index="4"></div>
      <div id="gflash" class="clip" data-start="0" data-duration="{END}" data-track-index="5"></div>
      <audio id="mix" src="assets/audio/reel3_mix.wav" data-start="0" data-duration="{END}"></audio>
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
      // strobe into the drop
      [12.1, 12.4, 12.6, 12.733, 12.833, 12.9, 12.95].forEach(t => pop("#flash", t, 0.35));
      [12.1, 12.4, 12.6, 12.733, 12.833, 12.9].forEach(t => tl.fromTo("#g9-0", {{ scale: 1.25 }}, {{ scale: 1, duration: 0.045, ease: "power2.out" }}, t));
      // drop
      tl.fromTo("#flash", {{ opacity: 0.95 }}, {{ opacity: 0, duration: 0.3, ease: "power2.out" }}, 13.0);
      shake(13.0, 0.45, 26);
      shake(22.1, 0.25, 14); tl.fromTo("#gflash", {{ opacity: 0.75 }}, {{ opacity: 0, duration: 0.35, ease: "power2.out" }}, 22.1);
      shake(0.65, 0.2, 12); shake(7.963, 0.2, 10); shake(26.325, 0.25, 12);
      // end card: rig drops the frame so the bottle sits under the type
      tl.set("#cam", {{ x: 0, y: 300 }}, 28.6);
      tl.fromTo("#flash", {{ opacity: 0.6 }}, {{ opacity: 0, duration: 0.25 }}, 28.6);
      tl.fromTo("#e-w", {{ opacity: 0, scale: 1.4 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "expo.out" }}, 28.6);
      up("#e-1", 28.925); up("#e-2", 29.25); up("#e-4", 29.25);
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
'''
open(sys.argv[2],"w").write(page)
