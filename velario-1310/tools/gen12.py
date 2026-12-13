# v12 "VELARIO ANTHEM" page. Roll call: bottle close-ups match-cut on the beat under a fixed VELARIO wordmark, product
# name + index change per beat, white flash + punch-in on every cut. 35% chant: giant counter punches per voice.
# Verdicts: one stamped word per creator. Offer: 3 FOR $109. End: SAY IT WITH US. Usage: gen12.py timeline.json out.html
import json, sys, html
T = json.load(open(sys.argv[1])); OUT = sys.argv[2]
PL = T["plan"]; P = {p["id"]: p for p in PL}; END = T["END"]; END_T = T["END_T"]
r3 = lambda x: round(x, 3); GOLD = "#C9A04A"
vids = "\n".join(f'<video id="v_{p["id"]}" class="clip full" src="assets/a12/{p["id"]}.mp4" muted playsinline data-start="{p["s0"]}" data-duration="{r3(p["s1"]-p["s0"])}" data-track-index="0"></video>' for p in PL)
vids += f'\n<video id="v_broll" class="clip full" src="assets/a12/broll.mp4" muted playsinline data-start="{END_T}" data-duration="{r3(END-END_T)}" data-track-index="0"></video>'
js = []; els = []
def A(s): js.append(s)
for p in PL[1:] + [dict(s0=END_T)]:
    A(f'tl.fromTo("#cam",{{scale:1.08}},{{scale:1,duration:0.3,ease:"expo.out",immediateRender:false}},{p["s0"]});')
    A(f'tl.fromTo("#flash",{{opacity:0.55}},{{opacity:0,duration:0.12,ease:"none",immediateRender:false}},{p["s0"]});')
A('tl.fromTo("#cam",{scale:1.12},{scale:1,duration:0.6,ease:"expo.out"},0);')
A('tl.set("#flash",{opacity:0},0);')
# hook
h = P["hook"]
A(f'tl.fromTo("#hk1",{{y:30,opacity:0}},{{y:0,opacity:1,duration:0.2,ease:"power3.out"}},0.1);')
A(f'tl.to("#hk1",{{opacity:0,duration:0.1}},{r3(h["s1"]-0.12)});')
A(f'tl.fromTo("#hk2",{{scale:2.6,opacity:0}},{{scale:1,opacity:1,duration:0.16,ease:"power4.in"}},{r3(h["beat"]-0.16)});')
A(f'tl.to("#hk2",{{scale:1.1,opacity:0,duration:0.12}},{r3(h["s1"]-0.12)});')
# roll call: fixed wordmark + per-beat name/index
rc = [p for p in PL if p["id"].startswith("r")]
A(f'tl.fromTo("#rcw",{{y:-40,opacity:0}},{{y:0,opacity:1,duration:0.25,ease:"power3.out"}},{rc[0]["s0"]});')
A(f'tl.to("#rcw",{{opacity:0,duration:0.1}},{r3(rc[-1]["s1"]-0.1)});')
for j, p in enumerate(rc):
    els.append(f'<div id="rn{j}" class="rname"><i>{j+1:02d} / {len(rc):02d}</i><b>{html.escape(p["txt"])}</b></div>')
    A(f'tl.fromTo("#rn{j}",{{y:24,opacity:0}},{{y:0,opacity:1,duration:0.14,ease:"power3.out"}},{p["beat"]});')
    A(f'tl.to("#rn{j}",{{opacity:0,duration:0.06}},{r3(p["s1"]-0.06)});')
    A(f'tl.fromTo("#rcw",{{scale:1.06}},{{scale:1,duration:0.25,ease:"power2.out",immediateRender:false}},{p["beat"]});')
# 35% chant
pc = [p for p in PL if p["id"].startswith("p")]
A(f'tl.fromTo("#pct",{{scale:0.4,opacity:0}},{{scale:1,opacity:1,duration:0.18,ease:"back.out(2.5)"}},{pc[0]["beat"]});')
for p in pc[1:]: A(f'tl.fromTo("#pct",{{scale:1.1}},{{scale:1,duration:0.25,ease:"power2.out",immediateRender:false}},{p["beat"]});')
A(f'tl.to("#pct",{{opacity:0,duration:0.1}},{r3(pc[-1]["s1"]-0.1)});')
A(f'const NP={{v:0}}; tl.fromTo(NP,{{v:0}},{{v:35,duration:0.45,ease:"power2.out",immediateRender:false,onUpdate:()=>{{document.getElementById("pctn").textContent=Math.round(NP.v)+"%"}}}},{pc[0]["beat"]});')
# verdicts + offer + closer
for p in [q for q in PL if q["id"][0] in "vo"]:
    cls = "vword gold" if p["id"] in ("v5", "o1") else "vword"
    els.append(f'<div id="w_{p["id"]}" class="{cls}">{html.escape(p["txt"])}</div>')
    A(f'tl.fromTo("#w_{p["id"]}",{{scale:2.2,rotation:-6,opacity:0}},{{scale:1,rotation:-3,opacity:1,duration:0.08,ease:"power4.in"}},{r3(p["s0"]+0.35 if p["id"]=="o1" else max(p["s0"], p["beat"]-0.13))});')
    A(f'tl.set("#w_{p["id"]}",{{opacity:0}},{r3(p["s1"]-0.01)});')
for k, (dx, dy) in enumerate([(14, -8), (-11, 6), (7, -4), (0, 0)]):
    A(f'tl.to("#shake",{{x:{dx},y:{dy},duration:0.035,ease:"none"}},{r3(P["o1"]["beat"]+k*0.035)});')
e = P["e1"]
A(f'tl.fromTo("#cl1",{{y:20,opacity:0}},{{y:0,opacity:1,duration:0.2,ease:"power3.out"}},{e["s0"]+0.05});')
A(f'tl.fromTo("#cl2",{{scale:2.4,opacity:0}},{{scale:1,opacity:1,duration:0.15,ease:"power4.in"}},{r3(e["beat"]-0.15)});')
A(f'tl.to(["#cl1","#cl2"],{{opacity:0,duration:0.1}},{r3(e["s1"]-0.1)});')
# end card
A(f'tl.fromTo("#eshade",{{opacity:0}},{{opacity:1,duration:0.25}},{END_T});')
for sel, d in (("#es0", 0.0), ("#ew", 0.1), ("#er", 0.2), ("#eo1", 0.35), ("#eo2", 0.45), ("#ep", 0.65), ("#ess", 0.75), ("#eb", 0.9)):
    A(f'tl.fromTo("{sel}",{{y:40,opacity:0}},{{y:0,opacity:1,duration:0.3,ease:"power3.out"}},{r3(END_T+d)});')
A(f'tl.fromTo("#eb",{{scale:1}},{{scale:1.06,duration:0.25,yoyo:true,repeat:3,ease:"sine.inOut"}},{r3(END_T+1.4)});')
page = f'''<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <title>Velario v12: The Anthem</title>
    <script src="assets/gsap.min.js"></script>
    <style>
      @font-face {{ font-family: "Cinzel"; src: url("assets/fonts/Cinzel.woff2") format("woff2"); font-weight: 400 900; }}
      @font-face {{ font-family: "Glacial Indifference"; src: url("assets/fonts/Glacial-700.woff2") format("woff2"); font-weight: 700; }}
      :root {{ --gold: {GOLD}; }}
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: #000; }}
      #root {{ position: relative; width: 100%; height: 100%; background: #000; overflow: hidden; }}
      #shake, #cam {{ position: absolute; inset: 0; }}
      .full {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; }}
      .grad {{ position: absolute; inset: 0; background: linear-gradient(180deg, rgba(0,0,0,0.55) 0%, rgba(0,0,0,0) 24%, rgba(0,0,0,0) 62%, rgba(0,0,0,0.55) 100%); }}
      #flash {{ position: absolute; inset: 0; background: #fff; opacity: 0; }}
      .sh {{ text-shadow: 0 4px 18px rgba(0,0,0,0.85), 0 2px 0 rgba(0,0,0,0.6); }}
      #hk1 {{ position: absolute; left: 120px; width: 740px; top: 930px; text-align: center; font-family: "Glacial Indifference", sans-serif; font-size: 50px; color: #fff; opacity: 0; }}
      #hk2, #cl2 {{ position: absolute; left: 120px; width: 740px; top: 1040px; text-align: center; font-family: "Cinzel", serif; font-weight: 700; font-size: 108px; letter-spacing: 0.04em; color: var(--gold); opacity: 0; }}
      #cl1 {{ position: absolute; left: 120px; width: 740px; top: 960px; text-align: center; font-family: "Glacial Indifference", sans-serif; font-size: 60px; color: #fff; opacity: 0; }}
      #rcw {{ position: absolute; left: 120px; width: 740px; top: 290px; text-align: center; font-family: "Cinzel", serif; font-weight: 600; font-size: 112px; letter-spacing: 0.14em; padding-left: 0.14em; color: #fff; opacity: 0; }}
      .rname {{ position: absolute; left: 120px; width: 740px; top: 420px; display: flex; flex-direction: column-reverse; align-items: center; gap: 6px; opacity: 0; }}
      .rname i {{ font-style: normal; font-family: "Glacial Indifference", sans-serif; font-size: 30px; letter-spacing: 0.3em; color: #fff; }}
      .rname b {{ font-family: "Glacial Indifference", sans-serif; font-size: 62px; letter-spacing: 0.12em; padding-left: 0.12em; color: var(--gold); white-space: nowrap; }}
      #pct {{ position: absolute; left: 120px; width: 740px; top: 350px; display: flex; flex-direction: column; align-items: center; opacity: 0; }}
      #pct b {{ font-family: "Cinzel", serif; font-weight: 700; font-size: 210px; line-height: 1; color: var(--gold); }}
      #pct span {{ font-family: "Glacial Indifference", sans-serif; font-size: 44px; letter-spacing: 0.24em; color: #fff; margin-top: 6px; }}
      .vword {{ position: absolute; left: 120px; width: 740px; top: 1040px; text-align: center; font-family: "Glacial Indifference", sans-serif; font-size: 78px; line-height: 1; color: #fff; white-space: nowrap;
        text-shadow: 0 5px 0 #000, 4px 4px 0 #000, -4px 4px 0 #000, 0 0 24px rgba(0,0,0,0.9); opacity: 0; }}
      .vword.gold {{ color: var(--gold); font-family: "Cinzel", serif; font-weight: 700; font-size: 104px; }}
      #eshade {{ position: absolute; inset: 0; background: linear-gradient(180deg, rgba(0,0,0,0.92) 0%, rgba(0,0,0,0.85) 45%, rgba(0,0,0,0.55) 62%, rgba(0,0,0,0.8) 100%); opacity: 0; }}
      .ec {{ position: absolute; left: 120px; width: 740px; text-align: center; opacity: 0; }}
      #es0 {{ top: 290px; font-family: "Glacial Indifference", sans-serif; font-size: 34px; letter-spacing: 0.34em; color: var(--gold); }}
      #ew {{ top: 340px; font-family: "Cinzel", serif; font-weight: 600; font-size: 104px; letter-spacing: 0.14em; padding-left: 0.14em; color: #fff; }}
      #er {{ top: 475px; left: 345px; width: 290px; height: 5px; background: var(--gold); }}
      #eo1 {{ top: 510px; font-family: "Glacial Indifference", sans-serif; font-size: 58px; letter-spacing: 0.2em; color: #fff; }}
      #eo2 {{ top: 575px; font-family: "Cinzel", serif; font-weight: 700; font-size: 150px; line-height: 1.1; color: var(--gold); }}
      #ep {{ top: 760px; font-family: "Glacial Indifference", sans-serif; font-size: 36px; letter-spacing: 0.1em; color: #fff; }}
      #ess {{ top: 810px; font-family: "Glacial Indifference", sans-serif; font-size: 28px; letter-spacing: 0.06em; color: #d9d2c4; }}
      #eb {{ top: 1110px; left: 190px; width: 600px; height: 110px; border-radius: 55px; background: linear-gradient(180deg,#D8B062,#A57B2C); color: #000;
        display: flex; align-items: center; justify-content: center; font-family: "Glacial Indifference", sans-serif; font-size: 34px; letter-spacing: 0.06em; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-layout-allow-blank data-start="0" data-duration="{END}" data-width="1080" data-height="1920">
      <div id="shake">
        <div id="cam">
{vids}
        </div>
        <div class="grad"></div>
        <div id="ov" class="clip" data-start="0" data-duration="{END}" data-track-index="1" data-track-kind="graphics" data-layout-allow-overlap data-layout-allow-occlusion style="position:absolute;inset:0">
          <div id="hk1" class="sh">BETTER QUIT SLEEPING ON</div>
          <div id="hk2" class="sh">VELARIO</div>
          <div id="rcw" class="sh">VELARIO</div>
          {"".join(els)}
          <div id="pct" class="sh"><b id="pctn">35%</b><span>PERFUME OIL</span></div>
          <div id="cl1" class="sh">SO HAPPY I FOUND</div>
          <div id="cl2" class="sh">VELARIO</div>
          <div id="eshade"></div>
          <div id="es0" class="ec">SAY IT WITH US</div>
          <div id="ew" class="ec">VELARIO</div>
          <div id="er" class="ec"></div>
          <div id="eo1" class="ec">ANY 3 FOR</div>
          <div id="eo2" class="ec">$109</div>
          <div id="ep" class="ec">35% PERFUME OIL · 10+ HOURS</div>
          <div id="ess" class="ec">FREE US SHIPPING · 30-DAY RETURNS</div>
          <div id="eb" class="ec">SHOP WEARVELARIO.COM</div>
        </div>
        <div id="flash"></div>
      </div>
      <audio id="mix" src="assets/v12_mix.wav" data-start="0" data-duration="{END}"></audio>
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      tl.set("#shake", {{ x: 0, y: 0 }}, 0);
      {chr(10).join("      " + s for s in js)}
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
'''
open(OUT, "w").write(page); print("ok END", END)
