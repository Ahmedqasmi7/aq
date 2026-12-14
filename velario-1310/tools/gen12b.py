# v12b "VELARIO: THE SONG" page. Verses: one creator line per shot, lyric captions (<=3 words, active word gold),
# voice counter top. Choruses: bottle close-up every beat, giant VELARIO that punches on each chanted "Velario",
# product name per beat, beat 8 = black + gold VELARIO slam. Chorus 3 carries the end card. Usage: gen12b.py tl.json out.html
import json, sys, html
T = json.load(open(sys.argv[1])); OUT = sys.argv[2]
PL = T["plan"]; END = T["END"]; BT = 60 / T["BPM"]
r3 = lambda x: round(x, 3); GOLD = "#C9A04A"
LINES = [p for p in PL if p["kind"] == "line"]; CHO = [p for p in PL if p["kind"] == "chorus"]
keys = []
for p in LINES:
    if p["k"] not in keys: keys.append(p["k"])
NV = len(keys)
vids = []; caps = []; els = []; js = []; A = js.append
for p in LINES:
    vids.append(f'<video id="v_{p["id"]}" class="clip full" src="assets/b12/{p["id"]}.mp4" muted playsinline data-start="{p["s0"]}" data-duration="{r3(p["s1"]-p["s0"])}" data-track-index="0"></video>')
for c in CHO:
    for i, b in enumerate(c["beats"]):
        vids.append(f'<video id="v_{c["id"]}_{i}" class="clip full" src="assets/b12/roll{b["roll"]}.mp4" muted playsinline data-start="{b["t"]}" data-duration="{r3(BT)}" data-track-index="0"></video>')
last = CHO[-1]
vids.append(f'<video id="v_end" class="clip full" src="assets/b12/broll.mp4" muted playsinline data-start="{last["s1"]}" data-duration="{r3(END-last["s1"])}" data-track-index="0"></video>')
# lyric captions
for p in LINES:
    ws = p["words"]; chunks = []; cur = []
    for i, w in enumerate(ws):
        cur.append(w); nx = ws[i + 1][0] if i + 1 < len(ws) else ""
        if len(cur) == 3 or w[0][-1] in ".,?!" or len(" ".join(x[0] for x in cur) + " " + nx) > 14: chunks.append(cur); cur = []
    if cur: chunks.append(cur)
    for j, c in enumerate(chunks):
        s = p["s0"] if j == 0 else c[0][1]; e = (chunks[j + 1][0][1] if j + 1 < len(chunks) else p["s1"]) - 0.01
        cid = f"c_{p['id']}_{j}"
        spans = "".join(f'<span id="{cid}w{k}">{html.escape(w.upper())}</span> ' for k, (w, _) in enumerate(c))
        caps.append(f'<div id="{cid}" class="cap clip" data-start="{r3(s)}" data-duration="{r3(e-s)}" data-track-index="2">{spans.strip()}</div>')
        A(f'tl.fromTo("#{cid}",{{scale:0.8,opacity:0}},{{scale:1,opacity:1,duration:0.1,ease:"back.out(3)"}},{r3(s)});')
        for k, (w, t) in enumerate(c): A(f'tl.to("#{cid}w{k}",{{color:"{GOLD}",duration:0.03}},{r3(max(s, t))});')
# voice counter (verses only)
for p in LINES:
    n = keys.index(p["k"]) + 1
    els.append(f'<div id="vc_{p["id"]}" class="vc clip" data-start="{p["s0"]}" data-duration="{r3(p["s1"]-p["s0"])}" data-track-index="3">VOICE <b>{n:02d}</b> / {NV}</div>')
# cuts: punch-in + flash
cuts = sorted(set([p["s0"] for p in LINES] + [b["t"] for c in CHO for b in c["beats"]] + [c["slam"] for c in CHO] + [last["s1"]]))
for i, t in enumerate(cuts):
    A(f'tl.fromTo("#cam",{{scale:1.09}},{{scale:1,duration:0.28,ease:"expo.out"{",immediateRender:false" if i else ""}}},{r3(t)});')
A('tl.set("#flash",{opacity:0},0);')
for c in CHO:
    for b in c["beats"]: A(f'tl.fromTo("#flash",{{opacity:0.45}},{{opacity:0,duration:0.12,ease:"none",immediateRender:false}},{b["t"]});')
# chorus graphics
for ci, c in enumerate(CHO):
    gid = f"g{ci}"; endc = ci == len(CHO) - 1
    els.append(f'<div id="{gid}" class="chw">VELARIO</div>')
    A(f'tl.fromTo("#{gid}",{{scale:1.6,opacity:0}},{{scale:1,opacity:1,duration:0.12,ease:"power4.in"}},{r3(c["s0"]-0.08)});')
    for t in c["chant"][1:]: A(f'tl.fromTo("#{gid}",{{scale:1.18}},{{scale:1,duration:0.3,ease:"power3.out",immediateRender:false}},{r3(t)});')
    if not endc: A(f'tl.set("#{gid}",{{opacity:0}},{r3(c["slam"])});')
    else: A(f'tl.to("#{gid}",{{scale:0.85,duration:0.35,ease:"power3.inOut"}},{r3(c["slam"])});')
    for i, b in enumerate(c["beats"]):
        nid = f"n{ci}_{i}"; els.append(f'<div id="{nid}" class="pn">{html.escape(b["txt"])}</div>')
        A(f'tl.fromTo("#{nid}",{{y:20,opacity:0}},{{y:0,opacity:1,duration:0.08,ease:"power3.out"}},{b["t"]});')
        A(f'tl.set("#{nid}",{{opacity:0}},{r3(b["t"]+BT-0.01)});')
    if not endc:
        sid = f"s{ci}"; els.append(f'<div id="{sid}" class="slam clip" data-start="{c["slam"]}" data-duration="{r3(BT)}" data-track-index="4"><b>VELARIO</b></div>')
        A(f'tl.fromTo("#{sid} b",{{scale:2.2,opacity:0}},{{scale:1,opacity:1,duration:0.1,ease:"power4.in"}},{c["slam"]});')
# end card (rides on the last chorus)
e0 = last["slam"]
A(f'tl.fromTo("#eshade",{{opacity:0}},{{opacity:1,duration:0.3}},{r3(e0-0.1)});')
for sel, d in (("#eo1", 0.15), ("#eo2", 0.25), ("#ep", 0.45), ("#ess", 0.55), ("#eb", 0.7)):
    A(f'tl.fromTo("{sel}",{{y:40,opacity:0}},{{y:0,opacity:1,duration:0.3,ease:"power3.out"}},{r3(e0+d)});')
A(f'tl.fromTo("#eb",{{scale:1}},{{scale:1.06,duration:0.25,yoyo:true,repeat:1,ease:"sine.inOut"}},{r3(e0+1.05)});')
page = f'''<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <title>Velario v12b: The Song</title>
    <script src="assets/gsap.min.js"></script>
    <style>
      @font-face {{ font-family: "Cinzel"; src: url("assets/fonts/Cinzel.woff2") format("woff2"); font-weight: 400 900; }}
      @font-face {{ font-family: "Glacial Indifference"; src: url("assets/fonts/Glacial-700.woff2") format("woff2"); font-weight: 700; }}
      :root {{ --gold: {GOLD}; }}
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: #000; }}
      #root {{ position: relative; width: 100%; height: 100%; background: #000; overflow: hidden; }}
      #cam {{ position: absolute; inset: 0; }}
      .full {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; }}
      .grad {{ position: absolute; inset: 0; background: linear-gradient(180deg, rgba(0,0,0,0.5) 0%, rgba(0,0,0,0) 22%, rgba(0,0,0,0) 50%, rgba(0,0,0,0.45) 75%, rgba(0,0,0,0.6) 100%); }}
      #flash {{ position: absolute; inset: 0; background: #fff; opacity: 0; }}
      .cap {{ position: absolute; left: 130px; width: 720px; top: 1030px; text-align: center; font-family: "Glacial Indifference", sans-serif; font-size: 72px; line-height: 1.05; color: #fff;
        text-shadow: 0 5px 0 #000, 4px 4px 0 #000, -4px 4px 0 #000, 0 0 26px rgba(0,0,0,0.9); }}
      .vc {{ position: absolute; left: 340px; width: 300px; top: 300px; height: 56px; border-radius: 28px; border: 2px solid var(--gold); background: rgba(0,0,0,0.6);
        display: flex; align-items: center; justify-content: center; gap: 8px; font-family: "Glacial Indifference", sans-serif; font-size: 28px; letter-spacing: 0.16em; color: #fff; }}
      .vc b {{ color: var(--gold); font-weight: 700; }}
      .chw {{ position: absolute; left: 120px; width: 740px; top: 300px; text-align: center; font-family: "Cinzel", serif; font-weight: 700; font-size: 132px; letter-spacing: 0.06em;
        color: #fff; text-shadow: 0 6px 28px rgba(0,0,0,0.85); opacity: 0; }}
      .pn {{ position: absolute; left: 120px; width: 740px; top: 460px; text-align: center; font-family: "Glacial Indifference", sans-serif; font-size: 64px; letter-spacing: 0.16em;
        padding-left: 0.16em; color: var(--gold); text-shadow: 0 4px 18px rgba(0,0,0,0.9); white-space: nowrap; opacity: 0; }}
      .slam {{ position: absolute; inset: 0; background: #000; display: flex; align-items: center; justify-content: center; }}
      .slam b {{ font-family: "Cinzel", serif; font-weight: 700; font-size: 150px; letter-spacing: 0.06em; color: var(--gold); }}
      #eshade {{ position: absolute; inset: 0; background: linear-gradient(180deg, rgba(0,0,0,0.85) 0%, rgba(0,0,0,0.8) 50%, rgba(0,0,0,0.55) 70%, rgba(0,0,0,0.85) 100%); opacity: 0; }}
      .ec {{ position: absolute; left: 120px; width: 740px; text-align: center; opacity: 0; }}
      #eo1 {{ top: 560px; font-family: "Glacial Indifference", sans-serif; font-size: 60px; letter-spacing: 0.2em; color: #fff; }}
      #eo2 {{ top: 630px; font-family: "Cinzel", serif; font-weight: 700; font-size: 170px; line-height: 1.1; color: var(--gold); }}
      #ep {{ top: 840px; font-family: "Glacial Indifference", sans-serif; font-size: 36px; letter-spacing: 0.08em; color: #fff; }}
      #ess {{ top: 892px; font-family: "Glacial Indifference", sans-serif; font-size: 28px; letter-spacing: 0.06em; color: #d9d2c4; }}
      #eb {{ top: 1080px; left: 190px; width: 600px; height: 110px; border-radius: 55px; background: linear-gradient(180deg,#D8B062,#A57B2C); color: #000;
        display: flex; align-items: center; justify-content: center; font-family: "Glacial Indifference", sans-serif; font-size: 34px; letter-spacing: 0.06em; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-layout-allow-blank data-start="0" data-duration="{END}" data-width="1080" data-height="1920">
      <div id="cam">
{chr(10).join(vids)}
      </div>
      <div class="grad"></div>
      <div id="ov" class="clip" data-start="0" data-duration="{END}" data-track-index="1" data-track-kind="graphics" data-layout-allow-overlap data-layout-allow-occlusion style="position:absolute;inset:0">
        <div id="eshade"></div>
{chr(10).join(els)}
        <div id="eo1" class="ec">ANY 3 FOR</div>
        <div id="eo2" class="ec">$109</div>
        <div id="ep" class="ec">35% PERFUME OIL · 10+ HOURS</div>
        <div id="ess" class="ec">FREE US SHIPPING · 30-DAY RETURNS</div>
        <div id="eb" class="ec">SHOP WEARVELARIO.COM</div>
      </div>
      <div id="capt" class="clip" data-start="0" data-duration="{END}" data-track-index="2" data-track-kind="captions" style="position:absolute;inset:0">
{chr(10).join(caps)}
      </div>
      <div id="flash"></div>
      <audio id="mix" src="assets/v12b_mix.wav" data-start="0" data-duration="{END}"></audio>
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      {chr(10).join("      " + s for s in js)}
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
'''
open(OUT, "w").write(page); print("ok", END, "voices", NV)
