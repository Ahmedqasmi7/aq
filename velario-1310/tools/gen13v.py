# v13 "LEAKED: THE UNCENSORED DIRECTOR'S CUT" page. Camcorder leak UI (REC, running timecode, file name, scanlines),
# cold open with a face-flash montage, EXHIBIT chapter cards, keyframed REDACTED bars over every designer bottle,
# black strips over burned-in designer captions, karaoke captions with bleeped words as redaction blocks,
# CASE CLOSED stamp and the ANY 3 FOR $129 end card (anchored against $147 for three singles). Usage: gen13.py timeline.json out.html
# gen13v: the same page for the v13a/b/c variants: "$49 ... THIS CAN'T BE REAL." hook over the first (negative) line,
# typed deposition Q cards, CASE #0049 file, IT'S REAL stamp, THE $49 SECRET IS OUT end card.
import json, sys, html
T = json.load(open(sys.argv[1])); OUT = sys.argv[2]
PL = T["plan"]; END = T["END"]; END_T = T["END_T"]; GOLD = "#C9A04A"; r3 = lambda x: round(x, 3)
T0 = PL[0]["s0"]; DIR = T["dir"]; AUD = T["audio"]; VP = [p for p in PL if p["kind"] != "q"]
vids, els, bars, caps, js = [], [], [], [], []; A = js.append
uniq = []
for p in VP:
    if p["k"] not in uniq: uniq.append(p["k"])
NW = len(uniq)
nxt = lambda i: PL[i + 1]["s0"] if i + 1 < len(PL) else END_T
for i, p in enumerate(PL):
    if p["kind"] == "q": continue
    vids.append(f'<video id="v_{p["id"]}" class="clip full" src="assets/{DIR}/{p["id"]}.mp4" muted playsinline data-start="{p["s0"]}" data-duration="{r3(nxt(i) - p["s0"])}" data-track-index="0"></video>')
vids.append(f'<video id="v_end" class="clip full" src="assets/{DIR}/broll.mp4" muted playsinline data-start="{END_T}" data-duration="{r3(END - END_T)}" data-track-index="0"></video>')
# hook: rides the first (negative) line, no dead air
HE = r3(min(VP[0]["s1"] + 0.2, 3.2))
A('tl.fromTo("#h0",{opacity:0},{opacity:1,duration:0.15},0);')
A('tl.fromTo("#h1",{scale:1.8,opacity:0},{scale:1,opacity:1,duration:0.16,ease:"power4.in"},0.05);')
A('tl.fromTo("#h2",{y:30,opacity:0},{y:0,opacity:1,duration:0.22,ease:"power3.out"},0.45);')
A(f'tl.to(["#h0","#h1","#h2"],{{opacity:0,duration:0.15}},{r3(HE - 0.15)});')
# deposition question cards: typed one letter at a time
qn = 0
for p in PL:
    if p["kind"] != "q": continue
    qn += 1; qid = f"q_{p['id']}"; chars = "".join(f'<span id="{qid}c{j}">{html.escape(c)}</span>' if c != " " else " " for j, c in enumerate(p["txt"]))
    els.append(f'<div id="{qid}" class="qc clip" data-start="{p["s0"]}" data-duration="{r3(p["s1"] - p["s0"])}" data-track-index="7"><i>DEPOSITION · CASE #0049 · Q{qn}</i><b>{chars}</b></div>')
    for j, c in enumerate(p["txt"]):
        if c == " ": continue
        A(f'tl.fromTo("#{qid}c{j}",{{opacity:0}},{{opacity:1,duration:0.01}},{r3(p["s0"] + 0.12 + j * 0.025)});')
# glitch tear on every cut
for p in PL[1:] + [dict(s0=END_T, kind="s")]:
    A(f'tl.fromTo("#tear",{{opacity:0.9,y:-40}},{{opacity:0,y:40,duration:0.1,ease:"none",immediateRender:false}},{r3(p["s0"] - 0.02)});')
A('tl.set("#tear",{opacity:0},0);')
# witness pill + exhibit cards
for i, p in enumerate(PL):
    if p["kind"] == "q": continue
    n = uniq.index(p["k"]) + 1; e = PL[i + 1]["s0"] if i + 1 < len(PL) else END_T
    els.append(f'<div id="wp_{p["id"]}" class="wp clip" data-start="{p["s0"]}" data-duration="{r3(e - p["s0"])}" data-track-index="3">WITNESS <b>{n:02d}</b> / {NW:02d}</div>')
    if p.get("ch"):
        cid = f"ex_{p['id']}"
        els.append(f'<div id="{cid}" class="ex"><b>{html.escape(p["ch"])}</b><span>{html.escape(p["cht"])}</span></div>')
        t_ex = max(p["s0"], HE + 0.05)
        A(f'tl.fromTo("#{cid}",{{x:-60,opacity:0}},{{x:0,opacity:1,duration:0.22,ease:"power3.out"}},{r3(t_ex)});')
        A(f'tl.to("#{cid}",{{opacity:0,duration:0.2}},{r3(t_ex + 1.5)});')
# redaction bars (base 100x100 box scaled, label moved separately) and static strips
bi = 0
for p in PL:
    for b in p["bars"]:
        kf = b["kf"]; end = min(b["until"] or p["s1"], p["s1"]) if b["until"] else (PL[PL.index(p) + 1]["s0"] if PL.index(p) + 1 < len(PL) else END_T)
        bid = f"rb{bi}"; lid = f"rl{bi}"; bi += 1
        bars.append(f'<div id="{bid}" class="rb"></div>'); bars.append(f'<div id="{lid}" class="rl">REDACTED</div>')
        def st(f):
            t, x0, y0, x1, y1 = f; m = 0.025; x0, y0, x1, y1 = max(0, x0 - m), max(0, y0 - m), min(1, x1 + m), min(1, y1 + m)
            return (x0 * 1080, y0 * 1920, (x1 - x0) * 1080, (y1 - y0) * 1920)
        x, y, w, h = st(kf[0])
        A(f'tl.set("#{bid}",{{opacity:1,x:{x:.1f},y:{y:.1f},scaleX:{w/100:.4f},scaleY:{h/100:.4f}}},{p["s0"]});')
        lop = 1 if w >= 230 else 0                          # no label on thin bars, none under the hook titles
        A(f'tl.set("#{lid}",{{opacity:{0 if p["s0"] < HE else lop},x:{x + w/2:.1f},y:{y + min(70, h/2):.1f}}},{p["s0"]});')
        if p["s0"] < HE and lop and end > HE: A(f'tl.set("#{lid}",{{opacity:1}},{r3(HE)});')
        for a_, b_ in zip(kf, kf[1:]):
            x, y, w, h = st(b_); t0 = max(a_[0], p["s0"]); d = b_[0] - t0
            if d <= 0.01: continue
            A(f'tl.to("#{bid}",{{x:{x:.1f},y:{y:.1f},scaleX:{w/100:.4f},scaleY:{h/100:.4f},duration:{r3(d)},ease:"none"}},{r3(t0)});')
            A(f'tl.to("#{lid}",{{x:{x + w/2:.1f},y:{y + min(70, h/2):.1f},duration:{r3(d)},ease:"none"}},{r3(t0)});')
        A(f'tl.set(["#{bid}","#{lid}"],{{opacity:0}},{r3(end)});')
    for si, (x0, y0, x1, y1) in enumerate(p["strips"]):
        e = PL[PL.index(p) + 1]["s0"] if PL.index(p) + 1 < len(PL) else END_T
        bars.append(f'<div id="st_{p["id"]}_{si}" class="strip clip" data-layout-allow-safe-zone data-start="{p["s0"]}" data-duration="{r3(e - p["s0"])}" data-track-index="4" '
                    f'style="left:{x0*1080:.0f}px;top:{y0*1920:.0f}px;width:{(x1-x0)*1080:.0f}px;height:{(y1-y0)*1920:.0f}px"><span>CAPTION REDACTED</span></div>')
    for mi, (x0, y0, x1, y1) in enumerate(p.get("masks", [])):   # plain band over a creator title that fights the HUD
        e = PL[PL.index(p) + 1]["s0"] if PL.index(p) + 1 < len(PL) else END_T
        bars.append(f'<div id="mk_{p["id"]}_{mi}" class="strip clip" data-layout-allow-safe-zone data-start="{p["s0"]}" data-duration="{r3(e - p["s0"])}" data-track-index="4" '
                    f'style="left:{x0*1080:.0f}px;top:{y0*1920:.0f}px;width:{(x1-x0)*1080:.0f}px;height:{(y1-y0)*1920:.0f}px"></div>')
# bleep chips
for p in PL:
    for j, (a, b) in enumerate(p["bleeps"]):
        cid = f"bc_{p['id']}_{j}"; by = f' style="top:{p["capy"] + 100}px"' if p.get("capy") else ""   # chip rides under a moved caption, off the label
        els.append(f'<div id="{cid}" class="bc"{by}>BLEEP</div>')
        A(f'tl.fromTo("#{cid}",{{scale:1.5,opacity:0}},{{scale:1,opacity:1,duration:0.08,ease:"power4.in"}},{r3(a)});')
        A(f'tl.set("#{cid}",{{opacity:0}},{r3(b + 0.05)});')
# karaoke captions: <=3 words / 14 chars, bleeped words become redaction blocks
for p in PL:
    ws = p["words"]; ch = []; cur = []
    for j, w in enumerate(ws):
        cur.append(w); nx = ws[j + 1][0] if j + 1 < len(ws) else ""
        ln = sum((5 if x[2] else len(x[0])) + 1 for x in cur) + len(nx)
        if len(cur) == 3 or w[0][-1] in ".,?!" or ln > 15: ch.append(cur); cur = []
    if cur: ch.append(cur)
    for j, c in enumerate(ch):
        s = max(p["s0"], c[0][1] - 0.04) if j else p["s0"]
        e = (ch[j + 1][0][1] - 0.04) if j + 1 < len(ch) else (PL[PL.index(p) + 1]["s0"] if PL.index(p) + 1 < len(PL) else END_T)
        cid = f"c_{p['id']}_{j}"
        spans = " ".join(f'<span id="{cid}w{k}" class="bk"></span>' if f else f'<span id="{cid}w{k}">{html.escape(w.upper())}</span>' for k, (w, _, f) in enumerate(c))
        cy = f' style="top:{p["capy"]}px"' if p.get("capy") else ""
        caps.append(f'<div id="{cid}" class="cap clip"{cy} data-layout-allow-safe-zone data-start="{r3(s)}" data-duration="{r3(e - s - 0.01)}" data-track-index="5">{spans}</div>')
        A(f'tl.fromTo("#{cid}",{{scale:0.85}},{{scale:1,duration:0.1,ease:"back.out(3)"}},{r3(s)});')
        for k, (w, wt, f) in enumerate(c):
            if not f: A(f'tl.to("#{cid}w{k}",{{color:"{GOLD}",duration:0.03}},{r3(max(s, wt))});')
# running timecode + REC blink (deterministic: a function of timeline time)
A(f'const tc={{v:0}}; tl.to(tc,{{v:{END},duration:{END},ease:"none",onUpdate:()=>{{const f=Math.floor(tc.v*30),s=Math.floor(f/30),m=Math.floor(s/60);'
  f'document.getElementById("tc").textContent="00:"+String(m).padStart(2,"0")+":"+String(s%60).padStart(2,"0")+":"+String(f%30).padStart(2,"0");}}}},0);')
for k in range(int(END / 1.0)): A(f'tl.set("#dot",{{opacity:{0.15 if k % 2 else 1}}},{k * 1.0});')
# case closed + end card
A(f'tl.fromTo("#case",{{scale:2.6,opacity:0,rotation:-8}},{{scale:1,opacity:1,rotation:-8,duration:0.14,ease:"power4.in"}},{END_T});')
A(f'tl.to("#case",{{y:-360,scale:0.62,duration:0.4,ease:"power3.inOut"}},{r3(END_T + 0.75)});')
A(f'tl.fromTo("#eshade",{{opacity:0}},{{opacity:1,duration:0.3}},{r3(END_T + 0.6)});')
for sel, d in (("#eo0", 0.7), ("#eo1", 0.8), ("#eo2", 0.9), ("#ev", 1.0), ("#ep", 1.1), ("#ess", 1.2), ("#eb", 1.35)):
    A(f'tl.fromTo("{sel}",{{y:40,opacity:0}},{{y:0,opacity:1,duration:0.3,ease:"power3.out"}},{r3(END_T + d)});')
A(f'tl.fromTo("#eb",{{scale:1}},{{scale:1.06,duration:0.25,yoyo:true,repeat:1,ease:"sine.inOut"}},{r3(END_T + 1.9)});')
BARS_HTML = "\n".join("        " + b for b in [x for x in bars if 'class="rl"' not in x] + [x for x in bars if 'class="rl"' in x])
page = f'''<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <title>Velario v13{T["V"]}: {T["name"]}</title>
    <script src="assets/gsap.min.js"></script>
    <style>
      @font-face {{ font-family: "Cinzel"; src: url("assets/fonts/Cinzel.woff2") format("woff2"); font-weight: 400 900; }}
      @font-face {{ font-family: "Glacial Indifference"; src: url("assets/fonts/Glacial-700.woff2") format("woff2"); font-weight: 700; }}
      :root {{ --gold: {GOLD}; }}
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: #000; }}
      #root {{ position: relative; width: 100%; height: 100%; background: #000; overflow: hidden; font-family: "Glacial Indifference", sans-serif; }}
      .full {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; }}
      #scan {{ position: absolute; inset: 0; background: repeating-linear-gradient(180deg, rgba(0,0,0,0.16) 0px, rgba(0,0,0,0.16) 2px, rgba(0,0,0,0) 2px, rgba(0,0,0,0) 5px); }}
      #vig {{ position: absolute; inset: 0; background: radial-gradient(90% 70% at 50% 50%, rgba(0,0,0,0) 55%, rgba(0,0,0,0.55) 100%); }}
      .rb {{ position: absolute; left: 0; top: 0; width: 100px; height: 100px; background: #050505; transform-origin: 0 0; opacity: 0; box-shadow: 0 0 0 1px rgba(201,160,74,0.25); }}
      .rl {{ position: absolute; left: 0; top: 0; width: 360px; margin-left: -180px; margin-top: -24px; height: 48px; text-align: center; font-size: 34px; letter-spacing: 0.3em;
        padding-left: 0.3em; color: var(--gold); opacity: 0; }}
      .strip {{ position: absolute; background: #050505; display: flex; align-items: center; justify-content: center; }}
      .strip span {{ font-size: 26px; letter-spacing: 0.3em; color: rgba(201,160,74,0.7); }}
      #tear {{ position: absolute; left: 0; top: 700px; width: 1080px; height: 520px; opacity: 0;
        background: repeating-linear-gradient(180deg, rgba(201,160,74,0.35) 0 6px, rgba(0,0,0,0) 6px 22px, rgba(255,255,255,0.18) 22px 26px, rgba(0,0,0,0) 26px 60px); }}
      #rec {{ position: absolute; left: 130px; top: 300px; display: flex; align-items: center; gap: 14px; font-size: 32px; letter-spacing: 0.2em; color: #fff; text-shadow: 0 2px 8px #000; }}
      #dot {{ width: 22px; height: 22px; border-radius: 11px; background: #d4202a; }}
      #tc {{ position: absolute; right: 230px; top: 300px; width: 300px; text-align: right; font-size: 32px; letter-spacing: 0.12em; color: #fff; text-shadow: 0 2px 8px #000; }}
      #fn {{ position: absolute; left: 130px; top: 348px; font-size: 22px; letter-spacing: 0.14em; color: rgba(255,255,255,0.75); text-shadow: 0 2px 8px #000; }}
      .wp {{ position: absolute; left: 130px; top: 392px; height: 48px; padding: 0 22px; border-radius: 24px; border: 2px solid var(--gold); background: rgba(0,0,0,0.65);
        display: flex; align-items: center; gap: 8px; font-size: 24px; letter-spacing: 0.16em; color: #fff; }}
      .wp b {{ color: var(--gold); }}
      .ex {{ position: absolute; left: 130px; top: 462px; padding: 18px 28px; background: #050505; border-left: 6px solid var(--gold); opacity: 0; display: flex; flex-direction: column; gap: 6px; }}
      .ex b {{ font-family: "Cinzel", serif; font-size: 52px; color: var(--gold); letter-spacing: 0.08em; }}
      .ex span {{ font-size: 32px; letter-spacing: 0.2em; color: #fff; }}
      .bc {{ position: absolute; left: 390px; top: 900px; width: 300px; height: 76px; border: 4px solid var(--gold); background: #000; color: var(--gold); font-family: "Cinzel", serif;
        font-weight: 700; font-size: 44px; letter-spacing: 0.16em; padding-left: 0.16em; display: flex; align-items: center; justify-content: center; opacity: 0; transform: rotate(-5deg); }}
      .cap {{ position: absolute; left: 130px; width: 720px; top: 1030px; text-align: center; font-size: 72px; line-height: 1.05; color: #fff;
        text-shadow: 0 5px 0 #000, 4px 4px 0 #000, -4px 4px 0 #000, 0 0 26px rgba(0,0,0,0.9); }}
      .bk {{ display: inline-block; width: 230px; height: 0.78em; background: #050505; border: 3px solid var(--gold); vertical-align: -0.04em; }}
      #h0 {{ position: absolute; left: 130px; width: 720px; top: 470px; text-align: center; font-size: 28px; letter-spacing: 0.3em; color: var(--gold); opacity: 0;
        text-shadow: 0 2px 10px #000; }}
      #h1 {{ position: absolute; left: 130px; width: 720px; top: 520px; text-align: center; font-family: "Cinzel", serif; font-weight: 700; font-size: 100px; line-height: 1.05;
        color: #fff; opacity: 0; text-shadow: 0 6px 30px #000, 0 0 60px rgba(0,0,0,0.8); }}
      #h2 {{ position: absolute; left: 130px; width: 720px; top: 760px; text-align: center; font-size: 46px; letter-spacing: 0.08em; color: var(--gold); opacity: 0;
        text-shadow: 0 4px 18px #000; }}
      .qc {{ position: absolute; inset: 0; background: #000; }}
      .qc i {{ position: absolute; left: 130px; width: 720px; top: 700px; text-align: center; font-style: normal; font-size: 26px; letter-spacing: 0.3em; color: var(--gold); }}
      .qc b {{ position: absolute; left: 130px; width: 720px; top: 770px; text-align: center; font-family: "Cinzel", serif; font-weight: 700; font-size: 76px; line-height: 1.15; color: #fff; }}
      #eo0 {{ top: 580px; font-size: 30px; letter-spacing: 0.24em; color: var(--gold); }}
      .face {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; opacity: 0; }}
      #t1 {{ position: absolute; left: 130px; width: 720px; top: 710px; text-align: center; font-family: "Cinzel", serif; font-weight: 700; font-size: 140px; letter-spacing: 0.08em;
        padding-left: 0.08em; color: var(--gold); text-shadow: 0 8px 30px #000; }}
      #t2 {{ position: absolute; left: 130px; width: 720px; top: 910px; text-align: center; font-size: 48px; letter-spacing: 0.12em; line-height: 1.25; color: #fff; text-shadow: 0 4px 18px #000; }}
      #t3 {{ position: absolute; left: 130px; width: 720px; top: 1060px; text-align: center; font-size: 25px; letter-spacing: 0.16em; color: #d9d2c4; text-shadow: 0 4px 18px #000; }}
      #case {{ position: absolute; left: 190px; top: 760px; width: 700px; height: 190px; border: 10px solid var(--gold); color: var(--gold); background: rgba(0,0,0,0.55);
        font-family: "Cinzel", serif; font-weight: 700; line-height: 1; white-space: nowrap; display: flex; flex-direction: column; gap: 14px; align-items: center; justify-content: center; opacity: 0; }}
      #case b {{ font-size: 84px; letter-spacing: 0.06em; padding-left: 0.06em; }}
      #case i {{ font-style: normal; font-family: "Glacial Indifference", sans-serif; font-size: 26px; letter-spacing: 0.3em; color: #fff; }}
      #eshade {{ position: absolute; inset: 0; background: linear-gradient(180deg, rgba(0,0,0,0.9) 0%, rgba(0,0,0,0.88) 55%, rgba(0,0,0,0.72) 72%, rgba(0,0,0,0.9) 100%); opacity: 0; }}
      .ec {{ position: absolute; left: 120px; width: 740px; text-align: center; opacity: 0; }}
      #eo1 {{ top: 640px; font-size: 60px; letter-spacing: 0.2em; color: #fff; }}
      #eo2 {{ top: 710px; font-family: "Cinzel", serif; font-weight: 700; font-size: 170px; line-height: 1.1; color: var(--gold); }}
      #ev {{ top: 912px; font-size: 30px; letter-spacing: 0.14em; color: #d9d2c4; }}
      #ev s {{ color: #fff; text-decoration-color: var(--gold); text-decoration-thickness: 3px; }}
      #ep {{ top: 972px; font-size: 36px; letter-spacing: 0.08em; color: #fff; }}
      #ess {{ top: 1024px; font-size: 28px; letter-spacing: 0.06em; color: #d9d2c4; }}
      #eb {{ top: 1110px; left: 190px; width: 600px; height: 110px; border-radius: 55px; background: linear-gradient(180deg,#D8B062,#A57B2C); color: #000;
        display: flex; align-items: center; justify-content: center; font-size: 34px; letter-spacing: 0.06em; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-layout-allow-blank data-start="0" data-duration="{END}" data-width="1080" data-height="1920">
{chr(10).join("      " + v for v in vids)}
      <div id="red" data-layout-allow-overlap data-layout-allow-occlusion data-layout-allow-overflow style="position:absolute;inset:0">
{BARS_HTML}
      </div>
      <div id="scan"></div><div id="vig"></div><div id="tear"></div>
      <div id="ui" data-layout-allow-overlap data-layout-allow-occlusion style="position:absolute;inset:0">
        <div id="rec"><i id="dot"></i>REC</div><div id="tc">00:00:00:00</div><div id="fn">CASE_0049_INVESTIGATION_2026.MOV</div>
{chr(10).join("        " + e for e in els if 'class="qc' not in e)}
      </div>
      <div id="capt" data-layout-allow-overlap style="position:absolute;inset:0">
{chr(10).join("        " + c for c in caps)}
      </div>
      <div id="hook" data-layout-allow-overlap style="position:absolute;inset:0">
        <div id="h0">INVESTIGATION · CASE #0049</div><div id="h1">THIS CAN&#8217;T<br/>BE REAL.</div><div id="h2">$49 EXTRAIT DE PARFUM?</div>
      </div>
      <div id="qs" data-layout-allow-occlusion style="position:absolute;inset:0">
{chr(10).join("        " + e for e in els if 'class="qc' in e)}
      </div>
      <div id="endc" data-layout-allow-overlap data-layout-allow-occlusion style="position:absolute;inset:0">
        <div id="eshade"></div>
        <div id="case"><b>IT&#8217;S REAL.</b><i>CASE #0049 · CLOSED</i></div>
        <div id="eo0" class="ec">THE $49 SECRET IS OUT</div>
        <div id="eo1" class="ec">ANY 3 FOR</div>
        <div id="eo2" class="ec">$129</div>
        <div id="ev" class="ec">VS <s>$147</s> BOUGHT SEPARATELY</div>
        <div id="ep" class="ec">35% PERFUME OIL · 10+ HOURS</div>
        <div id="ess" class="ec">FREE US SHIPPING · 30-DAY RETURNS</div>
        <div id="eb" class="ec">SHOP WEARVELARIO.COM</div>
      </div>
      <audio id="mix" src="assets/{AUD}" data-start="0" data-duration="{END}"></audio>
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
open(OUT, "w").write(page); print("ok", END, "witnesses", NW, "bars", bi)
