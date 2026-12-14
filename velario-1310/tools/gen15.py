# v15 "THE $49 SECRET" page: a true-crime case file. Narrator lines play over designed scenes (cold-open title slam,
# suspect mugshot, evidence board with red string, recovered tape, OOPS freeze, newspaper spin, lab report, the usual
# suspects, a $400 receipt torn to $49, CASE CLOSED). Creator lines are witnesses: shutter flash, WITNESS lower third
# with a deadpan status, karaoke captions. End card: THE $49 SECRET IS OUT / ANY 3 FOR $129. Usage: gen15.py timeline.json out.html
import json, sys, html
T = json.load(open(sys.argv[1])); OUT = sys.argv[2]
PL = T["plan"]; END = T["END"]; END_T = T["END_T"]; DIR = T["dir"]; GOLD = "#C9A04A"; RED = "#B3121B"; r3 = lambda x: round(x, 3)
by = {p["act"]: p for p in PL}
nxt = lambda i: PL[i + 1]["s0"] if i + 1 < len(PL) else END_T
vids, scenes, over, caps, js = [], [], [], [], []; A = js.append
def at(t): return r3(t)
def slam(sel, t, s=2.2, rot=None, d=0.14):
    r = f",rotation:{rot}" if rot is not None else ""
    A(f'tl.fromTo("{sel}",{{scale:{s},opacity:0{r}}},{{scale:1,opacity:1{r},duration:{d},ease:"power4.in"}},{at(t)});')
def rise(sel, t, y=40, d=0.3): A(f'tl.fromTo("{sel}",{{y:{y},opacity:0}},{{y:0,opacity:1,duration:{d},ease:"power3.out"}},{at(t)});')
def fade(sel, t, d=0.2, o=1): A(f'tl.fromTo("{sel}",{{opacity:0}},{{opacity:{o},duration:{d}}},{at(t)});')
def off(sel, t, d=0.15): A(f'tl.to("{sel}",{{opacity:0,duration:{d}}},{at(t)});')
def flash(t, o=0.85): A(f'tl.fromTo("#flash",{{opacity:{o}}},{{opacity:0,duration:0.14,ease:"power2.out",immediateRender:false}},{at(t)});')
def tear(t): A(f'tl.fromTo("#tear",{{opacity:0.85,y:-60}},{{opacity:0,y:60,duration:0.12,ease:"none",immediateRender:false}},{at(t - 0.02)});')
def scene(p, inner, s0=None, s1=None, cls=""):
    s0 = p["s0"] if s0 is None else s0; s1 = p["s1"] if s1 is None else s1
    scenes.append(f'<div id="sc_{p["id"]}" class="scene clip {cls}" data-layout-allow-occlusion data-layout-allow-overlap data-start="{at(s0)}" data-duration="{at(s1 - s0)}" data-track-index="1">{inner}</div>')
A('tl.set("#flash",{opacity:0},0); tl.set("#tear",{opacity:0},0);')
# ---------------- creator clips: video, witness card, shutter
uniq = []
for p in PL:
    if p["kind"] in "rs" and p["k"] not in uniq: uniq.append(p["k"])
TAGS = {"l18": "VERDICT: 10/10", "l17": "VERDICT: NAILED IT", "l20": "SENTENCE: BUY TRIPLES", "l24": "VERDICT: JUST GET IT", "l04": "VERDICT: GUILTY OF SEXY",
        "l00": "STATUS: KNEW", "l01": "STATUS: KNEW", "l21": "STATUS: KNEW", "l11": "STATUS: KNEW", "l13": "STATUS: KNEW", "l12": "STATUS: KNEW", "l10": "STATUS: KNEW"}
for i, p in enumerate(PL):
    if p["kind"] not in "rs": continue
    e = nxt(i)
    vids.append(f'<video id="v_{p["id"]}" class="clip full" src="assets/{DIR}/{p["id"]}.mp4" muted playsinline data-start="{p["s0"]}" data-duration="{r3(e - p["s0"])}" data-track-index="0"></video>')
    PRAISE = {"l16": "VERDICT: CAN'T TELL THEM APART", "l15": "VERDICT: SAME PROFILE", "l18": "VERDICT: 10/10", "l13": "VERDICT: CLEAN", "l12": "VERDICT: DECADENT",
              "l08": "VERDICT: OIL FELT", "l10": "VERDICT: BEAST MODE", "l04": "VERDICT: GUILTY OF SEXY", "l17": "VERDICT: NAILED IT", "l20": "SENTENCE: BUY TRIPLES",
              "l22": "VERDICT: TAKE MY MONEY", "l24": "VERDICT: JUST GET IT"}
    n = uniq.index(p["k"]) + 1; tag = PRAISE.get(p.get("src"), "VERDICT: NO DIFFERENCE") if p["act"] == "praise" else "EXHIBIT A: THE ORIGINAL" if p["act"] == "evidence" else TAGS.get(p.get("src"), {"labclip": f"LAB NOTE: {p['tag']}", "leak": "STATUS: SLIPPED", "leak1": "STATUS: SLIPPED",
                                                               "money": "STATUS: VICTIM", "coverup": "STATUS: KNEW", "verdict": "VERDICT: GUILTY"}.get(p["act"], p.get("tag") or ""))
    over.append(f'<div id="wc_{p["id"]}" class="wc clip" data-start="{p["s0"]}" data-duration="{r3(e - p["s0"])}" data-track-index="3"><b>WITNESS {n:02d}</b><span>{html.escape(tag)}</span></div>')
    A(f'tl.fromTo("#wc_{p["id"]}",{{x:-50,opacity:0}},{{x:0,opacity:1,duration:0.2,ease:"power3.out"}},{at(p["s0"] + 0.06)});')
    flash(p["s0"], 0.7)
    if p["act"] == "leak":
        over.append(f'<div id="lk_{p["id"]}" class="lk clip" data-start="{p["s0"]}" data-duration="{r3(e - p["s0"])}" data-track-index="3">LEAKED</div>')
        slam(f'#lk_{p["id"]}', p["s0"] + 0.25, 2.4, -9)
    if p.get("src") == "l08":                                  # "Holy mackerel": punch in on the reaction
        A(f'tl.fromTo("#v_{p["id"]}",{{scale:1}},{{scale:1.16,duration:0.1,ease:"power3.out"}},{at(p["s0"] + 0.45)});')
    for si, (x0, y0, x1, y1) in enumerate(p.get("strips", []) + p.get("masks", [])):
        over.append(f'<div id="st_{p["id"]}_{si}" class="strip clip" data-layout-allow-safe-zone data-start="{p["s0"]}" data-duration="{r3(e - p["s0"])}" data-track-index="2" '
                    f'style="left:{x0*1080:.0f}px;top:{y0*1920:.0f}px;width:{(x1-x0)*1080:.0f}px;height:{(y1-y0)*1920:.0f}px"></div>')
    for bi, b in enumerate(p.get("bars", [])):
        _, x0, y0, x1, y1 = b["kf"][0]; m = 0.025; x0, y0, x1, y1 = max(0, x0 - m), max(0, y0 - m), min(1, x1 + m), min(1, y1 + m)
        over.append(f'<div id="rb_{p["id"]}_{bi}" class="strip clip" data-layout-allow-safe-zone data-start="{p["s0"]}" data-duration="{r3(e - p["s0"])}" data-track-index="2" '
                    f'style="left:{x0*1080:.0f}px;top:{y0*1920:.0f}px;width:{(x1-x0)*1080:.0f}px;height:{(y1-y0)*1920:.0f}px"></div>')
vids.append(f'<video id="v_end" class="clip full" src="assets/{DIR}/broll.mp4" muted playsinline data-start="{END_T}" data-duration="{r3(END - END_T)}" data-track-index="0"></video>')
# ---------------- scenes
def nwords(p, sel_prefix, start_rel=0.0):
    """narrator caption, revealed word by word across the line's speech (minus the tail)"""
    ws = p["txt"].split(" "); total = sum(len(w) for w in ws); span = (p["s1"] - p["s0"]) - 0.35 - start_rel; acc = 0
    spans = []
    for j, w in enumerate(ws):
        spans.append(f'<span id="{sel_prefix}{j}">{html.escape(w)}</span>')
        A(f'tl.fromTo("#{sel_prefix}{j}",{{opacity:0,y:10}},{{opacity:1,y:0,duration:0.12}},{at(p["s0"] + start_rel + span * acc / total)});'); acc += len(w)
    return " ".join(spans)
for i, p in enumerate(PL):
    if p["kind"] != "n": continue
    if p["act"] not in ("cold", "reveal2"):
        cid = f"nc_{p['id']}"
        caps.append(f'<div id="{cid}" class="nc clip" data-layout-allow-safe-zone data-start="{p["s0"]}" data-duration="{r3(p["s1"] - p["s0"] + 0.05)}" data-track-index="5">{nwords(p, cid + "w")}</div>')
# creator karaoke captions: <=3 words / 15 chars per card, a bleeped designer name becomes a gold BLEEP block
for i, p in enumerate(PL):
    if p["kind"] not in "rs": continue
    ws = p["words"]; ch = []; cur = []
    for j, w in enumerate(ws):
        cur.append(w); nx = ws[j + 1][0] if j + 1 < len(ws) else ""
        ln = sum((5 if x[2] else len(x[0])) + 1 for x in cur) + len(nx)
        if len(cur) == 3 or w[0][-1] in ".,?!" or ln > 15: ch.append(cur); cur = []
    if cur: ch.append(cur)
    for j, c in enumerate(ch):
        s_ = max(p["s0"], c[0][1] - 0.04) if j else p["s0"]
        e_ = (ch[j + 1][0][1] - 0.04) if j + 1 < len(ch) else nxt(i)
        cid = f"c_{p['id']}_{j}"
        spans = " ".join(f'<span id="{cid}w{k}" class="bk">BLEEP</span>' if f else f'<span id="{cid}w{k}">{html.escape(w.upper())}</span>' for k, (w, _, f) in enumerate(c))
        cy = f' style="top:{p["capy"]}px"' if p.get("capy") else ""
        caps.append(f'<div id="{cid}" class="cap clip"{cy} data-layout-allow-safe-zone data-start="{r3(s_)}" data-duration="{r3(e_ - s_ - 0.01)}" data-track-index="6">{spans}</div>')
        A(f'tl.fromTo("#{cid}",{{scale:0.85}},{{scale:1,duration:0.1,ease:"back.out(3)"}},{r3(s_)});')
        for k, (w, wt, f) in enumerate(c):
            if not f: A(f'tl.to("#{cid}w{k}",{{color:"{GOLD}",duration:0.03}},{r3(max(s_, wt))});')
s = by["cold"]; t = s["s0"]
faces = "".join(f'<img id="cf{j}" class="ff" src="assets/{DIR}/pf_{f}.jpg" alt="">' for j, f in enumerate(("l09", "l04", "l07", "l14", "l08", "l12", "l09", "l04")))   # face crops only: no bottle label on screen before the reveal
scene(s, faces + '<div id="alert"><div id="at1" class="atape">SCAM ALERT · SCAM ALERT · SCAM ALERT · SCAM ALERT · SCAM ALERT</div>'
         '<div id="at2" class="atape">SCAM ALERT · SCAM ALERT · SCAM ALERT · SCAM ALERT · SCAM ALERT</div></div><div id="strobe"></div>'
         '<div id="ck" class="shk"><div id="g1"><div id="c0" class="ct">THIS FRAGRANCE BRAND</div><div id="c1" class="ct">HAS BEEN</div><div id="c2" class="ct">SCAMMING</div>'
         '<div id="c3" class="ct">INFLUENCERS</div></div><div id="g2"><div id="c5" class="ct">WATCH</div><div id="c6" class="ct">TILL THE END</div>'
         '<div id="c7" class="ct">TO SEE WHAT WE FOUND.</div></div><div id="c4" class="ct">CASE #0049 · OPENED</div></div>')
for j, ft in enumerate((0.25, 0.5, 0.75, 1.0, 1.25, 1.55, 2.1, 2.7)):
    A(f'tl.fromTo("#cf{j}",{{opacity:0.5}},{{opacity:0,duration:0.14,immediateRender:false}},{at(t + ft)}); tl.set("#cf{j}",{{opacity:0}},0);')
for st_ in (0.0, 0.22, 1.78, 2.36, 3.42):
    A(f'tl.fromTo("#strobe",{{opacity:0.75}},{{opacity:0,duration:0.16,immediateRender:false}},{at(t + st_)});')
A('tl.set("#strobe",{opacity:0},0);')
A(f'tl.fromTo("#at1",{{x:0}},{{x:-900,duration:{at(s["s1"] - t)},ease:"none"}},{at(t)}); tl.fromTo("#at2",{{x:-900}},{{x:0,duration:{at(s["s1"] - t)},ease:"none"}},{at(t)});')
A(f'tl.fromTo("#alert",{{scaleY:0}},{{scaleY:1,duration:0.12,ease:"power3.out"}},{at(t)});')
slam("#c0", t + 0.0, 2.4, None, 0.1); rise("#c1", t + 1.45, 20, 0.15); slam("#c2", t + 1.78, 2.2, -4, 0.1); slam("#c3", t + 2.36, 2.0, None, 0.1)
A(f'tl.to("#g1",{{opacity:0,duration:0.1}},{at(t + 3.32)});')
slam("#c5", t + 3.42, 1.8, None, 0.1); slam("#c6", t + 3.98, 1.8, None, 0.1); rise("#c7", t + 4.52, 20, 0.2); fade("#c4", t + 0.5, 0.3)
for tt_ in (0.02, 1.8, 2.38, 3.45): A(f'tl.fromTo("#ck",{{x:-22,y:10}},{{x:0,y:0,duration:0.4,ease:"elastic.out(1,0.3)",immediateRender:false}},{at(t + tt_)});')
# suspect: mugshot height chart, the bottle under a camera flash, $49 tag, SMELLS LIKE $400? stamp
s = by["suspect"]; t = s["s0"]
chart = "".join(f'<div class="hl" style="top:{360 + k * 82}px"><i>{72 - k * 2}</i></div>' for k in range(10))
scene(s, f'<div id="mg">{chart}<img id="sb" src="assets/img/red_aurus.png" alt=""></div>'
         '<div id="tag49"><i></i>$49</div><div id="pl"><b>SUSPECT #0049</b><span>BRAND: <em class="rdx">&#9608;&#9608;&#9608;&#9608;&#9608;&#9608;&#9608;</em> · EXTRAIT</span><span>RECORD: NONE</span></div>'
         '<div id="s400"><span>SMELLS LIKE</span><b>$400?</b></div>')
flash(t, 1.0); flash(t + 2.72, 0.9)
A(f'tl.fromTo("#sb",{{scale:1}},{{scale:1.05,duration:{at(s["s1"] - t)},ease:"none"}},{at(t)});')
rise("#pl", t + 0.15, 60)
A(f'tl.fromTo("#tag49",{{rotation:-60,opacity:0}},{{rotation:8,opacity:1,duration:0.7,ease:"elastic.out(1,0.4)"}},{at(t + 0.3)});')
slam("#s400", t + 3.45, 2.4, -6)
# evidence board (spans both board lines; the 90 cut's title card sits on top of it)
b2 = by["board2"]; b1 = by.get("board", b2); t = b1["s0"]; fast = b1 is b2
PF = [("l04", 140, 370, -7), ("l09", 640, 360, 6), ("l07", 130, 700, 5), ("l14", 645, 700, -5), ("l08", 395, 340, -3), ("l12", 392, 830, 4)]
CX, CY = 490, 700
pol = "".join(f'<div id="pf{j}" class="pf" style="left:{x}px;top:{y}px;transform:rotate({r}deg)"><img src="assets/{DIR}/pf_{f}.jpg" alt=""><i>W-{j + 1:02d}</i>'
              f'<b id="kn{j}">KNEW</b></div>' for j, (f, x, y, r) in enumerate(PF))
lines = "".join(f'<line id="rs{j}" x1="{x + 110}" y1="{y + 20}" x2="{CX}" y2="{CY}" />' for j, (f, x, y, r) in enumerate(PF))
pins = "".join(f'<i class="pin" style="left:{x + 101}px;top:{y + 11}px"></i>' for j, (f, x, y, r) in enumerate(PF))
scene(b1, f'<div id="bd"><div id="bdin">{pol}<svg id="strs" width="1080" height="1920" viewBox="0 0 1080 1920">{lines}</svg>{pins}'
          f'<div id="ic"><b>THE $49</b><span>SECRET</span></div></div></div>'
, s0=b1["s0"], s1=b2["s1"])
for j in range(len(PF)):
    A(f'tl.fromTo("#pf{j}",{{y:-70,opacity:0}},{{y:0,opacity:1,duration:0.18,ease:"back.out(2)"}},{at(t + 0.05 + j * 0.16)});')
    L = 520
    A(f'tl.fromTo("#rs{j}",{{attr:{{"stroke-dashoffset":{L}}}}},{{attr:{{"stroke-dashoffset":0}},duration:0.3,ease:"power2.out"}},{at(t + (1.0 if fast else 1.6) + j * 0.07)});')
slam("#ic", t + (0.9 if fast else 1.5), 1.8, -3)
A(f'tl.fromTo("#bdin",{{scale:1}},{{scale:1.07,duration:{at(b2["s1"] - b1["s0"])},ease:"none"}},{at(t)});')
for j in range(len(PF)): slam(f"#kn{j}", b2["s0"] + 2.05 + j * 0.1, 2.0, -12, 0.1)
if "title" in by:
    s = by["title"]; t = s["s0"]
    scene(s, '<div id="tt"><i>AN INVESTIGATION</i><b>THE $49</b><b class="g">SECRET</b><span>CASE #0049 · 2026</span></div>', cls="black")
    rise("#tt i", t + 0.05, 20); slam("#tt b:not(.g)", t + 0.2, 1.6); slam("#tt .g", t + 0.45, 2.2); fade("#tt span", t + 0.8, 0.3)
# recovered tape
s = by["tape"]; t = s["s0"]
scene(s, '<div id="tp"><i>RECOVERED FOOTAGE</i><svg id="play" width="170" height="170" viewBox="0 0 170 170"><circle cx="85" cy="85" r="80" fill="none" stroke="#C9A04A" stroke-width="5"/>'
         '<path d="M66 50 L124 85 L66 120 Z" fill="#C9A04A"/></svg><b>TAPE 07</b><span id="tpb">PLAY</span></div>', cls="black scanbg")
rise("#tp i", t + 0.05, 20); slam("#play", t + 0.2, 1.6); fade("#tp b", t + 0.35, 0.2)
for k in range(4): A(f'tl.set("#tpb",{{opacity:{1 if k % 2 == 0 else 0.15}}},{at(t + 0.4 + k * 0.35)});')
tear(t + 0.76); tear(s["s1"])
# OOPS freeze
s = by["oops"]; t = s["s0"]
scene(s, f'<img id="fz" class="fullimg" src="assets/{DIR}/{s["id"]}.jpg" alt=""><div class="dim"></div><div id="lk0">LEAKED</div><div id="oops">OOPS.</div>'
         '<div id="oo2">THEY WEREN&#8217;T SUPPOSED TO SAY THE PRICE.</div>')
A(f'tl.fromTo("#fz",{{scale:1}},{{scale:1.12,duration:{at(s["s1"] - t)},ease:"power1.out"}},{at(t)});')
slam("#lk0", t + 0.02, 2.6, -8, 0.1); slam("#oops", t + 0.12, 2.2); rise("#oo2", t + 0.32, 20, 0.2)
# and then another, and another
if "another" in by:
  s = by["another"]; t = s["s0"]; d = s["s1"] - t
  scene(s, f'<img id="an0" class="fullimg" src="assets/{DIR}/g_l21.jpg" alt=""><img id="an1" class="fullimg" src="assets/{DIR}/g_l20.jpg" alt=""><div class="dim2"></div>'
           '<div id="sl0" class="slp">SLIPPED</div><div id="sl1" class="slp">SLIPPED</div>')
  A(f'tl.set("#an1",{{opacity:0}},{at(t)}); tl.set("#an1",{{opacity:1}},{at(t + 0.98)}); tl.set("#sl1",{{opacity:0}},{at(t)});')
  flash(t, 0.9); flash(t + 0.98, 0.9); slam("#sl0", t + 0.35, 2.2, -10, 0.1); A(f'tl.set("#sl0",{{opacity:0}},{at(t + 0.98)});'); slam("#sl1", t + 1.3, 2.2, 8, 0.1)
# the newspaper
s = by["paper"]; t = s["s0"]
cols = "".join(f'<i style="width:{w}%"></i>' for w in (100, 96, 100, 88, 100, 93, 100, 72, 100, 97, 100, 84, 100, 90))
scene(s, f'<div id="np" data-layout-ignore><div class="mh">THE EVENING CASE</div><div class="dl"><span>JANUARY 2026</span><span>FINAL EDITION</span></div>'
         f'<div class="hd">THE $49 SECRET IS OUT</div><div class="sh">Influencers caught on camera leaking the price of a 35% Extrait de Parfum</div>'
         f'<div class="bd2"><div class="ph"><img src="assets/img/red_sin.png" alt=""></div><div class="tx">{cols}</div></div></div>', cls="black")
A(f'tl.fromTo("#np",{{rotation:600,scale:0.1,opacity:0}},{{rotation:-3,scale:1,opacity:1,duration:0.55,ease:"power3.out"}},{at(t)});')
A(f'tl.to("#np",{{scale:1.06,duration:{at(s["s1"] - t - 0.55)},ease:"none"}},{at(t + 0.55)});')
# the lab: A analyses, B reports
ROWS = [("PERFUME OIL", "35%"), ("TYPE", "EXTRAIT"), ("WEAR TIME", "10+ HRS"), ("BATCH", "SMALL · USA")]
def lab(p, done, p1=None):
    p1 = p1 or p["s1"]
    rows = "".join(f'<div class="lr"><i>{a}</i><b id="lv{p["id"]}{j}">{"ANALYZING" if not done else v}</b><svg id="ck{p["id"]}{j}" class="ckm" width="34" height="34" viewBox="0 0 34 34">'
                   f'<path d="M5 18 L14 27 L30 8" fill="none" stroke="#C9A04A" stroke-width="5"/></svg></div>' for j, (a, v) in enumerate(ROWS))
    st = '<div id="legit"><span>UNFORTUNATELY</span><b>IT&#8217;S TRUE.</b></div>' if done else ""
    scene(p, f'<div class="lab"><img class="lb" src="assets/img/red_rougeon.png" alt=""><div class="scanl" id="sl{p["id"]}"></div>'
             f'<div class="rp"><h3>LAB REPORT</h3><h4>SAMPLE #0049 · 50ML</h4>{rows}</div>{st}</div>', cls="black labbg", s1=p1)
    t = p["s0"]
    A(f'tl.fromTo("#sl{p["id"]}",{{y:0}},{{y:560,duration:0.9,ease:"sine.inOut",yoyo:true,repeat:{int((p1 - t) / 0.9)}}},{at(t)});')
    for j in range(len(ROWS)):
        if not done:
            A(f'tl.set("#ck{p["id"]}{j}",{{opacity:0}},{at(t)});')
            for k in range(3): A(f'tl.set("#lv{p["id"]}{j}",{{opacity:{0.25 if k % 2 else 1}}},{at(t + 0.15 + k * 0.3 + j * 0.05)});')
        else:
            A(f'tl.fromTo("#lv{p["id"]}{j}",{{opacity:0,x:20}},{{opacity:1,x:0,duration:0.15}},{at(t + 0.3 + j * 0.75)});')
            slam(f'#ck{p["id"]}{j}', t + 0.45 + j * 0.75, 1.8, None, 0.1)
    if done:
        slam("#legit", t + 4.62, 2.4, -7)
        if "legit3" in by:                                     # 90: the stamp clears, the readouts that explain it pulse
            A(f'tl.to("#legit",{{opacity:0,duration:0.2}},{at(by["legit3"]["s0"])});')
            for row, q in [(2, by[k]) for k in ("legit2",) if k in by] + [(0, by["legit3"])]:
                A(f'tl.fromTo("#lv{p["id"]}{row}",{{scale:1,color:"#ffffff"}},{{scale:1.25,color:"{GOLD}",duration:0.25,ease:"back.out(3)",transformOrigin:"0% 50%"}},{at(q["s0"] + 0.1)});')
lab(by["lab"], False); lab(by["legit"], True, (by.get("legit3") or by["legit"])["s1"])
# EXHIBIT A: designer brands don't want you to find out
if "exhibit" in by:
    s = by["exhibit"]; t = s["s0"]
    scene(s, f'<img id="exi" class="fullimg" src="assets/{DIR}/exhibit.jpg" alt=""><div class="dim"></div><div id="exa">EXHIBIT A</div>'
             '<div id="ext"><span>DESIGNER BRANDS</span><b>DON&#8217;T WANT YOU</b><span>TO FIND OUT</span></div>')
    A(f'tl.fromTo("#exi",{{scale:1.25}},{{scale:1.05,duration:{at(s["s1"] - t)},ease:"power1.out"}},{at(t)});')
    flash(t, 1.0); slam("#exa", t + 0.1, 2.4, -6, 0.1); rise("#ext span:first-child", t + 0.35, 30, 0.2); slam("#ext b", t + 1.0, 1.8, None, 0.12); rise("#ext span:last-child", t + 1.6, 20, 0.2)
# the reveal: four redacted bottles, the bars rip off on "Velario."
if "reveal" in by:
    s = by["reveal"]; t = s["s0"]; s2 = by["reveal2"]; t2 = s2["s0"]
    BT_ = [("aurus", 60), ("rosex", 300), ("rougeon", 540), ("sin", 780)]
    bots = "".join(f'<div id="rv{j}" class="rvb" style="left:{x}px"><img src="assets/img/hq_{n}.png" alt=""><div id="rx{j}" class="rxb">REDACTED</div></div>' for j, (n, x) in enumerate(BT_))
    scene(s, f'<div id="rvl">{bots}</div><div id="rvq">WHO IS IT?</div><div id="rvw">VELARIO</div><div id="rvs">EXTRAIT DE PARFUM · MADE IN USA</div>', cls="black", s1=s2["s1"])
    for j in range(4): A(f'tl.fromTo("#rv{j}",{{y:80,opacity:0}},{{y:0,opacity:0.55,duration:0.3,ease:"power3.out"}},{at(t + 0.05 + j * 0.12)});')
    rise("#rvq", t + 0.5, 20, 0.2); off("#rvq", t2 - 0.05, 0.08)
    flash(t2, 1.0)
    for j in range(4):
        A(f'tl.to("#rv{j}",{{opacity:1,duration:0.1}},{at(t2)});')
        A(f'tl.to("#rx{j}",{{x:{-700 if j < 2 else 700},rotation:{-25 if j < 2 else 25},opacity:0,duration:0.35,ease:"power3.in"}},{at(t2 + 0.03 + j * 0.04)});')
    slam("#rvw", t2 + 0.1, 2.6, None, 0.14); rise("#rvs", t2 + 0.45, 20, 0.25)
    A(f'tl.fromTo("#rvl",{{scale:1}},{{scale:1.06,duration:{at(s2["s1"] - t2)},ease:"none"}},{at(t2)});')
    A(f'tl.fromTo("#sc_{s["id"]}",{{x:-24}},{{x:0,duration:0.45,ease:"elastic.out(1,0.3)",immediateRender:false}},{at(t2)});')
# the usual suspects
s = by["who"]; t = s["s0"]
tags = "".join(f'<div id="ut{j}" class="ut" style="left:{x - 95}px"><i style="height:{h}px"></i><b>{v}</b></div>' for j, (x, h, v) in enumerate(((215, 170, "$300"), (490, 250, "$400"), (765, 140, "$500"))))
scene(s, f'{tags}<div id="us">THE USUAL SUSPECTS</div>', cls="black")
for j in range(3): A(f'tl.fromTo("#ut{j}",{{rotation:-35,y:-200,opacity:0}},{{rotation:0,y:0,opacity:1,duration:0.8,ease:"elastic.out(1,0.35)"}},{at(t + 0.05 + j * 0.15)});')
rise("#us", t + 0.6, 20)
# the receipt: prints, then tears to $49
s = by["receipt"]; t = s["s0"]
scene(s, '<div id="r49"><b>$49</b><span>EXTRAIT DE PARFUM · 50ML</span></div><div id="rwin"><div id="rc"><h3>RECEIPT</h3><h4>LUXURY FRAGRANCE · 50ML</h4><hr/>'
         '<p><span>EXTRAIT DE PARFUM</span></p><p><span>THE NAME ON THE BOTTLE</span></p><p><span>THE BOX. THE BAG. THE AD.</span></p><hr/>'
         '<div class="tot"><span>TOTAL</span><b>$400.00</b></div><h4>THANK YOU FOR OVERPAYING</h4></div></div>', cls="black")
A(f'tl.fromTo("#rc",{{y:760}},{{y:0,duration:1.05,ease:"steps(14)"}},{at(t + 0.02)}); tl.set("#r49",{{opacity:0}},{at(t)});')
A(f'tl.to("#rc",{{rotation:16,y:1500,x:120,duration:0.6,ease:"power2.in"}},{at(t + 1.3)});')
slam("#r49", t + 1.42, 1.9)
# case closed
s = by["closed"]; t = s["s0"]; s2 = by["closed2"]
scene(s, '<div id="fd"><div class="tab">CASE #0049</div><p>SUBJECT: <b>THE $49 SECRET</b></p><p>WITNESSES: <b>' + str(len(uniq)) + '</b></p><p>SUSPECT: <b>VELARIO</b></p>'
         '<p>FINDING: <b>IT&#8217;S REAL</b></p><p>NEXT STEP: <b>TRY IT YOURSELF</b></p></div><div id="case"><b>CASE CLOSED</b><i>#0049 · 2026</i></div>', cls="black", s1=s2["s1"])
rise("#fd", t, 30, 0.25); slam("#case", s2["s0"] + 0.05, 2.6, -8)
# cuts: a tear at every scene change into a creator line and back
for p in PL[1:]:
    if p["kind"] in "rs" and PL[PL.index(p) - 1]["kind"] not in "rs": tear(p["s0"])
tear(END_T)
# running timecode on the case HUD
A(f'const tc={{v:0}}; tl.to(tc,{{v:{END},duration:{END},ease:"none",onUpdate:()=>{{const f=Math.floor(tc.v*30),s=Math.floor(f/30),m=Math.floor(s/60);'
  f'document.getElementById("tc").textContent="00:"+String(m).padStart(2,"0")+":"+String(s%60).padStart(2,"0")+":"+String(f%30).padStart(2,"0");}}}},0);')
A(f'tl.to("#hud",{{opacity:0,duration:0.2}},{at(END_T)});')
A(f'tl.fromTo("#grain",{{x:0,y:0}},{{x:-260,y:-170,duration:0.4,ease:"steps(4)",repeat:{int(END / 0.4) + 1}}},0);')
# end card
A(f'tl.fromTo("#eshade",{{opacity:0}},{{opacity:1,duration:0.3}},{at(END_T)});')
for sel, d in (("#ew", 0.05), ("#eo0", 0.15), ("#eo1", 0.3), ("#eo2", 0.42), ("#ev", 0.6), ("#ep", 0.72), ("#ess", 0.84), ("#eb", 1.0)):
    rise(sel, END_T + d)
A(f'tl.fromTo("#eb",{{scale:1}},{{scale:1.06,duration:0.25,yoyo:true,repeat:1,ease:"sine.inOut"}},{at(END_T + 1.6)});')
page = f'''<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <title>Velario v15-{T["V"]}: THE $49 SECRET</title>
    <script src="assets/gsap.min.js"></script>
    <style>
      @font-face {{ font-family: "Cinzel"; src: url("assets/fonts/Cinzel.woff2") format("woff2"); font-weight: 400 900; }}
      @font-face {{ font-family: "Glacial Indifference"; src: url("assets/fonts/Glacial-700.woff2") format("woff2"); font-weight: 700; }}
      :root {{ --gold: {GOLD}; --red: {RED}; }}
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: #000; }}
      #root {{ position: relative; width: 100%; height: 100%; background: #000; overflow: hidden; font-family: "Glacial Indifference", sans-serif; color: #fff; }}
      .full {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; }}
      .scene {{ position: absolute; inset: 0; overflow: hidden; background: #070707; }}
      .black {{ background: radial-gradient(80% 60% at 50% 42%, #17140f 0%, #070707 70%); }}
      .scanbg {{ background: repeating-linear-gradient(180deg, rgba(255,255,255,0.05) 0 2px, rgba(0,0,0,0) 2px 6px), #050505; }}
      .labbg {{ background: linear-gradient(rgba(201,160,74,0.08) 1px, transparent 1px) 0 0/60px 60px, linear-gradient(90deg, rgba(201,160,74,0.08) 1px, transparent 1px) 0 0/60px 60px, #040505; }}
      .fullimg {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; }}
      .dim {{ position: absolute; inset: 0; background: radial-gradient(70% 55% at 50% 45%, rgba(0,0,0,0.35), rgba(0,0,0,0.8)); }}
      .dim2 {{ position: absolute; inset: 0; background: rgba(0,0,0,0.35); }}
      .ct {{ position: absolute; left: 120px; width: 740px; text-align: center; }}
      .ff {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; opacity: 0; }}
      #c0 {{ top: 380px; font-family: "Cinzel", serif; font-weight: 900; font-size: 100px; line-height: 1; color: #fff; opacity: 0; text-shadow: 0 10px 40px #000; }}
      #c1 {{ top: 712px; font-size: 56px; letter-spacing: 0.3em; padding-left: 0.3em; color: #d9d2c4; opacity: 0; }}
      #c2 {{ top: 790px; font-family: "Cinzel", serif; font-weight: 900; font-size: 124px; line-height: 1; color: var(--red); opacity: 0; white-space: nowrap; text-shadow: 0 10px 40px #000; }}
      #c3 {{ top: 945px; font-family: "Cinzel", serif; font-weight: 900; font-size: 96px; color: var(--gold); white-space: nowrap; opacity: 0; text-shadow: 0 10px 40px #000; }}
      #c5 {{ top: 560px; font-family: "Cinzel", serif; font-weight: 900; font-size: 150px; line-height: 1; opacity: 0; text-shadow: 0 10px 40px #000; }}
      #c6 {{ top: 730px; font-family: "Cinzel", serif; font-weight: 900; font-size: 96px; line-height: 1; color: var(--gold); opacity: 0; white-space: nowrap; text-shadow: 0 10px 40px #000; }}
      #c7 {{ top: 880px; font-size: 44px; letter-spacing: 0.12em; opacity: 0; }}
      #c4 {{ top: 1110px; font-size: 26px; letter-spacing: 0.3em; padding-left: 0.3em; color: var(--red); opacity: 0; }}
      #alert {{ position: absolute; left: -200px; top: 1330px; width: 1480px; height: 230px; transform: rotate(-6deg); }}
      .atape {{ position: absolute; left: 0; width: 2400px; height: 88px; background: #F2C230; color: #0a0a0a; font-size: 50px; letter-spacing: 0.2em; line-height: 88px; white-space: nowrap; font-weight: 700; }}
      #at1 {{ top: 0; }} #at2 {{ top: 120px; background: #C8202A; color: #fff; }}
      #strobe {{ position: absolute; inset: 0; background: #C8202A; mix-blend-mode: screen; opacity: 0; }}
      #exa {{ position: absolute; left: 240px; top: 470px; width: 600px; text-align: center; padding: 10px 0; border: 8px solid var(--red); color: var(--red); font-size: 84px; letter-spacing: 0.12em; font-weight: 700; opacity: 0; background: rgba(0,0,0,0.55); }}
      #ext {{ position: absolute; left: 90px; top: 700px; width: 900px; display: flex; flex-direction: column; align-items: center; gap: 10px; text-shadow: 0 8px 30px #000; }}
      #ext span {{ font-size: 54px; letter-spacing: 0.22em; color: #fff; opacity: 0; }}
      #ext b {{ font-family: "Cinzel", serif; font-weight: 900; font-size: 92px; color: var(--gold); white-space: nowrap; opacity: 0; }}
      #rvl {{ position: absolute; inset: 0; transform-origin: 540px 900px; }}
      .rvb {{ position: absolute; top: 560px; width: 240px; opacity: 0; }}
      .rvb img {{ width: 220px; display: block; }}
      .rxb {{ position: absolute; left: 6px; top: 172px; width: 208px; height: 92px; background: #080808; border: 3px solid var(--red); color: var(--red); font-size: 26px; font-weight: 700;
        letter-spacing: 0.08em; display: flex; align-items: center; justify-content: center; }}
      #rvq {{ position: absolute; left: 140px; top: 380px; width: 800px; text-align: center; font-size: 60px; letter-spacing: 0.3em; color: #fff; opacity: 0; }}
      #rvw {{ position: absolute; left: 90px; top: 330px; width: 900px; text-align: center; font-family: "Cinzel", serif; font-weight: 900; font-size: 150px; letter-spacing: 0.06em;
        color: var(--gold); opacity: 0; text-shadow: 0 10px 50px rgba(201,160,74,0.45); }}
      #rvs {{ position: absolute; left: 90px; top: 1110px; width: 900px; text-align: center; font-size: 28px; letter-spacing: 0.22em; color: #e8e2d4; opacity: 0; }}
      .rdx {{ font-style: normal; color: #e8e2d4; letter-spacing: -0.05em; }}
      .hl {{ position: absolute; left: 190px; width: 670px; height: 2px; background: rgba(255,255,255,0.14); }}
      .hl i {{ position: absolute; left: -60px; top: -16px; font-style: normal; font-size: 26px; color: rgba(255,255,255,0.4); }}
      #sb {{ position: absolute; left: 362px; top: 300px; height: 560px; }}
      #tag49 {{ position: absolute; left: 640px; top: 420px; width: 190px; height: 116px; background: linear-gradient(180deg,#D8B062,#A57B2C); color: #000; border-radius: 10px;
        font-family: "Cinzel", serif; font-weight: 900; font-size: 74px; display: flex; align-items: center; justify-content: center; transform-origin: 20px 58px; opacity: 0; }}
      #tag49 i {{ position: absolute; left: 12px; top: 50px; width: 16px; height: 16px; border-radius: 8px; background: #070707; }}
      #pl {{ position: absolute; left: 215px; top: 895px; width: 550px; padding: 18px 0; background: #050505; border: 4px solid #e8e2d4; display: flex; flex-direction: column;
        align-items: center; gap: 6px; opacity: 0; }}
      #pl b {{ font-family: "Cinzel", serif; font-size: 46px; color: var(--gold); letter-spacing: 0.06em; }}
      #pl span {{ font-size: 22px; letter-spacing: 0.2em; color: #e8e2d4; }}
      #s400 {{ position: absolute; left: 255px; top: 560px; width: 470px; padding: 16px 0 10px; border: 8px solid var(--red); background: rgba(0,0,0,0.6); color: #fff;
        display: flex; flex-direction: column; align-items: center; opacity: 0; }}
      #s400 span {{ font-size: 36px; letter-spacing: 0.24em; padding-left: 0.24em; }}
      #s400 b {{ font-family: "Cinzel", serif; font-weight: 900; font-size: 120px; line-height: 1; color: var(--gold); }}
      #bd {{ position: absolute; inset: 0; background: radial-gradient(90% 70% at 50% 40%, #241b12 0%, #120d09 60%, #070605 100%); }}
      #bdin {{ position: absolute; inset: 0; transform-origin: 490px 700px; }}
      .pf {{ position: absolute; width: 220px; padding: 12px 12px 44px; background: #ece7dc; box-shadow: 0 14px 30px rgba(0,0,0,0.7); opacity: 0; }}
      .pf img {{ display: block; width: 196px; height: 226px; object-fit: cover; }}
      .pf i {{ position: absolute; left: 0; bottom: 10px; width: 100%; text-align: center; font-style: normal; font-size: 22px; letter-spacing: 0.2em; color: #333; }}
      .pf b {{ position: absolute; left: 22px; top: 92px; width: 176px; text-align: center; border: 6px solid var(--red); color: var(--red); font-family: "Cinzel", serif;
        font-weight: 900; font-size: 48px; letter-spacing: 0.08em; background: rgba(236,231,220,0.55); opacity: 0; }}
      #strs {{ position: absolute; left: 0; top: 0; }}
      #strs line {{ stroke: var(--red); stroke-width: 4; stroke-dasharray: 520; stroke-dashoffset: 520; }}
      .pin {{ position: absolute; width: 18px; height: 18px; border-radius: 9px; background: radial-gradient(circle at 35% 35%, #ff5a5a, #8a0c12); }}
      #ic {{ position: absolute; left: 370px; top: 625px; width: 240px; height: 150px; background: #f1ead6; color: #111; display: flex; flex-direction: column; align-items: center;
        justify-content: center; box-shadow: 0 14px 30px rgba(0,0,0,0.7); opacity: 0; }}
      #ic b {{ font-family: "Cinzel", serif; font-weight: 900; font-size: 50px; line-height: 1; }}
      #ic span {{ font-size: 26px; letter-spacing: 0.3em; padding-left: 0.3em; color: var(--red); }}
      #tt60 {{ position: absolute; inset: 0; background: rgba(0,0,0,0.82); display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 18px; opacity: 0; }}
      #tt60 i, #tt i {{ font-style: normal; font-size: 30px; letter-spacing: 0.3em; padding-left: 0.3em; color: #d9d2c4; }}
      #tt60 b {{ font-family: "Cinzel", serif; font-weight: 900; font-size: 92px; color: var(--gold); white-space: nowrap; }}
      #tt60 span, #tt span {{ font-size: 26px; letter-spacing: 0.3em; padding-left: 0.3em; color: var(--red); }}
      #tt {{ position: absolute; left: 120px; width: 740px; top: 620px; display: flex; flex-direction: column; align-items: center; gap: 10px; }}
      #tt b {{ font-family: "Cinzel", serif; font-weight: 900; font-size: 150px; line-height: 1; }}
      #tt b.g {{ color: var(--gold); }}
      #tp {{ position: absolute; left: 120px; width: 740px; top: 600px; display: flex; flex-direction: column; align-items: center; gap: 30px; }}
      #tp i {{ font-style: normal; font-size: 40px; letter-spacing: 0.26em; padding-left: 0.26em; color: var(--gold); }}
      #tp b {{ font-family: "Cinzel", serif; font-size: 64px; letter-spacing: 0.1em; }}
      #tp span {{ font-size: 30px; letter-spacing: 0.3em; padding-left: 0.3em; color: var(--red); }}
      #lk0 {{ position: absolute; left: 300px; top: 470px; width: 380px; text-align: center; border: 8px solid var(--red); color: var(--red); font-family: "Cinzel", serif;
        font-weight: 900; font-size: 70px; letter-spacing: 0.1em; padding-left: 0.1em; background: rgba(0,0,0,0.5); opacity: 0; }}
      #oops {{ position: absolute; left: 120px; width: 740px; top: 640px; text-align: center; font-family: "Cinzel", serif; font-weight: 900; font-size: 168px; line-height: 1;
        color: #fff; text-shadow: 0 10px 40px #000; opacity: 0; }}
      #oo2 {{ position: absolute; left: 160px; width: 660px; top: 900px; text-align: center; font-size: 38px; line-height: 1.3; letter-spacing: 0.1em; color: var(--gold);
        text-shadow: 0 4px 18px #000; opacity: 0; }}
      .slp {{ position: absolute; left: 290px; top: 640px; width: 400px; text-align: center; border: 8px solid var(--red); color: var(--red); font-family: "Cinzel", serif;
        font-weight: 900; font-size: 66px; letter-spacing: 0.08em; padding-left: 0.08em; background: rgba(0,0,0,0.55); opacity: 0; }}
      #np {{ position: absolute; left: 150px; top: 360px; width: 680px; height: 740px; background: #e9e3d3; color: #111; padding: 26px 30px; opacity: 0;
        box-shadow: 0 30px 80px rgba(0,0,0,0.8); }}
      #np .mh {{ font-family: "Cinzel", serif; font-weight: 900; font-size: 52px; text-align: center; border-bottom: 3px solid #111; padding-bottom: 8px; }}
      #np .dl {{ display: flex; justify-content: space-between; font-size: 18px; letter-spacing: 0.2em; padding: 8px 0; border-bottom: 1px solid #111; }}
      #np .hd {{ font-family: "Cinzel", serif; font-weight: 900; font-size: 74px; line-height: 1.02; text-align: center; margin: 22px 0 12px; }}
      #np .sh {{ font-size: 25px; line-height: 1.3; text-align: center; color: #333; margin-bottom: 18px; }}
      #np .bd2 {{ display: flex; gap: 22px; }}
      #np .ph {{ width: 250px; height: 270px; background: #111; display: flex; align-items: center; justify-content: center; }}
      #np .ph img {{ height: 240px; }}
      #np .tx {{ flex: 1; display: flex; flex-direction: column; gap: 9px; padding-top: 4px; }}
      #np .tx i {{ display: block; height: 10px; background: #8d877b; }}
      .lab {{ position: absolute; inset: 0; }}
      .lb {{ position: absolute; left: 150px; top: 420px; height: 560px; }}
      .scanl {{ position: absolute; left: 120px; top: 420px; width: 340px; height: 6px; background: var(--gold); box-shadow: 0 0 30px 8px rgba(201,160,74,0.6); }}
      .rp {{ position: absolute; left: 480px; top: 440px; width: 380px; }}
      .rp h3 {{ font-family: "Cinzel", serif; font-size: 44px; color: var(--gold); letter-spacing: 0.06em; }}
      .rp h4 {{ font-size: 20px; letter-spacing: 0.2em; color: #a9a294; margin: 6px 0 22px; }}
      .lr {{ position: relative; border-top: 1px solid rgba(201,160,74,0.4); padding: 14px 0 16px; }}
      .lr i {{ display: block; font-style: normal; font-size: 20px; letter-spacing: 0.2em; color: #a9a294; }}
      .lr b {{ display: block; font-size: 38px; letter-spacing: 0.06em; color: #fff; margin-top: 4px; }}
      .ckm {{ position: absolute; right: 0; top: 30px; }}
      #legit {{ position: absolute; left: 150px; top: 640px; width: 680px; padding: 14px 0 6px; border: 10px solid var(--gold); background: rgba(0,0,0,0.78); display: flex;
        flex-direction: column; align-items: center; opacity: 0; }}
      #legit span {{ font-size: 46px; letter-spacing: 0.22em; padding-left: 0.22em; }}
      #legit b {{ font-family: "Cinzel", serif; font-weight: 900; font-size: 90px; line-height: 1.05; color: var(--gold); white-space: nowrap; }}
      .ut {{ position: absolute; top: 330px; width: 190px; display: flex; flex-direction: column; align-items: center; transform-origin: 95px 0; opacity: 0; }}
      .ut i {{ display: block; width: 3px; background: rgba(201,160,74,0.7); }}
      .ut b {{ display: flex; align-items: center; justify-content: center; width: 190px; height: 116px; border: 4px solid var(--gold); border-radius: 12px; background: #0b0b0b;
        font-family: "Cinzel", serif; font-weight: 900; font-size: 62px; color: var(--gold); }}
      #us {{ position: absolute; left: 120px; width: 740px; top: 880px; text-align: center; font-size: 40px; letter-spacing: 0.24em; padding-left: 0.24em; color: #d9d2c4; opacity: 0; }}
      #rwin {{ position: absolute; left: 250px; top: 340px; width: 480px; height: 780px; overflow: hidden; }}
      #rc {{ position: absolute; left: 0; top: 0; width: 480px; padding: 30px 34px; background: #f2efe8; color: #111; transform-origin: 50% 0;
        clip-path: polygon(0 0, 100% 0, 100% 100%, 92% 98%, 84% 100%, 76% 98%, 68% 100%, 60% 98%, 52% 100%, 44% 98%, 36% 100%, 28% 98%, 20% 100%, 12% 98%, 4% 100%, 0 98%); }}
      #rc h3 {{ font-family: "Cinzel", serif; font-weight: 900; font-size: 52px; text-align: center; letter-spacing: 0.1em; }}
      #rc h4 {{ font-size: 19px; letter-spacing: 0.18em; text-align: center; color: #555; margin: 8px 0; }}
      #rc hr {{ border: 0; border-top: 3px dashed #777; margin: 18px 0; }}
      #rc p {{ font-size: 26px; letter-spacing: 0.04em; padding: 9px 0; }}
      .tot {{ display: flex; justify-content: space-between; align-items: baseline; margin: 6px 0 22px; }}
      .tot span {{ font-size: 32px; letter-spacing: 0.16em; }}
      .tot b {{ font-family: "Cinzel", serif; font-weight: 900; font-size: 62px; }}
      #r49 {{ position: absolute; left: 120px; width: 740px; top: 560px; display: flex; flex-direction: column; align-items: center; gap: 8px; }}
      #r49 b {{ font-family: "Cinzel", serif; font-weight: 900; font-size: 260px; line-height: 1; color: var(--gold); text-shadow: 0 10px 50px rgba(201,160,74,0.25); }}
      #r49 span {{ font-size: 32px; letter-spacing: 0.2em; padding-left: 0.2em; color: #e8e2d4; }}
      #fd {{ position: absolute; left: 170px; top: 470px; width: 640px; height: 560px; background: #16130e; border: 2px solid rgba(201,160,74,0.5); padding: 90px 44px 0; opacity: 0; }}
      #fd .tab {{ position: absolute; left: -2px; top: -54px; width: 280px; height: 54px; background: #16130e; border: 2px solid rgba(201,160,74,0.5); border-bottom: 0;
        font-size: 26px; letter-spacing: 0.2em; color: var(--gold); display: flex; align-items: center; justify-content: center; }}
      #fd p {{ font-size: 26px; letter-spacing: 0.14em; color: #a9a294; padding: 16px 0; border-bottom: 1px solid rgba(201,160,74,0.25); }}
      #fd p b {{ color: #fff; }}
      #case {{ position: absolute; left: 180px; top: 650px; width: 620px; height: 200px; border: 10px solid var(--gold); color: var(--gold); background: rgba(0,0,0,0.7);
        font-family: "Cinzel", serif; font-weight: 900; display: flex; flex-direction: column; gap: 12px; align-items: center; justify-content: center; opacity: 0; }}
      #case b {{ font-size: 70px; line-height: 1; white-space: nowrap; }}
      #case i {{ font-style: normal; font-family: "Glacial Indifference", sans-serif; font-size: 26px; letter-spacing: 0.3em; color: #fff; }}
      .wc {{ position: absolute; left: 130px; top: 392px; padding: 14px 24px 14px 20px; background: rgba(5,5,5,0.88); border-left: 6px solid var(--gold); display: flex;
        flex-direction: column; gap: 4px; }}
      .wc b {{ font-family: "Cinzel", serif; font-size: 40px; color: var(--gold); letter-spacing: 0.08em; }}
      .wc span {{ font-size: 24px; letter-spacing: 0.18em; color: #fff; }}
      .lk {{ position: absolute; left: 600px; top: 400px; width: 250px; text-align: center; border: 6px solid var(--red); color: var(--red); font-family: "Cinzel", serif;
        font-weight: 900; font-size: 46px; letter-spacing: 0.1em; padding-left: 0.1em; background: rgba(0,0,0,0.55); opacity: 0; }}
      .strip {{ position: absolute; background: #050505; }}
      .nc {{ position: absolute; left: 120px; width: 740px; top: 1150px; text-align: center; font-family: "Cinzel", serif; font-weight: 700; font-size: 50px; line-height: 1.18;
        color: #fff; text-shadow: 0 4px 0 #000, 0 0 24px rgba(0,0,0,0.95); }}
      .bk {{ display: inline-block; padding: 0 14px; background: #050505; border: 3px solid var(--gold); color: var(--gold); font-family: "Cinzel", serif; font-size: 0.7em;
        letter-spacing: 0.1em; vertical-align: 0.08em; text-shadow: none; }}
      .cap {{ position: absolute; left: 130px; width: 720px; top: 1030px; text-align: center; font-size: 72px; line-height: 1.05; color: #fff;
        text-shadow: 0 5px 0 #000, 4px 4px 0 #000, -4px 4px 0 #000, 0 0 26px rgba(0,0,0,0.9); }}
      #grain {{ position: absolute; left: 0; top: 0; width: 1400px; height: 2200px; background: url("assets/{DIR}/grain.png") repeat; opacity: 0.55; }}
      #vig {{ position: absolute; inset: 0; background: radial-gradient(90% 70% at 50% 50%, rgba(0,0,0,0) 55%, rgba(0,0,0,0.5) 100%); }}
      #tear {{ position: absolute; left: 0; top: 700px; width: 1080px; height: 520px; opacity: 0;
        background: repeating-linear-gradient(180deg, rgba(201,160,74,0.35) 0 6px, rgba(0,0,0,0) 6px 22px, rgba(255,255,255,0.18) 22px 26px, rgba(0,0,0,0) 26px 60px); }}
      #flash {{ position: absolute; inset: 0; background: #fff; opacity: 0; }}
      #hud {{ position: absolute; inset: 0; }}
      #hl {{ position: absolute; left: 130px; top: 306px; display: flex; align-items: center; gap: 12px; font-size: 24px; letter-spacing: 0.2em; color: #fff; text-shadow: 0 2px 8px #000; }}
      #hl i {{ width: 16px; height: 16px; border-radius: 8px; background: var(--red); }}
      #tc {{ position: absolute; right: 230px; top: 306px; width: 300px; text-align: right; font-size: 24px; letter-spacing: 0.12em; color: #fff; text-shadow: 0 2px 8px #000; }}
      #eshade {{ position: absolute; inset: 0; background: linear-gradient(180deg, rgba(0,0,0,0.9) 0%, rgba(0,0,0,0.86) 55%, rgba(0,0,0,0.7) 72%, rgba(0,0,0,0.9) 100%); opacity: 0; }}
      .ec {{ position: absolute; left: 120px; width: 740px; text-align: center; opacity: 0; }}
      #ew {{ top: 470px; font-family: "Cinzel", serif; font-weight: 700; font-size: 64px; letter-spacing: 0.3em; padding-left: 0.3em; color: #fff; }}
      #eo0 {{ top: 560px; font-size: 32px; letter-spacing: 0.22em; color: var(--gold); }}
      #eo1 {{ top: 630px; font-size: 60px; letter-spacing: 0.2em; color: #fff; }}
      #eo2 {{ top: 700px; font-family: "Cinzel", serif; font-weight: 700; font-size: 170px; line-height: 1.1; color: var(--gold); }}
      #ev {{ top: 902px; font-size: 30px; letter-spacing: 0.14em; color: #d9d2c4; }}
      #ev s {{ color: #fff; text-decoration-color: var(--gold); text-decoration-thickness: 3px; }}
      #ep {{ top: 962px; font-size: 36px; letter-spacing: 0.08em; color: #fff; }}
      #ess {{ top: 1014px; font-size: 28px; letter-spacing: 0.06em; color: #d9d2c4; }}
      #eb {{ top: 1100px; left: 190px; width: 600px; height: 110px; border-radius: 55px; background: linear-gradient(180deg,#D8B062,#A57B2C); color: #000;
        display: flex; align-items: center; justify-content: center; font-size: 34px; letter-spacing: 0.06em; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-layout-allow-blank data-start="0" data-duration="{END}" data-width="1080" data-height="1920">
{chr(10).join("      " + v for v in vids)}
      <div id="ov" data-layout-allow-overlap data-layout-allow-occlusion data-layout-allow-overflow style="position:absolute;inset:0">
{chr(10).join("        " + o for o in over if 'class="strip' in o)}
      </div>
      <div id="scenes" data-layout-allow-overlap data-layout-allow-occlusion data-layout-allow-overflow style="position:absolute;inset:0">
{chr(10).join("        " + s for s in scenes)}
      </div>
      <div id="fxl" data-layout-allow-overlap data-layout-allow-occlusion data-layout-allow-overflow style="position:absolute;inset:0;overflow:hidden">
        <div id="grain"></div><div id="vig"></div><div id="tear"></div>
      </div>
      <div id="hud" data-layout-allow-overlap data-layout-allow-occlusion>
        <div id="hl"><i></i>CASE FILE #0049</div><div id="tc">00:00:00:00</div>
{chr(10).join("        " + o for o in over if 'class="strip' not in o)}
      </div>
      <div id="capt" data-layout-allow-overlap data-layout-allow-occlusion style="position:absolute;inset:0">
{chr(10).join("        " + c for c in caps)}
      </div>
      <div id="endc" data-layout-allow-overlap data-layout-allow-occlusion style="position:absolute;inset:0">
        <div id="eshade"></div>
        <div id="ew" class="ec">VELARIO</div>
        <div id="eo0" class="ec">THE $49 SECRET IS OUT</div>
        <div id="eo1" class="ec">ANY 3 FOR</div>
        <div id="eo2" class="ec">$129</div>
        <div id="ev" class="ec">VS <s>$147</s> BOUGHT SEPARATELY</div>
        <div id="ep" class="ec">35% PERFUME OIL · 10+ HOURS</div>
        <div id="ess" class="ec">FREE US SHIPPING · 30-DAY RETURNS</div>
        <div id="eb" class="ec">SHOP WEARVELARIO.COM</div>
      </div>
      <div id="flash"></div>
      <audio id="mix" src="assets/{T["audio"]}" data-start="0" data-duration="{END}"></audio>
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
open(OUT, "w").write(page); print("ok", END, "witnesses", len(uniq), "scenes", len(scenes))
