# v14 "THE GROUP CHAT": POV skit. You ask the group chat "is Velario actually good or is it hype?" and real creators
# answer as video messages (their own clips, same clean cuts as v12b), with your texts in between, ending on a link
# card with the offer. Builds the timeline (scratchpad v14/timeline.json) and the page. Usage: gen14.py out.html
import json, sys, html, subprocess, os
R = "/home/user/aq/velario-1310/"; D12 = "/tmp/claude-0/s/698467489436/scratchpad/v12b/"; D = "/tmp/claude-0/s/698467489436/scratchpad/v14/"
os.makedirs(D, exist_ok=True); os.makedirs(R + "film-hf/assets/c14/", exist_ok=True)
OUT = sys.argv[1]; GOLD = "#C9A04A"; r3 = lambda x: round(x, 3)
T12 = json.load(open(D12 + "timeline.json")); LN = {p["k"]: p for p in T12["plan"] if p["kind"] == "line"}
SCRIPT = [("me", "be honest. is Velario actually good or is it hype?"),
          ("v", "ffd64b03"), ("v", "b0ecd922"), ("v", "00f82194"),
          ("me", "wait. 35% oil??"), ("v", "75b37066"), ("v", "9701771d"),
          ("me", "ok but does it smell cheap"), ("v", "bd13121a"), ("v", "33b87533"), ("v", "90cb8bc0"),
          ("me", "they paying y'all or what"), ("v", "7a428f27"),
          ("me", "how much tho"), ("v", "44a7c07d"), ("v", "04cee639"), ("v", "483548cc"),
          ("me", "...i am"), ("v", "7b013f10"), ("link", "")]
TOP, BOT = 470, 1236; VW, VH = 555, 740; GAP = 30
items = []; t = 0.35; y = 0
for kind, val in SCRIPT:
    if kind == "me":
        lines = max(1, -(-len(val) // 22)); h = 40 + 55 * lines
        typ = 0.5 + 0.02 * len(val)
        items.append(dict(kind="me", txt=val, t=r3(t + typ), typ0=r3(t), h=h, y=y)); t += typ + 0.55
    elif kind == "v":
        p = LN[val]; d = p["s1"] - p["s0"]
        items.append(dict(kind="v", k=val, id=p["id"], t=r3(t + 0.15), d=r3(d), h=VH, y=y,
                          words=[[w, r3(wt - p["s0"])] for w, wt in p["words"]]))
        t += 0.15 + d + 0.12
    else:
        items.append(dict(kind="link", t=r3(t + 0.2), h=640, y=y)); t += 3.6
    y += items[-1]["h"] + GAP
END = r3(t + 0.2)
json.dump(dict(items=items, END=END), open(D + "timeline.json", "w"), indent=1)
json.dump(dict(items=items, END=END), open(R + "reel-src/ugc/timeline14.json", "w"), indent=1)
# poster stills (last frame) so a video bubble keeps its picture after its clip ends
for it in items:
    if it["kind"] == "v":
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-sseof", "-0.12", "-i", R + f"film-hf/assets/b12/{it['id']}.mp4", "-frames:v", "1", "-vf", "scale=540:-2", "-q:v", "3",
                        R + f"film-hf/assets/c14/{it['id']}.jpg"], check=True)
els = []; js = []; A = js.append
def feed_y(it): return BOT - (it["y"] + it["h"])                # feed offset that puts this item's bottom at BOT
A(f'tl.set("#feed",{{y:{BOT - 0}}},0);')
for i, it in enumerate(items):
    top = it["y"]
    if it["kind"] == "me":
        els.append(f'<div id="m{i}" class="me" style="top:{top}px">{html.escape(it["txt"])}</div>')
        if i: A(f'tl.to("#feed",{{y:{feed_y(items[i-1]) - 104},duration:0.25,ease:"power3.out"}},{it["typ0"]});')
        A(f'tl.fromTo("#typ",{{opacity:0}},{{opacity:1,duration:0.08}},{it["typ0"]});'); A(f'tl.set("#typ",{{opacity:0}},{r3(it["t"] - 0.02)});')
        A(f'tl.fromTo("#m{i}",{{scale:0.6,opacity:0,transformOrigin:"100% 100%"}},{{scale:1,opacity:1,duration:0.22,ease:"back.out(2)"}},{it["t"]});')
        A(f'tl.to("#inp",{{opacity:0.35,duration:0.05}},{it["typ0"]});')
    elif it["kind"] == "v":
        els.append(f'<div id="b{i}" class="vb" style="top:{top}px"><img src="assets/c14/{it["id"]}.jpg" class="poster" alt="" />'
                   f'<video id="vv{i}" class="clip bv" src="assets/b12/{it["id"]}.mp4" muted playsinline data-start="{it["t"]}" data-duration="{it["d"]}" data-track-index="0"></video>'
                   f'<div class="ring" id="ring{i}"></div></div>')
        A(f'tl.fromTo("#b{i}",{{scale:0.5,opacity:0,transformOrigin:"0% 100%"}},{{scale:1,opacity:1,duration:0.25,ease:"back.out(1.7)"}},{r3(it["t"] - 0.12)});')
        A(f'tl.fromTo("#ring{i}",{{opacity:1}},{{opacity:0,duration:0.2}},{r3(it["t"] + it["d"])});')
        # caption chunks inside the bubble
        ws = it["words"]; ch = []; cur = []
        for j, w in enumerate(ws):
            cur.append(w); nx = ws[j + 1][0] if j + 1 < len(ws) else ""
            if len(cur) == 3 or w[0][-1] in ".,?!" or len(" ".join(x[0] for x in cur) + " " + nx) > 14: ch.append(cur); cur = []
        if cur: ch.append(cur)
        for j, c in enumerate(ch):
            s = it["t"] + (0 if j == 0 else c[0][1]); e = it["t"] + (ch[j + 1][0][1] if j + 1 < len(ch) else it["d"]) - 0.01
            cid = f"c{i}_{j}"; spans = "".join(f'<span id="{cid}w{k}">{html.escape(w.upper())}</span> ' for k, (w, _) in enumerate(c))
            els.append(f'<div id="{cid}" class="cap" style="top:{top + VH - 210}px">{spans.strip()}</div>')
            A(f'tl.fromTo("#{cid}",{{scale:0.8,opacity:0}},{{scale:1,opacity:1,duration:0.1,ease:"back.out(3)"}},{r3(s)});')
            A(f'tl.set("#{cid}",{{opacity:0}},{r3(e)});')
            for k, (w, wt) in enumerate(c): A(f'tl.to("#{cid}w{k}",{{color:"{GOLD}",duration:0.03}},{r3(max(s, it["t"] + wt))});')
    else:
        els.append(f'<div id="lk{i}" class="lk" style="top:{top}px"><div class="lkimg"><span>VELARIO</span><i>EXTRAIT DE PARFUM · MADE IN USA</i></div>'
                   f'<div class="lkt"><b>ANY 3 FOR $109</b><span>35% perfume oil · 10+ hours<br/>Free US shipping · 30-day returns</span><em>wearvelario.com</em></div><div id="cta">SHOP NOW</div></div>')
        A(f'tl.fromTo("#lk{i}",{{scale:0.5,opacity:0,transformOrigin:"0% 100%"}},{{scale:1,opacity:1,duration:0.3,ease:"back.out(1.7)"}},{it["t"]});')
        A(f'tl.fromTo("#cta",{{opacity:0}},{{opacity:1,duration:0.3,ease:"power3.out"}},{r3(it["t"] + 0.6)});')
        A(f'tl.fromTo("#cta",{{scale:1}},{{scale:1.05,duration:0.25,yoyo:true,repeat:3,ease:"sine.inOut"}},{r3(it["t"] + 1.5)});')
    # scroll the feed so the newest item sits on the bottom edge
    ts = it["t"] - (0.12 if it["kind"] == "v" else 0)
    A(f'tl.to("#feed",{{y:{feed_y(it)},duration:0.3,ease:"power3.out"}},{r3(max(0, ts - 0.05))});')
A('tl.set("#typ",{opacity:0},0);')
page = f'''<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <title>Velario v14: The Group Chat</title>
    <script src="assets/gsap.min.js"></script>
    <style>
      @font-face {{ font-family: "Cinzel"; src: url("assets/fonts/Cinzel.woff2") format("woff2"); font-weight: 400 900; }}
      @font-face {{ font-family: "Glacial Indifference"; src: url("assets/fonts/Glacial-700.woff2") format("woff2"); font-weight: 700; }}
      :root {{ --gold: {GOLD}; }}
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: #000; }}
      #root {{ position: relative; width: 100%; height: 100%; background: radial-gradient(120% 60% at 50% 0%, #17130b 0%, #050505 55%, #000 100%); overflow: hidden; font-family: "Glacial Indifference", sans-serif; }}
      #feed {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1px; }}
      .me {{ position: absolute; right: 245px; max-width: 560px; padding: 22px 34px; border-radius: 40px 40px 10px 40px; background: linear-gradient(180deg,#D8B062,#B58A3A);
        color: #0a0a0a; font-size: 42px; line-height: 1.2; }}
      .vb {{ position: absolute; left: 130px; width: {VW}px; height: {VH}px; border-radius: 44px 44px 44px 12px; overflow: hidden; background: #1c1c1e; box-shadow: 0 0 0 2px rgba(201,160,74,0.35); }}
      .poster, .bv {{ position: absolute; left: 0; top: 0; width: 100%; height: 100%; object-fit: cover; object-position: 50% 30%; }}
      .ring {{ position: absolute; inset: 0; border-radius: inherit; box-shadow: inset 0 0 0 5px var(--gold); opacity: 0; }}
      .cap {{ position: absolute; left: 145px; width: 525px; text-align: center; font-size: 56px; line-height: 1.05; color: #fff; opacity: 0;
        text-shadow: 0 4px 0 #000, 3px 3px 0 #000, -3px 3px 0 #000, 0 0 22px rgba(0,0,0,0.95); }}
      .lk {{ position: absolute; left: 130px; width: 720px; height: 640px; border-radius: 40px 40px 40px 12px; overflow: hidden; background: #1c1c1e; box-shadow: 0 0 0 2px var(--gold); }}
      .lkimg {{ height: 250px; background: radial-gradient(80% 90% at 50% 40%, #2a2214 0%, #0b0906 70%); display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 10px; }}
      .lkimg span {{ font-family: "Cinzel", serif; font-weight: 600; font-size: 88px; letter-spacing: 0.14em; padding-left: 0.14em; color: #fff; }}
      .lkimg i {{ font-style: normal; font-size: 24px; letter-spacing: 0.3em; color: var(--gold); }}
      .lkt {{ padding: 22px 34px 0; display: flex; flex-direction: column; gap: 8px; }}
      .lkt b {{ font-family: "Cinzel", serif; font-size: 58px; color: var(--gold); }}
      .lkt span {{ font-size: 28px; color: #d9d2c4; line-height: 1.3; }}
      .lkt em {{ font-style: normal; font-size: 26px; color: #8e8e93; }}
      #hdr {{ position: absolute; left: 0; top: 0; width: 1080px; height: 510px; background: linear-gradient(180deg, #000 0%, #000 90%, rgba(0,0,0,0)); }}
      #hdr .av {{ position: absolute; left: 470px; top: 346px; width: 140px; height: 70px; }}
      #hdr .av i {{ position: absolute; top: 0; width: 70px; height: 70px; border-radius: 35px; border: 3px solid #000; background-size: cover; background-position: 50% 25%; }}
      #hdr b {{ position: absolute; left: 140px; width: 800px; top: 424px; text-align: center; font-size: 34px; color: #fff; letter-spacing: 0.02em; }}
      #hdr em {{ position: absolute; left: 140px; width: 800px; top: 466px; text-align: center; font-style: normal; font-size: 22px; color: #8e8e93; letter-spacing: 0.12em; }}
      #pov {{ position: absolute; left: 140px; width: 800px; top: 300px; text-align: center; font-size: 30px; letter-spacing: 0.28em; color: var(--gold); }}
      #bar {{ position: absolute; left: 0; top: 1244px; width: 1080px; height: 676px; background: linear-gradient(180deg, rgba(0,0,0,0), #000 6%); }}
      #inp {{ position: absolute; left: 130px; top: 1262px; width: 720px; height: 76px; border-radius: 38px; border: 2px solid #3a3a3c; color: #8e8e93; font-size: 30px; display: flex; align-items: center; padding-left: 34px; }}
      #typ {{ position: absolute; right: 245px; top: 1150px; width: 130px; height: 74px; border-radius: 37px; background: #B58A3A; display: flex; align-items: center; justify-content: center; gap: 12px; opacity: 0; }}
      #typ i {{ width: 16px; height: 16px; border-radius: 8px; background: #0a0a0a; opacity: 0.7; }}
      #cta {{ position: absolute; left: 34px; bottom: 30px; width: 652px; height: 92px; border-radius: 46px; background: linear-gradient(180deg,#D8B062,#A57B2C); color: #000;
        display: flex; align-items: center; justify-content: center; font-size: 34px; letter-spacing: 0.06em; opacity: 0; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-layout-allow-blank data-start="0" data-duration="{END}" data-width="1080" data-height="1920">
      <div id="ov" data-layout-allow-overlap data-layout-allow-occlusion data-layout-allow-overflow style="position:absolute;inset:0">
        <div id="feed">
{chr(10).join(els)}
        </div>
        <div id="hdr" data-layout-allow-occlusion><div id="pov">POV: YOU ASKED THE GROUP CHAT</div><div class="av">{"".join(f'<i style="left:{j*35}px;background-image:url(assets/c14/{LN[k]["id"]}.jpg)"></i>' for j, k in enumerate(["b0ecd922", "75b37066", "33b87533"]))}</div>
          <b>Fragrance Group Chat</b><em>REAL REVIEWERS · VELARIO</em></div>
        <div id="bar" data-layout-allow-occlusion></div><div id="inp" data-layout-allow-safe-zone>Message</div>
        <div id="typ"><i></i><i></i><i></i></div>
      </div>
      <audio id="mix" src="assets/v14_mix.wav" data-start="0" data-duration="{END}"></audio>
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
open(OUT, "w").write(page); print("ok END", END, "items", len(items))
