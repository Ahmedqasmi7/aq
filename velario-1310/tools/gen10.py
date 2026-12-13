# v10 "DON'T CHECK OUT": a premium ivory shopping-bag screen. $1,635 designer bag gets stopped, deleted item by item,
# Velario's three bottles drop in, the drop hard-cuts to the wordmark, hypercuts of the real bottles, counters, the $129
# total slams, a savings badge bursts, and the checkout tap lands the end card. Everything keyed to Elodie's words.
import json, sys, math, random
T=json.load(open(sys.argv[1])); OUT=sys.argv[2]
P=T["P"]; END=T["END"]; K=T["K"]; BT=T["BT"]
def W(i,w): return round(P[i]["t"]+(w/K-P[i]["a"]),3)
pu=lambda i: P[i]["punch"]; st=lambda i: P[i]["t"]; en=lambda i: P[i]["e"]
r3=lambda x: round(x,3)
t_drop=pu(8); t_hyp=pu(9); t_35=pu(10); t_10=pu(11); t_any=pu(12); t_129=W(12,17.24); t_save=pu(13); t_co=pu(14)
t_endc=r3(t_co+0.45)
DEL=[pu(4),pu(5),pu(6)]; ADD=[pu(7)+j*BT/2 for j in range(3)]
GOLD="#B0832F"
BOT=[  # generic designer silhouettes: no labels, no marks
 '<svg viewBox="0 0 100 140"><rect x="38" y="6" width="24" height="22" rx="3" fill="#1b1b1b"/><rect x="18" y="30" width="64" height="100" rx="10" fill="url(#gA)"/></svg>',
 '<svg viewBox="0 0 100 140"><rect x="40" y="4" width="20" height="30" rx="2" fill="#2a2a2a"/><path d="M50 36 L86 80 L50 134 L14 80 Z" fill="url(#gB)"/></svg>',
 '<svg viewBox="0 0 100 140"><circle cx="50" cy="20" r="14" fill="#1b1b1b"/><rect x="22" y="36" width="56" height="96" rx="28" fill="url(#gC)"/></svg>']
DEFS='<svg width="0" height="0" style="position:absolute"><defs><linearGradient id="gA" x1="0" x2="1"><stop offset="0" stop-color="#cfc6b6"/><stop offset="1" stop-color="#8f8676"/></linearGradient><linearGradient id="gB" x1="0" x2="1"><stop offset="0" stop-color="#d8cdbb"/><stop offset="1" stop-color="#9a8e7b"/></linearGradient><linearGradient id="gC" x1="0" x2="1"><stop offset="0" stop-color="#c9c0b0"/><stop offset="1" stop-color="#857c6d"/></linearGradient></defs></svg>'
VEL=[("aurus","AURUS"),("rougeon","ROUGEON"),("sin","SIN")]
def drow(i):
    return (f'<div id="d{i}" class="rowwrap" style="top:{530+i*180}px"><div class="delbar">DELETE</div>'
            f'<div id="dc{i}" class="card"><div class="thumb">{BOT[i]}</div><div class="meta"><b>DESIGNER EAU DE PARFUM</b><span>100 ml</span></div><div class="price">$545.00</div></div></div>')
def vrow(p,i):
    k,n=VEL[i]
    return (f'<div id="{p}v{i}" class="rowwrap" style="top:{530+i*180}px"><div class="card"><div class="thumb"><img src="assets/img/{k}.jpg" alt=""></div>'
            f'<div class="meta"><b>VELARIO {n}</b><span>Extrait de Parfum · 50 ml</span></div><div class="tag">ANY 3</div></div></div>')
CAPS=[ # (id, start, end, text, cls)
 ("k0",pu(0),st(1)-0.04,"WAIT.","huge"),
 ("k1",pu(1)-0.25,st(2)-0.04,"DON'T HIT CHECKOUT!","big"),
 ("k2",pu(2),st(3)-0.04,"$1,635?","huge gold"),
 ("k3",st(3),pu(4)-0.03,"FOR 3 PERFUMES?","big"),
 ("k4",pu(4),pu(5)-0.03,"DELETE.","big"),("k5",pu(5),pu(6)-0.03,"DELETE.","big"),("k6",pu(6),st(7)-0.03,"DELETE.","big"),
 ("k7",st(7),t_drop-0.03,"NOW ADD THESE.","big gold"),
 ("k12",st(12),t_129-0.03,"ANY 3 FOR","big"),("k12b",t_129,st(13)-0.04,"$129.","huge gold"),
 ("k13",st(13),st(14)-0.04,"YOU JUST SAVED","big"),
 ("k14",st(14),t_endc,"NOW CHECKOUT.","big gold"),
]
HYP=[("aurus",0),("rougeon",1),("sin",2),("rosex",3),("solis",4),("azure",5)]
hyp_t=[r3(t_hyp+j*BT) for j in range(len(HYP))]
HYPW=[("INSPIRED BY",st(9)),("THE DESIGNER SCENTS",W(9,11.04)),("YOU LOVE.",W(9,12.0))]
random.seed(10)
CONF=[(random.uniform(-520,520),random.uniform(-760,260),random.uniform(-540,540),random.choice([GOLD,"#D9B76A","#111"]),random.randint(10,22)) for _ in range(46)]
js=[]
def A(s): js.append(s)
# ---- bag 1 (0 -> drop)
A('tl.fromTo("#fing",{x:260,y:520,opacity:0},{x:0,y:0,opacity:1,duration:0.42,ease:"power2.out"},0.0);')
A(f'tl.to("#fing",{{x:30,y:180,opacity:0,duration:0.25,ease:"power2.in"}},{r3(pu(1)+0.1)});')
A(f'tl.fromTo("#bag1",{{scale:1.08}},{{scale:1,duration:0.3,ease:"expo.out"}},{pu(0)});')
A(f'tl.fromTo("#xbtn",{{opacity:0,scale:2.2,rotation:-12}},{{opacity:1,scale:1,rotation:-6,duration:0.12,ease:"power4.in"}},{pu(1)});')
for k,dx in enumerate([22,-18,14,-9,5,0]): A(f'tl.to("#btn1",{{x:{dx},duration:0.035,ease:"none"}},{r3(pu(1)+k*0.035)});')
A(f'tl.to("#xbtn",{{opacity:0,duration:0.1}},{r3(st(2)-0.05)});')
A(f'tl.fromTo("#tot1",{{scale:1}},{{scale:1.35,color:"{GOLD}",duration:0.18,ease:"back.out(3)"}},{pu(2)});')
A(f'tl.to("#tot1",{{scale:1,color:"#111",duration:0.25}},{r3(st(3)+0.2)});')
A(f'const C1={{v:0}}; tl.fromTo(C1,{{v:0}},{{v:1635,duration:0.42,ease:"power2.out",immediateRender:false,onUpdate:()=>{{document.getElementById("tot1n").textContent="$"+Math.round(C1.v).toLocaleString("en-US")+".00"}}}},{pu(2)});')
for j in range(3): A(f'tl.fromTo("#dc{j}",{{scale:1}},{{scale:1.05,duration:0.08,yoyo:true,repeat:1,ease:"power2.out"}},{r3(W(3,3.92)+j*BT/2)});')
left=[1635,1090,545,0]
for j,t in enumerate(DEL):
    A(f'tl.fromTo("#d{j} .delbar",{{opacity:0}},{{opacity:1,duration:0.04}},{r3(t-0.08)});')
    A(f'tl.to("#dc{j}",{{x:-1150,duration:0.22,ease:"power3.in"}},{r3(t-0.06)});')
    A(f'tl.to("#d{j} .delbar",{{opacity:0,duration:0.1}},{r3(t+0.2)});')
    A(f'const D{j}={{v:{left[j]}}}; tl.fromTo(D{j},{{v:{left[j]}}},{{v:{left[j+1]},duration:0.2,ease:"power2.out",immediateRender:false,onUpdate:()=>{{const s="$"+Math.round(D{j}.v).toLocaleString("en-US")+".00";document.getElementById("tot1n").textContent=s;document.getElementById("btn1n").textContent=s}}}},{r3(t)});')
    A(f'tl.set("#cnt1",{{textContent:"({2-j})"}},{r3(t)});')
A(f'tl.fromTo("#empty",{{opacity:0}},{{opacity:1,duration:0.15}},{r3(DEL[2]+0.25)});')
A(f'tl.to("#empty",{{opacity:0,duration:0.1}},{r3(ADD[0]-0.05)});')
for j,t in enumerate(ADD):
    A(f'tl.fromTo("#av{j}",{{y:-900,opacity:0}},{{y:0,opacity:1,duration:0.24,ease:"back.out(1.6)"}},{r3(t-0.12)});')
    A(f'tl.set("#cnt1",{{textContent:"({j+1})"}},{r3(t)});')
A(f'tl.set(["#tot1n","#btn1n"],{{textContent:"$129.00"}},{r3(ADD[2])});')
# ---- drop: wordmark
A(f'tl.fromTo("#vword",{{scale:1.9,opacity:0}},{{scale:1,opacity:1,duration:0.22,ease:"expo.out"}},{t_drop});')
A(f'tl.fromTo("#vtrio",{{scale:1.25}},{{scale:1.05,duration:{r3(t_hyp-t_drop)},ease:"power2.out"}},{t_drop});')
A(f'tl.fromTo("#vrule",{{scaleX:0}},{{scaleX:1,duration:0.3,ease:"power3.out"}},{r3(t_drop+0.1)});')
# ---- hypercuts
for j,t in enumerate(hyp_t):
    A(f'tl.fromTo("#h{j}",{{scale:{1.32 if j%2 else 1.18},rotation:{-2 if j%2 else 2}}},{{scale:{1.12 if j%2 else 1.0},rotation:0,duration:{BT},ease:"power2.out"}},{t});')
for j,(w,t) in enumerate(HYPW): A(f'tl.fromTo("#hw{j}",{{opacity:0,y:30,scale:1.3}},{{opacity:1,y:0,scale:1,duration:0.14,ease:"expo.out"}},{r3(t)});')
# ---- 35%
A(f'const C2={{v:0}}; tl.fromTo(C2,{{v:0}},{{v:35,duration:0.45,ease:"power3.out",immediateRender:false,onUpdate:()=>{{document.getElementById("n35").textContent=Math.round(C2.v)+"%"}}}},{t_35});')
A(f'tl.fromTo("#n35",{{scale:1.5}},{{scale:1,duration:0.3,ease:"expo.out"}},{t_35});')
A(f'tl.fromTo("#s35a",{{opacity:0,y:20}},{{opacity:1,y:0,duration:0.2}},{r3(W(10,13.44))});')
A(f'tl.fromTo("#s35b",{{opacity:0,y:20}},{{opacity:1,y:0,duration:0.2}},{r3(W(10,13.84))});')
A(f'tl.fromTo("#b35",{{x:600,rotation:14}},{{x:0,rotation:0,duration:0.4,ease:"back.out(1.4)"}},{t_35});')
# ---- 10+
A(f'tl.fromTo("#ring",{{strokeDashoffset:1885}},{{strokeDashoffset:0,duration:0.7,ease:"power3.inOut"}},{r3(t_10-0.1)});')
A(f'tl.fromTo("#n10",{{scale:1.6,opacity:0}},{{scale:1,opacity:1,duration:0.2,ease:"expo.out"}},{t_10});')
A(f'tl.fromTo("#s10",{{opacity:0,y:20}},{{opacity:1,y:0,duration:0.2}},{r3(t_10+0.15)});')
# ---- bag 2
A(f'tl.fromTo("#bag2",{{x:1080}},{{x:0,duration:0.22,ease:"power3.out"}},{r3(t_any-0.1)});')
A(f'tl.fromTo("#old2",{{opacity:0}},{{opacity:1,duration:0.15}},{r3(t_any)});')
A(f'tl.fromTo("#strike",{{scaleX:0}},{{scaleX:1,duration:0.2,ease:"power2.out"}},{r3(W(12,16.64))});')
A(f'tl.fromTo("#tot2n",{{opacity:0,scale:2.4}},{{opacity:1,scale:1,duration:0.16,ease:"power4.in"}},{r3(t_129-0.12)});')
A(f'tl.to("#btn2",{{scale:1.06,duration:0.1,yoyo:true,repeat:1}},{r3(t_129)});')
A(f'tl.fromTo("#badge",{{opacity:0,scale:0.2,rotation:-20}},{{opacity:1,scale:1,rotation:-6,duration:0.3,ease:"back.out(2.2)"}},{r3(W(13,18.88))});')
A(f'tl.to("#badge",{{opacity:0,scale:0.8,duration:0.15}},{r3(st(14)-0.05)});')
for j,(x,y,r,c,s) in enumerate(CONF):
    A(f'tl.fromTo("#cf{j}",{{x:0,y:0,rotation:0,opacity:1}},{{x:{x:.0f},y:{y:.0f},rotation:{r:.0f},opacity:0,duration:1.3,ease:"power2.out"}},{r3(W(13,18.88)+0.02*(j%5))});')
A(f'tl.fromTo("#fing2",{{x:240,y:420,opacity:0}},{{x:0,y:0,opacity:1,duration:0.3,ease:"power2.out"}},{r3(t_co-0.3)});')
A(f'tl.fromTo("#fing2",{{scale:1}},{{scale:0.8,duration:0.06,yoyo:true,repeat:1}},{t_co});')
A(f'tl.fromTo("#ripple",{{scale:0.2,opacity:0.6}},{{scale:3.2,opacity:0,duration:0.45,ease:"power2.out"}},{t_co});')
A(f'tl.to("#btn2",{{scale:0.95,duration:0.06,yoyo:true,repeat:1}},{t_co});')
# ---- end card
A(f'tl.fromTo("#etrio",{{scale:1.12,opacity:0}},{{scale:1,opacity:1,duration:0.4,ease:"power3.out"}},{t_endc});')
for j,d in enumerate([0.05,0.25,0.45]): A(f'tl.fromTo("#e{j}",{{opacity:0,y:24}},{{opacity:1,y:0,duration:0.3,ease:"power3.out"}},{r3(t_endc+d)});')
# ---- captions
for cid,a,b,txt,c in CAPS:
    A(f'tl.fromTo("#{cid}",{{opacity:0,scale:{1.5 if "huge" in c else 1.3}}},{{opacity:1,scale:1,duration:0.14,ease:"expo.out"}},{r3(a)});')
    A(f'tl.to("#{cid}",{{opacity:0,duration:0.05}},{r3(b-0.05)});')
# ---- global punches + flashes on hits
HITS=[pu(0),pu(1),pu(2),*DEL,t_drop,t_35,t_10,t_129,W(13,18.88),t_co]
for h in HITS:
    for k,(x,y) in enumerate([(14,-9),(-11,7),(7,-4),(0,0)]): A(f'tl.to("#shake",{{x:{x},y:{y},duration:0.033,ease:"none"}},{r3(h+k*0.033)});')
for h in [pu(0),t_drop,t_35,t_129,t_co]: A(f'tl.fromTo("#flash",{{opacity:0.75}},{{opacity:0,duration:0.18,ease:"power2.out"}},{r3(h)});')
for t in hyp_t[1:]+[t_10,t_any]: A(f'tl.fromTo("#flash",{{opacity:0.35}},{{opacity:0,duration:0.1}},{r3(t)});')
def seg(id_,a,b,inner,extra=""):
    return f'<div id="{id_}" class="layer clip" data-start="{r3(a)}" data-duration="{r3(b-a)}" data-track-index="1" data-layout-allow-overlap data-layout-allow-occlusion data-layout-allow-overflow{extra}>{inner}</div>'
bag1=('<div id="bag1" class="screen">'
 '<div class="hdr"><b>Your Bag <span id="cnt1">(3)</span></b><span>Secure checkout</span></div>'
 +"".join(drow(i) for i in range(3))+"".join(vrow("a",i) for i in range(3))+
 '<div id="empty" class="empty">Your bag is empty</div>'
 '<div class="totrow"><span>Total</span><span id="tot1"><span id="tot1n">$1,635.00</span></span></div>'
 '<div id="btn1" class="btn">CHECKOUT · <span id="btn1n">$1,635.00</span></div>'
 '<div id="xbtn" class="xbtn">DON\'T</div>'
 '<div id="fing" class="fing" style="left:600px;top:1167px"></div></div>')
bag2=('<div id="bag2" class="screen">'
 '<div class="hdr"><b>Your Bag (3)</b><span>Secure checkout</span></div>'
 +"".join(vrow("b",i) for i in range(3))+
 '<div class="totrow"><span>Total</span><span class="tots"><span id="old2" class="old">$1,635.00<i id="strike"></i></span><span id="tot2n" class="new">$129.00</span></span></div>'
 '<div id="btn2" class="btn gold">CHECKOUT · $129.00</div>'
 '<div id="ripple" class="ripple" style="left:583px;top:1150px"></div>'
 '<div id="fing2" class="fing" style="left:600px;top:1167px"></div>'
 '<div id="badge" class="badge"><span>YOU SAVED</span><b>$1,506</b></div>'
 +"".join(f'<i id="cf{j}" class="cf" style="background:{c};width:{s}px;height:{max(6,s//2)}px"></i>' for j,(x,y,r,c,s) in enumerate(CONF))+'</div>')
drop=('<img id="vtrio" class="droptrio" src="assets/img/trio.jpg" alt="">'
 '<div class="vwrap"><div id="vword" class="vword">VELARIO</div><div id="vrule" class="vrule"></div></div>')
hyp="".join(f'<div class="hcut clip" id="hc{j}" data-start="{hyp_t[j]}" data-duration="{r3((hyp_t[j+1] if j+1<len(hyp_t) else t_35)-hyp_t[j])}" data-track-index="2"><img id="h{j}" class="full" src="assets/img/{k}.jpg" alt=""></div>' for j,(k,_) in enumerate(HYP))
hypw='<div class="hwords">'+"".join(f'<div id="hw{j}" class="hw{" gold" if j==2 else ""}">{w}</div>' for j,(w,t) in enumerate(HYPW))+'</div>'
s35=('<div class="bigstat"><div id="n35" class="bignum">0%</div><div id="s35a" class="sub">PERFUME OIL</div><div id="s35b" class="sub2">EXTRAIT DE PARFUM</div></div>'
 '<img id="b35" class="sidebottle" src="assets/img/cut_rougeon.png" alt="">')
s10=('<div class="bigstat"><svg class="ringsvg" viewBox="0 0 640 640"><circle cx="320" cy="320" r="300" fill="none" stroke="#E6DDCC" stroke-width="14"/>'
 f'<circle id="ring" cx="320" cy="320" r="300" fill="none" stroke="{GOLD}" stroke-width="14" stroke-linecap="round" stroke-dasharray="1885" stroke-dashoffset="1885" transform="rotate(-90 320 320)"/></svg>'
 '<div id="n10" class="bignum ten">10+</div><div id="s10" class="sub">HOURS ON SKIN</div></div>')
endc=('<img id="etrio" class="endimg" src="assets/img/trio.jpg" alt="">'
 '<div id="e0" class="e1">ANY 3 FOR $129</div><div id="e1" class="e2">WEARVELARIO.COM</div><div id="e2" class="e3">FREE US SHIPPING ON 2+ · 30-DAY RETURNS</div>')
caps="".join(f'<div id="{cid}" class="cap {c}">{txt}</div>' for cid,a,b,txt,c in CAPS)
page=f'''<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="assets/gsap.min.js"></script>
    <style>
      @font-face {{ font-family: "Cinzel"; src: url("assets/fonts/Cinzel.woff2") format("woff2"); font-weight: 400 900; }}
      @font-face {{ font-family: "Glacial Indifference"; src: url("assets/fonts/Glacial-700.woff2") format("woff2"); font-weight: 700; }}
      :root {{ --ivory: #F4EFE6; --ink: #111111; --gold: {GOLD}; --line: #E3DACA; }}
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: var(--ivory); }}
      #root {{ position: relative; width: 100%; height: 100%; background: var(--ivory); overflow: hidden; font-family: "Inter", sans-serif; color: var(--ink); }}
      #shake {{ position: absolute; inset: 0; }}
      .layer {{ position: absolute; inset: 0; overflow: hidden; }}
      .screen {{ position: absolute; inset: 0; background: var(--ivory); }}
      .hdr {{ position: absolute; left: 130px; right: 220px; top: 425px; display: flex; justify-content: space-between; align-items: baseline; border-bottom: 2px solid var(--ink); padding-bottom: 18px; }}
      .hdr b {{ font-family: "Glacial Indifference", sans-serif; font-size: 52px; letter-spacing: 0.01em; }}
      .hdr span {{ font-size: 26px; color: #6f675a; letter-spacing: 0.04em; }}
      .rowwrap {{ position: absolute; left: 130px; width: 730px; height: 164px; }}
      .delbar {{ opacity: 0; position: absolute; inset: 0; background: var(--ink); color: #fff; border-radius: 22px; display: flex; align-items: center; justify-content: flex-end; padding-right: 44px;
        font-family: "Glacial Indifference", sans-serif; font-size: 38px; letter-spacing: 0.12em; }}
      .card {{ position: absolute; inset: 0; background: #fff; border-radius: 22px; border: 1px solid var(--line); box-shadow: 0 10px 30px rgba(60,45,20,0.08);
        display: flex; align-items: center; gap: 22px; padding: 0 26px 0 16px; }}
      .thumb {{ width: 132px; height: 132px; border-radius: 16px; background: #F1ECE2; display: flex; align-items: center; justify-content: center; overflow: hidden; flex: none; }}
      .thumb svg {{ width: 84px; height: 116px; }} .thumb img {{ width: 132px; height: 132px; object-fit: cover; }}
      .meta {{ flex: 1; display: flex; flex-direction: column; gap: 8px; }}
      .meta b {{ font-family: "Glacial Indifference", sans-serif; font-size: 28px; letter-spacing: 0.03em; }}
      .meta span {{ font-size: 28px; white-space: nowrap; color: #6f675a; }}
      .price {{ font-family: "Glacial Indifference", sans-serif; font-size: 32px; }}
      .tag {{ flex: none; font-family: "Glacial Indifference", sans-serif; font-size: 28px; letter-spacing: 0.08em; color: var(--gold); border: 2px solid var(--gold); border-radius: 30px; padding: 6px 14px; }}
      #av0, #av1, #av2 {{ opacity: 0; }}
      .empty {{ position: absolute; left: 130px; right: 220px; top: 740px; text-align: center; font-size: 40px; color: #8a8273; opacity: 0; }}
      .totrow {{ position: absolute; left: 130px; width: 730px; top: 1080px; display: flex; justify-content: space-between; align-items: center; font-family: "Glacial Indifference", sans-serif; font-size: 40px; }}
      #tot1 {{ display: inline-block; transform-origin: 100% 50%; }}
      .tots {{ display: flex; align-items: center; gap: 22px; }}
      .old {{ position: relative; color: #9b9283; font-size: 34px; }}
      .old i {{ position: absolute; left: -4px; right: -4px; top: 52%; height: 4px; background: var(--gold); transform-origin: 0 50%; }}
      .new {{ color: var(--gold); font-size: 60px; display: inline-block; transform-origin: 100% 50%; }}
      .btn {{ position: absolute; left: 130px; width: 730px; top: 1160px; height: 110px; border-radius: 55px; background: var(--ink); color: #fff; display: flex; align-items: center; justify-content: center;
        font-family: "Glacial Indifference", sans-serif; font-size: 40px; letter-spacing: 0.08em; }}
      .btn.gold {{ background: linear-gradient(180deg,#C99A43,#9E7426); }}
      .xbtn {{ position: absolute; left: 315px; top: 1125px; width: 360px; height: 180px; border: 10px solid var(--gold); border-radius: 18px; color: var(--gold); background: rgba(244,239,230,0.9);
        display: flex; align-items: center; justify-content: center; font-family: "Glacial Indifference", sans-serif; font-size: 96px; letter-spacing: 0.06em; opacity: 0; }}
      .fing {{ position: absolute; width: 96px; height: 96px; border-radius: 50%; background: rgba(17,17,17,0.28); border: 4px solid rgba(255,255,255,0.9); box-shadow: 0 8px 24px rgba(0,0,0,0.25); opacity: 0; }}
      .ripple {{ position: absolute; width: 130px; height: 130px; border-radius: 50%; border: 6px solid var(--gold); opacity: 0; }}
      .badge {{ position: absolute; left: 225px; top: 600px; width: 540px; height: 540px; border-radius: 50%; background: radial-gradient(circle at 35% 30%, #E2BF6F, #A27629 70%); color: #fff;
        display: flex; flex-direction: column; align-items: center; justify-content: center; box-shadow: 0 30px 80px rgba(120,80,20,0.35); opacity: 0; }}
      .badge span {{ font-family: "Glacial Indifference", sans-serif; font-size: 48px; letter-spacing: 0.14em; }}
      .badge b {{ font-family: "Cinzel", serif; font-weight: 700; font-size: 150px; line-height: 1.05; }}
      .cf {{ position: absolute; left: 495px; top: 870px; opacity: 0; }}
      .cap {{ position: absolute; left: 130px; right: 220px; top: 255px; height: 160px; display: flex; align-items: center; justify-content: center; text-align: center; white-space: nowrap;
        font-family: "Glacial Indifference", sans-serif; color: var(--ink); opacity: 0; }}
      .cap.big {{ font-size: 70px; }} .cap.huge {{ font-size: 128px; }} .cap.gold {{ color: var(--gold); }}
      .full {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; }}
      .vwrap {{ position: absolute; left: 130px; right: 220px; top: 300px; display: flex; flex-direction: column; align-items: center; }}
      .vword {{ font-family: "Cinzel", serif; font-weight: 600; font-size: 112px; letter-spacing: 0.12em; padding-left: 0.12em; color: var(--ink); white-space: nowrap; }}
      .vrule {{ width: 420px; height: 5px; background: var(--gold); margin-top: 18px; }}
      .droptrio {{ position: absolute; left: 90px; top: 560px; width: 900px; height: 900px; object-fit: contain; }}
      .hcut {{ position: absolute; inset: 0; overflow: hidden; background: #fff; }}
      .hwords {{ position: absolute; left: 130px; right: 220px; top: 280px; display: flex; flex-direction: column; align-items: center; gap: 4px; }}
      .hw {{ font-family: "Glacial Indifference", sans-serif; font-size: 62px; color: var(--ink); white-space: nowrap; opacity: 0; background: rgba(244,239,230,0.88); padding: 2px 22px; }}
      .hw.gold {{ color: var(--gold); }}
      .bigstat {{ position: absolute; left: 130px; right: 220px; top: 300px; height: 900px; display: flex; flex-direction: column; align-items: center; justify-content: center; }}
      .bignum {{ font-family: "Cinzel", serif; font-weight: 700; font-size: 240px; line-height: 1; color: var(--ink); }}
      .bignum.ten {{ position: absolute; top: 300px; font-size: 260px; color: var(--gold); }}
      .ringsvg {{ position: absolute; top: 130px; width: 640px; height: 640px; }}
      .sub {{ font-family: "Glacial Indifference", sans-serif; font-size: 64px; letter-spacing: 0.1em; margin-top: 20px; }}
      .bigstat .sub {{ opacity: 0; }} #s10 {{ position: absolute; top: 800px; }}
      .sub2 {{ font-family: "Cinzel", serif; font-size: 42px; letter-spacing: 0.12em; color: var(--gold); margin-top: 12px; opacity: 0; }}
      .sidebottle {{ position: absolute; right: 240px; top: 1010px; height: 330px; }}
      .endimg {{ position: absolute; left: 175px; top: 580px; width: 640px; height: 640px; object-fit: cover; border-radius: 30px; }}
      .e1 {{ position: absolute; left: 130px; right: 220px; top: 300px; text-align: center; font-family: "Cinzel", serif; font-weight: 700; font-size: 70px; color: var(--ink); letter-spacing: 0.04em; }}
      .e2 {{ position: absolute; left: 130px; right: 220px; top: 405px; text-align: center; font-family: "Cinzel", serif; font-size: 48px; letter-spacing: 0.14em; color: var(--gold); }}
      .e3 {{ position: absolute; left: 130px; right: 220px; top: 480px; text-align: center; font-family: "Glacial Indifference", sans-serif; font-size: 28px; letter-spacing: 0.06em; color: #4b453b; }}
      #flash {{ position: absolute; inset: 0; background: #fff; opacity: 0; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-layout-allow-blank data-start="0" data-duration="{END}" data-width="1080" data-height="1920">
      {DEFS}
      <div id="shake">
        {seg("s-bag1",0,t_drop,bag1)}
        {seg("s-drop",t_drop,t_hyp,drop)}
        {hyp}
        {seg("s-hyw",t_hyp,t_35,hypw)}
        {seg("s-35",t_35,t_10,s35)}
        {seg("s-10",t_10,t_any-0.1,s10)}
        {seg("s-bag2",t_any-0.1,t_endc,bag2)}
        {seg("s-end",t_endc,END,endc)}
        <div id="s-cap" class="layer clip" data-start="0" data-duration="{END}" data-track-index="3" data-layout-allow-overlap data-layout-allow-occlusion>{caps}</div>
      </div>
      <div id="flash" class="clip" data-start="0" data-duration="{END}" data-track-index="4"></div>
      <audio id="mix" src="assets/audio/reel10_mix.wav" data-start="0" data-duration="{END}"></audio>
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      tl.set("#flash", {{ opacity: 0 }}, 0); tl.set("#shake", {{ x: 0, y: 0 }}, 0);
      {chr(10).join("      "+s for s in js)}
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
'''
open(OUT,"w").write(page); print("ok END",END,"drop",t_drop,"endcard",t_endc)
