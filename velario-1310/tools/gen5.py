# v5 page: accelerating cut, Vox-style 3D card transitions on section changes, see-through (knockout) titles.
import json, sys, html
shots=json.load(open(sys.argv[1])); P=json.load(open(sys.argv[2])); vo=json.load(open(sys.argv[3])); OUT=sys.argv[4]
mk=P["marks"]; END=P["END"]; Fd,Fd2,Fq,Fc,Fe=mk["Fd"],mk["Fd2"],mk["Fq"],mk["Fc"],mk["Fe"]
def W(i,off=0.0): return round(vo[i]["t"]+0.06+off,3)
def E(i,off=0.0): return round(vo[i]["e"]+off,3)
fz_burn=[s for s in shots if s["clip"]=="BURN" and s["kind"]=="freeze"][0]["t"]
# caption groups: (start, end, [(t, classes, text)])
G=[
 (W(0,1.45),E(0,0.3),[(W(0,1.45),"mid","FOR THREE BOTTLES"),(W(0,2.2),"mid","OF PERFUME.")]),
 (W(1),W(2,0.3),[(W(1),"mid","DO YOU KNOW"),(W(1,0.55),"big","WHAT'S INSIDE?")]),
 (W(2),W(2,0.36),[(W(2),"mid","MOSTLY")]),
 (W(3),W(4),[(W(3),"big","THE BILLBOARD?")]),
 (W(4),W(5),[(W(4),"big gold","YOUR MONEY.")]),
 (W(5),W(6),[(W(5),"big","THE RED CARPET?")]),
 (W(6),W(7),[(W(6),"big1 gold","YOUR MONEY.")]),
 (W(7),W(8),[(W(7),"big","THE VELVET ROPE?")]),
 (W(8),W(9),[(W(8),"big2 gold","YOUR MONEY.")]),
 (W(9),W(10),[(W(9),"mid2","THE NAME"),(W(9,0.35),"big","ON THE BOTTLE?")]),
 (W(11),W(12),[(W(11),"mid","STILL FEEL LIKE"),(W(11,0.75),"big see","A SMART CHOICE?")]),
 (W(12),E(13,0.25),[(W(12),"mid2","WHAT IF THE PERFUME"),(W(13),"mid2 gold","WAS THE WHOLE POINT?")]),
 (W(15),W(16),[(W(15,0.86),"mid","THE PERFUME BRAND"),(W(15,1.82),"mid2","THE DESIGNER HOUSES"),(W(15,2.70),"mid2 gold","DON'T WANT YOU TO FIND.")]),
 (W(16),W(17),[(W(16),"huge serif gold","35%"),(W(16,0.9),"label","PERFUME OIL")]),
 (W(17),W(18),[(W(17),"huge2 serif","EXTRAIT"),(W(17,0.5),"label","STRENGTH")]),
 (W(18),W(19),[(W(18),"huge serif gold","10+"),(W(18,0.55),"label","HOURS")]),
 (W(19),W(20),[(W(19),"big","STILL ON YOU"),(W(19,0.75),"big see","AT MIDNIGHT.")]),
 (W(20),W(22),[(W(20),"big","SMALL BATCH."),(W(21),"label","MADE IN USA")]),
 (W(22),W(23),[(W(22),"big","INSPIRED BY"),(W(22,0.6),"mid2","THE DESIGNER SCENTS"),(W(22,1.7),"mid gold","YOU ALREADY LOVE.")]),
 (W(23),W(24),[(W(23,0.25),"huge serif see","1/6"),(W(23,0.8),"big","OF THE COST.")]),
 (W(24),W(25,0.05),[(W(24),"huge serif","ANY 3")]),
 (W(26),E(27,0.1),[(W(26),"mid","DON'T LOVE IT?"),(W(27),"big gold","SEND IT BACK.")]),
 (Fq+0.02,W(29),[(Fq+0.02,"mid","SO...")]),
 (W(29),Fe,[(W(29),"mid","WHAT ARE YOU"),(W(29,0.5),"big","REALLY PAYING"),(fz_burn,"serifL serif gold","FOR?")]),
]
# knockout titles: footage only shows through the letters. (start, end, lines, font px, exit)
KO=[(0.0,W(0,1.35),["$1,635"],200,"reveal"),
    (W(2,0.38),E(2,0.2),["ALCOHOL."],148,"cut"),
    (W(10),E(10,0.28),["MOST OF","YOUR MONEY."],118,"cut"),
    (Fd,W(15),["VELARIO"],168,"through"),
    (W(25),E(25,0.05),["$129"],300,"cut")]
groups=[]; js=[]
for gi,(a,b,items) in enumerate(G):
    inner="".join(f'<div id="g{gi}-{k}" class="t {c}">{html.escape(t)}</div>' for k,(t0,c,t) in enumerate(items))
    groups.append(f'<div id="g{gi}" class="grp">{inner}</div>')
    js.append(f'show("#g{gi}",{a},{b});')
    for k,(t0,c,t) in enumerate(items):
        js.append(f'up("#g{gi}-{k}",{t0});' if "label" in c else f'slam("#g{gi}-{k}",{t0});')
kos=[]
for ki,(a,b,lines,px,ex) in enumerate(KO):
    txt="<br>".join(html.escape(l) for l in lines)
    kos.append(f'<div id="ko{ki}" class="ko" style="font-size:{px}px">{txt}</div><div id="kl{ki}" class="kl" style="font-size:{px}px">{txt}</div>')
    js.append(f'tl.fromTo(["#ko{ki}","#kl{ki}"],{{opacity:0,scale:1.22}},{{opacity:1,scale:1,duration:{0.5 if a==0 else 0.22},ease:"expo.out"}},{a});')
    js.append(f'tl.fromTo(["#ko{ki}","#kl{ki}"],{{scale:1}},{{scale:1.06,duration:{round(b-a-0.25,3)},ease:"none",immediateRender:false}},{round(a+0.22,3)});')
    if ex=="reveal":   # black melts away, the gold outline lingers over the footage, then goes
        js.append(f'tl.to("#ko{ki}",{{opacity:0,duration:0.45,ease:"power2.inOut"}},{round(b-0.45,3)});')
        js.append(f'tl.to("#kl{ki}",{{opacity:0,duration:0.25}},{round(b+0.2,3)});')
    elif ex=="through":  # push through the letters into the shot
        js.append(f'tl.to(["#ko{ki}","#kl{ki}"],{{scale:5.5,duration:0.4,ease:"expo.in",immediateRender:false}},{round(b-0.4,3)});')
        js.append(f'tl.set(["#ko{ki}","#kl{ki}"],{{opacity:0}},{b});')
    else:
        js.append(f'tl.set(["#ko{ki}","#kl{ki}"],{{opacity:0}},{round(b,3)});')
# Vox-style 3D card moves at each section change (the new section swings/folds/flies in as a card)
TR=[(4.391,'{rotationX:-80,z:-300,transformOrigin:"50% 0%"}'),
    (7.561,'{rotationY:75,z:-350,transformOrigin:"0% 50%"}'),
    (15.905,'{rotationY:-75,z:-350,transformOrigin:"100% 50%"}'),
    (Fd2,'{z:-1100,rotationZ:-9,rotationY:25,transformOrigin:"50% 50%"}'),
    (Fq,'{rotationX:80,z:-300,transformOrigin:"50% 100%"}')]
cam=[]
for t,frm in TR:
    cam.append(f'tl.fromTo("#card",{frm},{{rotationX:0,rotationY:0,rotationZ:0,z:0,duration:0.42,ease:"expo.out"}},{t});')
jl=[1.0,1.13,1.06]; jk=0
for s in shots:
    t=s["t"]; d=round(s["end"]-t,3); kind=s["kind"]; c=s["clip"]
    if kind=="freeze":
        cam.append(f'tl.fromTo("#pic",{{x:0,rotation:0,scale:1.0}},{{scale:1.14,duration:{d},ease:"power1.inOut"}},{t});')
        cam.append(f'tl.fromTo("#flash",{{opacity:0.4}},{{opacity:0,duration:0.16}},{t});'); cam.append(f'shake({t},0.12,6);')
    elif c=="ROU":
        cam.append(f'tl.fromTo("#pic",{{x:0,rotation:0,scale:1.0}},{{scale:1.08,duration:{d},ease:"none"}},{t});')
    elif c in ("AZU","IMA","NOM","AUR"):
        jk+=1; sg=1 if jk%2 else -1; a=jl[jk%3]
        cam.append(f'tl.fromTo("#pic",{{x:{-30*sg},rotation:{-1.2*sg},scale:{a+0.04}}},{{x:{30*sg},rotation:{1.2*sg},scale:{round(a+0.08,3)},duration:{d},ease:"none"}},{t});')
    elif kind=="slow":
        cam.append(f'tl.fromTo("#pic",{{x:0,rotation:0,scale:1.02}},{{scale:1.12,duration:{d},ease:"none"}},{t});')
    elif s["first"]:
        cam.append(f'tl.fromTo("#pic",{{x:0,rotation:0,scale:1.18}},{{x:0,scale:1.0,duration:{min(.28,d)},ease:"expo.out"}},{t});')
        if d>0.3: cam.append(f'tl.fromTo("#pic",{{scale:1.0}},{{scale:1.05,duration:{round(d-.28,3)},ease:"none",immediateRender:false}},{round(t+.28,3)});')
    else:
        jk+=1; a=jl[jk%3] if d>0.1 else (1.0 if jk%2 else 1.07)
        cam.append(f'tl.fromTo("#pic",{{x:0,rotation:0,scale:{a}}},{{scale:{round(a+0.03,3)},duration:{d},ease:"none"}},{t});')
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
      :root {{ --ground: #050505; --gold: #d4ae66; --ink: #f4f1ea; }}
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: var(--ground); }}
      #root {{ position: relative; width: 100%; height: 100%; background: radial-gradient(ellipse at 50% 45%, #1a150d 0%, #050505 70%); overflow: hidden; }}
      #cam {{ position: absolute; inset: 0; perspective: 1500px; }}
      #card {{ position: absolute; inset: 0; overflow: hidden; background: #050505; box-shadow: 0 0 0 3px rgba(212,174,102,0.75), 0 40px 120px rgba(0,0,0,0.9); }}
      #pic {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; }}
      #shade {{ position: absolute; inset: 0;
        background: linear-gradient(180deg, rgba(0,0,0,0.25) 0%, rgba(0,0,0,0.50) 20%, rgba(0,0,0,0.40) 42%, rgba(0,0,0,0.05) 64%, rgba(0,0,0,0.35) 100%); }}
      #flash {{ position: absolute; inset: 0; background: #fff; opacity: 0; }}
      #gflash {{ position: absolute; inset: 0; background: radial-gradient(ellipse at 50% 30%, #f3d48f 0%, #d4ae66 45%, rgba(212,174,102,0) 80%); opacity: 0; mix-blend-mode: screen; }}
      .scene {{ position: absolute; inset: 0; }}
      .grp {{ position: absolute; left: 70px; right: 70px; top: 330px; height: 560px; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 6px; opacity: 0; }}
      .t {{ font-family: "Glacial Indifference", sans-serif; font-weight: 700; color: rgba(244,241,234,0.93); text-align: center; line-height: 1.0; white-space: nowrap;
        text-shadow: 0 4px 10px rgba(0,0,0,0.6), 0 0 50px rgba(0,0,0,0.55); }}
      .big {{ font-size: 96px; letter-spacing: 0.01em; }}
      .big1 {{ font-size: 110px; }}
      .big2 {{ font-size: 126px; }}
      .mid {{ font-size: 78px; }}
      .mid2 {{ font-size: 64px; }}
      .serifL {{ font-size: 150px; }}
      .huge {{ font-size: 200px; }}
      .huge2 {{ font-size: 150px; }}
      .serif {{ font-family: "Cinzel", serif; font-weight: 600; }}
      .gold {{ color: var(--gold); }}
      .see {{ color: rgba(244,241,234,0.08); -webkit-text-stroke: 2.5px rgba(212,174,102,0.95); text-shadow: 0 0 30px rgba(0,0,0,0.5); }}
      .label {{ font-size: 46px; letter-spacing: 0.3em; color: var(--gold); margin-top: 18px; }}
      .ko {{ position: absolute; inset: 0; background: #000; color: #fff; display: flex; align-items: center; justify-content: center; text-align: center;
        font-family: "Cinzel", serif; font-weight: 800; line-height: 1.05; letter-spacing: 0.02em; mix-blend-mode: multiply; opacity: 0; padding-bottom: 260px; }}
      .kl {{ position: absolute; inset: 0; display: flex; align-items: center; justify-content: center; text-align: center; color: transparent;
        font-family: "Cinzel", serif; font-weight: 800; line-height: 1.05; letter-spacing: 0.02em; -webkit-text-stroke: 2px rgba(212,174,102,0.9); opacity: 0; padding-bottom: 260px; }}
      #s-end .e {{ position: absolute; left: 0; right: 0; text-align: center; color: var(--ink); text-shadow: 0 3px 12px rgba(0,0,0,0.8); }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-layout-allow-blank data-start="0" data-duration="{END}" data-width="1080" data-height="1920">
      <div id="cam">
        <div id="card">
          <video id="pic" class="clip" src="assets/reel5_picture.mp4" muted playsinline data-start="0" data-duration="{END}" data-track-index="0"></video>
        </div>
      </div>
      <div id="shade" class="clip" data-start="0" data-duration="{END}" data-track-index="1"></div>
      <div id="s-type" class="scene clip" data-start="0" data-duration="{Fe}" data-track-index="2" data-layout-allow-overlap data-layout-allow-occlusion>
        {"".join(groups)}
      </div>
      <div id="s-ko" class="scene clip" data-start="0" data-duration="{Fe}" data-track-index="3" data-layout-allow-overlap data-layout-allow-occlusion>
        {"".join(kos)}
      </div>
      <div id="s-end" class="scene clip" data-start="{Fe}" data-duration="{ENDD}" data-track-index="4">
        <div id="e-fade" style="position:absolute;left:0;right:0;top:0;height:640px;background:linear-gradient(180deg,#050505 0px,#050505 330px,rgba(5,5,5,0.85) 420px,rgba(5,5,5,0) 640px)"></div>
        <div id="e-w" class="e" style="top:290px;font-family:Cinzel,serif;font-size:124px;letter-spacing:0.12em;color:var(--gold)">VELARIO</div>
        <div id="e-1" class="e" style="top:440px;font-family:Cinzel,serif;font-size:66px">ANY 3 FOR $129</div>
        <div id="e-4" class="e" style="top:530px;font-family:Cinzel,serif;font-size:46px;letter-spacing:0.12em">WEARVELARIO.COM</div>
        <div id="e-2" class="e" style="top:598px;font-family:'Glacial Indifference',sans-serif;font-weight:700;font-size:28px;letter-spacing:0.12em;color:var(--gold)">FREE US SHIPPING ON 2+ · 30-DAY RETURNS</div>
      </div>
      <div id="flash" class="clip" data-start="0" data-duration="{END}" data-track-index="5"></div>
      <div id="gflash" class="clip" data-start="0" data-duration="{END}" data-track-index="6"></div>
      <audio id="mix" src="assets/audio/reel5_mix.wav" data-start="0" data-duration="{END}"></audio>
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      const F = 1 / 30;
      tl.set("#flash", {{ opacity: 0 }}, 0); tl.set("#gflash", {{ opacity: 0 }}, 0); tl.set("#cam", {{ x: 0, y: 0 }}, 0);
      tl.set("#card", {{ rotationX: 0, rotationY: 0, rotationZ: 0, z: 0 }}, 0);
      function show(s, a, b) {{ tl.set(s, {{ opacity: 1 }}, a); tl.set(s, {{ opacity: 0 }}, b - 0.001); }}
      function slam(s, t) {{ tl.fromTo(s, {{ opacity: 0, scale: 1.6 }}, {{ opacity: 1, scale: 1, duration: 0.12, ease: "back.out(2.2)" }}, t); }}
      function up(s, t) {{ tl.fromTo(s, {{ opacity: 0, y: 24 }}, {{ opacity: 1, y: 0, duration: 0.2, ease: "power3.out" }}, t); }}
      function shake(t, d, amp) {{ const n = Math.round(d / F); for (let i = 0; i < n; i++) {{ const k = amp * (1 - i / n);
        tl.set("#cam", {{ x: (i % 2 ? 1 : -1) * k * ((i * 7) % 3 + 1) / 3, y: (i % 3 - 1) * k * 0.7 }}, t + i * F); }} tl.set("#cam", {{ x: 0, y: 0 }}, t + n * F); }}
      {chr(10).join("      "+c for c in cam)}
      {chr(10).join("      "+c for c in js)}
      tl.fromTo("#flash", {{ opacity: 0.85 }}, {{ opacity: 0, duration: 0.35, ease: "power2.out" }}, {Fd}); shake({Fd}, 0.35, 14);
      tl.fromTo("#flash", {{ opacity: 0.6 }}, {{ opacity: 0, duration: 0.25 }}, {Fd2}); shake({Fd2}, 0.25, 10);
      tl.fromTo("#gflash", {{ opacity: 0.6 }}, {{ opacity: 0, duration: 0.4, ease: "power2.out" }}, {W(25)});
      tl.set("#cam", {{ x: 0, y: 300 }}, {Fe}); tl.set("#pic", {{ x: 0, rotation: 0 }}, {Fe});
      tl.fromTo("#flash", {{ opacity: 0.5 }}, {{ opacity: 0, duration: 0.3 }}, {Fe});
      tl.fromTo("#e-w", {{ opacity: 0, scale: 1.3 }}, {{ opacity: 1, scale: 1, duration: 0.4, ease: "expo.out" }}, {W(30,-0.05)});
      up("#e-1", {W(31)}); up("#e-4", {W(33)}); up("#e-2", {W(32)});
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
'''
open(OUT,"w").write(page)
print("groups",len(G),"ko",len(KO),"shots",len(shots))
