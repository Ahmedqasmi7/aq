# v11 "DON'T CHECK OUT: REAL REVIEWS". 11 real creator lines, cut on a 120 BPM 8th grid, punch-in on every cut,
# word-timed captions (active word gold), a stamp when the cart line lands, proof badges keyed to "35%" and "10",
# and an end card over real Galaxy / Imagine close-ups. Usage: gen11.py timeline.json out.html
import json, sys, html
T = json.load(open(sys.argv[1])); OUT = sys.argv[2]
P = T["plan"]; END = T["END"]; END_T = T["END_T"]
r3 = lambda x: round(x, 3); GOLD = "#C9A04A"
def wt(i, pred):
    for w, t in P[i]["words"]:
        if pred(w): return t
    return P[i]["t"]
t_stamp = r3(P[1]["sp"] + 0.12); t_35 = wt(4, lambda w: w.startswith("35")); t_10 = wt(5, lambda w: w == "10")
vids = "\n".join(
    f'<video id="v{p["i"]}" class="clip full" src="assets/ugc/s{p["i"]:02d}.mp4" muted playsinline data-start="{p["t"]}" data-duration="{r3(p["end"]-p["t"])}" data-track-index="0"></video>'
    for p in P) + f'\n<video id="vb" class="clip full" src="assets/ugc/broll.mp4" muted playsinline data-start="{END_T}" data-duration="{r3(END-END_T)}" data-track-index="0"></video>'
# caption chunks: up to 3 words, break after punctuation
caps = []; js = []
for p in P:
    if p["nocap"]: continue
    ws = p["words"]; chunks = []; cur = []
    for w in ws:
        cur.append(w)
        nx = ws[ws.index(w) + 1][0] if ws.index(w) + 1 < len(ws) else ""
        if len(cur) == 3 or w[0][-1] in ".,?!" or len(" ".join(x[0] for x in cur) + " " + nx) > 15: chunks.append(cur); cur = []
    if cur: chunks.append(cur)
    for j, c in enumerate(chunks):
        s = p["t"] if j == 0 else c[0][1]
        e = (chunks[j + 1][0][1] if j + 1 < len(chunks) else p["end"]) - 0.02
        cid = f"c{p['i']}_{j}"
        spans = "".join(f'<span id="{cid}w{k}">{html.escape(w.upper())}</span> ' for k, (w, _) in enumerate(c))
        caps.append(f'<div id="{cid}" class="cap clip" data-start="{r3(s)}" data-duration="{r3(e-s)}" data-track-index="2">{spans.strip()}</div>')
        js.append(f'tl.fromTo("#{cid}",{{scale:0.86,opacity:0}},{{scale:1,opacity:1,duration:0.12,ease:"back.out(2.5)"}},{r3(s)});')
        for k, (w, t) in enumerate(c):
            js.append(f'tl.to("#{cid}w{k}",{{color:"{GOLD}",duration:0.04}},{r3(max(s, t))});')
# punch-in on every cut (the camera layer, not the timed videos)
for p in P[1:] + [dict(t=END_T)]:
    js.append(f'tl.fromTo("#cam",{{scale:1.07}},{{scale:1,duration:0.32,ease:"expo.out",immediateRender:false}},{p["t"]});')
js.append('tl.fromTo("#cam",{scale:1.1},{scale:1,duration:0.5,ease:"expo.out"},0);')
# hook label
js.append(f'tl.fromTo("#hook",{{y:-30,opacity:0}},{{y:0,opacity:1,duration:0.2,ease:"power3.out"}},0.05);')
js.append(f'tl.to("#hook",{{opacity:0,duration:0.12}},{r3(P[1]["t"]-0.14)});')
# stamp: freeze-feel flash + stamp slam + shake
js.append(f'tl.fromTo("#stamp",{{scale:2.4,rotation:-14,opacity:0}},{{scale:1,rotation:-6,opacity:1,duration:0.13,ease:"power4.in"}},{t_stamp});')
for k, (dx, dy) in enumerate([(18, -10), (-14, 8), (9, -5), (-5, 3), (0, 0)]):
    js.append(f'tl.to("#shake",{{x:{dx},y:{dy},duration:0.035,ease:"none"}},{r3(t_stamp+0.13+k*0.035)});')
js.append(f'tl.fromTo("#dim",{{opacity:0}},{{opacity:0.55,duration:0.08}},{r3(P[1]["sp"])});')
js.append(f'tl.to("#dim",{{opacity:0,duration:0.06}},{r3(P[2]["t"]-0.06)});')
js.append(f'tl.to("#stamp",{{scale:1.15,opacity:0,duration:0.12,ease:"power2.in"}},{r3(P[2]["t"]+0.62)});')
# proof badges
for bid, t0, t1 in (("b35", t_35, P[5]["t"]), ("b10", t_10, P[6]["t"])):
    js.append(f'tl.fromTo("#{bid}",{{scale:0.4,opacity:0}},{{scale:1,opacity:1,duration:0.18,ease:"back.out(2.6)"}},{r3(t0)});')
    js.append(f'tl.to("#{bid}",{{opacity:0,y:-20,duration:0.12}},{r3(t1-0.14)});')
js.append(f'const N35={{v:0}}; tl.fromTo(N35,{{v:0}},{{v:35,duration:0.4,ease:"power2.out",immediateRender:false,onUpdate:()=>{{document.getElementById("n35").textContent=Math.round(N35.v)+"%"}}}},{r3(t_35)});')
js.append(f'const N10={{v:0}}; tl.fromTo(N10,{{v:0}},{{v:10,duration:0.4,ease:"power2.out",immediateRender:false,onUpdate:()=>{{document.getElementById("n10").textContent=Math.round(N10.v)+"+"}}}},{r3(t_10)});')
# end card
e = END_T
js.append(f'tl.fromTo("#eshade",{{opacity:0}},{{opacity:1,duration:0.25}},{r3(e)});')
for k, (sel, d) in enumerate((("#ew", 0.0), ("#er", 0.12), ("#eo1", 0.25), ("#eo2", 0.37), ("#ep", 0.55), ("#es", 0.7), ("#eb", 0.85))):
    js.append(f'tl.fromTo("{sel}",{{y:40,opacity:0}},{{y:0,opacity:1,duration:0.3,ease:"power3.out"}},{r3(e+d)});')
js.append(f'tl.fromTo("#eb",{{scale:1}},{{scale:1.06,duration:0.25,yoyo:true,repeat:3,ease:"sine.inOut"}},{r3(e+1.4)});')
page = f'''<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <title>Velario v11: Don't Check Out (Real Reviews)</title>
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
      .grad {{ position: absolute; inset: 0; background: linear-gradient(180deg, rgba(0,0,0,0.45) 0%, rgba(0,0,0,0) 22%, rgba(0,0,0,0) 70%, rgba(0,0,0,0.5) 100%); }}
      .cap {{ position: absolute; left: 135px; width: 700px; top: 1090px; height: 190px; display: flex; flex-wrap: wrap; align-content: center; justify-content: center; gap: 0 18px; text-align: center;
        font-family: "Glacial Indifference", sans-serif; font-size: 68px; line-height: 1.1; color: #fff;
        text-shadow: 0 4px 0 #000, 0 0 18px rgba(0,0,0,0.85), 3px 3px 0 #000, -3px 3px 0 #000, 3px -3px 0 #000, -3px -3px 0 #000; }}
      #hook {{ position: absolute; left: 170px; width: 640px; top: 290px; text-align: center; background: rgba(0,0,0,0.62); border: 2px solid var(--gold); border-radius: 40px; padding: 14px 0 10px; font-family: "Cinzel", serif; font-weight: 700; font-size: 40px; letter-spacing: 0.08em; white-space: nowrap; color: var(--gold);
        text-shadow: 0 3px 14px rgba(0,0,0,0.9); opacity: 0; }}
      #dim {{ position: absolute; inset: 0; background: #000; opacity: 0; }}
      #stamp {{ position: absolute; left: 160px; width: 600px; top: 580px; height: 420px; border: 14px solid var(--gold); border-radius: 22px; background: rgba(0,0,0,0.78);
        display: flex; flex-direction: column; align-items: center; justify-content: center; opacity: 0; }}
      #stamp b {{ font-family: "Glacial Indifference", sans-serif; font-size: 94px; text-align: center; line-height: 1; color: var(--gold); letter-spacing: 0.03em; }}
      #stamp span {{ font-family: "Glacial Indifference", sans-serif; font-size: 50px; color: #fff; letter-spacing: 0.22em; margin-top: 14px; }}
      .badge {{ position: absolute; left: 290px; top: 300px; width: 400px; height: 260px; border-radius: 24px; background: rgba(0,0,0,0.72); border: 4px solid var(--gold);
        display: flex; flex-direction: column; align-items: center; justify-content: center; opacity: 0; }}
      .badge b {{ font-family: "Cinzel", serif; font-weight: 700; font-size: 140px; line-height: 1; color: var(--gold); }}
      .badge span {{ font-family: "Glacial Indifference", sans-serif; font-size: 36px; letter-spacing: 0.16em; color: #fff; margin-top: 8px; }}
      #eshade {{ position: absolute; inset: 0; background: linear-gradient(180deg, rgba(0,0,0,0.88) 0%, rgba(0,0,0,0.55) 45%, rgba(0,0,0,0.3) 62%, rgba(0,0,0,0.75) 100%); opacity: 0; }}
      .ec {{ position: absolute; left: 120px; width: 740px; text-align: center; opacity: 0; }}
      #ew {{ top: 300px; font-family: "Cinzel", serif; font-weight: 600; font-size: 104px; letter-spacing: 0.14em; padding-left: 0.14em; color: #fff; }}
      #er {{ top: 435px; left: 345px; width: 290px; height: 5px; background: var(--gold); }}
      #eo1 {{ top: 470px; font-family: "Glacial Indifference", sans-serif; font-size: 58px; letter-spacing: 0.2em; color: #fff; }}
      #eo2 {{ top: 535px; font-family: "Cinzel", serif; font-weight: 700; font-size: 150px; line-height: 1.1; color: var(--gold); }}
      #ep {{ top: 720px; font-family: "Glacial Indifference", sans-serif; font-size: 36px; letter-spacing: 0.1em; color: #fff; }}
      #es {{ top: 770px; font-family: "Glacial Indifference", sans-serif; font-size: 32px; letter-spacing: 0.1em; color: #d9d2c4; }}
      #eb {{ top: 1110px; left: 190px; width: 600px; height: 110px; border-radius: 55px; background: linear-gradient(180deg,#D8B062,#A57B2C); color: #000;
        display: flex; align-items: center; justify-content: center; font-family: "Glacial Indifference", sans-serif; font-size: 40px; letter-spacing: 0.1em; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-layout-allow-blank data-start="0" data-duration="{END}" data-width="1080" data-height="1920">
      <div id="shake">
        <div id="cam">
{vids}
        </div>
        <div class="grad"></div>
        <div id="dim"></div>
        <div id="ov" class="clip" data-start="0" data-duration="{END}" data-track-index="1" data-track-kind="graphics" data-layout-allow-overlap data-layout-allow-occlusion style="position:absolute;inset:0">
          <div id="hook">BEFORE YOU CHECKOUT</div>
          <div id="stamp"><b>DON'T<br>CHECK OUT</b><span>NOT YET.</span></div>
          <div id="b35" class="badge"><b id="n35">35%</b><span>PERFUME OIL</span></div>
          <div id="b10" class="badge"><b id="n10">10+</b><span>HOURS</span></div>
          <div id="eshade"></div>
          <div id="ew" class="ec">VELARIO</div>
          <div id="er" class="ec"></div>
          <div id="eo1" class="ec">ANY 3 FOR</div>
          <div id="eo2" class="ec">$109</div>
          <div id="ep" class="ec">35% PERFUME OIL · 10+ HOURS</div>
          <div id="es" class="ec">FREE US SHIPPING · 30-DAY RETURNS</div>
          <div id="eb" class="ec">SHOP WEARVELARIO.COM</div>
        </div>
        <div id="capsHost" class="clip" data-start="0" data-duration="{END}" data-track-index="2" data-track-kind="captions" data-layout-allow-overlap data-layout-allow-occlusion style="position:absolute;inset:0">
{chr(10).join(caps)}
        </div>
      </div>
      <audio id="mix" src="assets/v11_mix.wav" data-start="0" data-duration="{END}"></audio>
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
open(OUT, "w").write(page); print("ok END", END, "stamp", t_stamp, "35", t_35, "10", t_10, "endcard", END_T)
