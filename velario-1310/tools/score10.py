# v10 "DON'T CHECK OUT": 150 BPM club cue in F minor (all synthesized: kick, 808, claps, hats, saw plucks, FM bell),
# Elodie VO chunks snapped so each punch word lands on the 8th-note grid, ElevenLabs SFX on their words.
# A record scratch opens on silence, a thin groove under the cart, the full drop lands on "Velario".
import numpy as np, subprocess, json, os, sys
from scipy.signal import butter, sosfilt
SR=48000; D="/tmp/claude-0/s/698467489436/scratchpad/v10/"; os.makedirs(D,exist_ok=True)
FX="/home/user/aq/velario-1310/reel-src/sfx10/"; FX9="/home/user/aq/velario-1310/reel-src/sfx9/"
TAKE=sys.argv[1]; OUT=sys.argv[2]; K=1.08; rng=np.random.default_rng(10)
_c={}
def wav(p):
    if p not in _c:
        raw=subprocess.run(["ffmpeg","-v","error","-i",p,"-ac","2","-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout
        _c[p]=np.frombuffer(raw,np.float32).reshape(-1,2).astype(np.float64)
    return _c[p]
# chunks in take seconds: a, b, punch, weight(2=beat grid, 1=8th grid), text
C=[(0.06,0.52,0.08,2,"Wait."),(0.62,1.82,1.12,1,"Don't hit checkout!"),(2.06,3.56,2.08,2,"Sixteen thirty-five?"),
(3.66,5.22,3.92,1,"For three perfumes?"),(5.82,6.12,5.84,2,"Delete."),(6.22,6.90,6.24,2,"Delete."),(7.02,7.74,7.04,2,"Delete."),
(7.98,9.06,8.00,1,"Now add these."),(9.18,10.02,9.20,2,"Velario."),(10.14,12.90,10.16,1,"Inspired by the designer scents you love."),
(12.94,14.90,12.96,2,"Thirty-five percent perfume oil."),(14.94,16.34,14.96,2,"Ten-plus hours."),(16.42,18.42,16.44,2,"Any three for one twenty-nine."),
(18.46,20.90,18.88,1,"You just saved fifteen hundred dollars."),(20.94,21.86,21.12,2,"Now checkout.")]
BPM=150; BT=60/BPM; G=np.arange(0,40,BT); H=np.arange(0,40,BT/2)
GAP={2:0.12,7:0.1,8:0.12,14:0.15}
P=[]
for i,(a,b,pk,pw,txt) in enumerate(C):
    a/=K; b/=K; pk/=K; po=pk-a
    earliest=(P[-1]["e"]+GAP.get(i,0.03) if P else 0.25)+po
    grid=G if pw>=2 else H
    punch=float(grid[grid>=earliest-0.02][0])
    if punch-earliest>0.16: punch=float(H[H>=earliest-0.02][0])
    st=punch-po; P.append({"i":i,"t":round(st,3),"e":round(st+b-a,3),"punch":round(punch,3),"pw":pw,"txt":txt,"a":round(a,4),"b":round(b,4)})
for p in P: print(p["i"],p["t"],p["punch"],p["e"],p["txt"][:40])
END=round(P[-1]["e"]+2.2,3); N=int(END*SR)
B=np.zeros((N,2)); FXB=np.zeros((N,2)); VO=np.zeros(N)
def put(buf,t,x,g=1.0):
    i=int(round(t*SR))
    if i<0: x=x[-i:]; i=0
    if i>=N: return
    j=min(N,i+len(x)); buf[i:j]+=x[:j-i]*g
tt=lambda n: np.arange(n)/SR
st2=lambda y,w=1.0: np.stack([y,y*w],1)
def kick(g=1.0):
    t=tt(int(0.32*SR)); f=48+160*np.exp(-t*45); y=np.tanh(2.6*np.sin(2*np.pi*np.cumsum(f)/SR))*np.exp(-t*9); y[:160]+=np.linspace(0.8,0,160); return st2(y)*g
def b808(f,dur,g=1.0,glide=0.0):
    t=tt(int(dur*SR)); ff=f*(1+glide*np.exp(-t*20)); y=np.tanh(2.0*np.sin(2*np.pi*np.cumsum(ff)/SR))*np.minimum(1,t/0.004)*np.exp(-t*2.2)
    fo=int(0.02*SR); y[-fo:]*=np.linspace(1,0,fo); return st2(y)*g
HP=butter(4,8000,"hp",fs=SR,output="sos"); BP=butter(2,[900,2500],btype="band",fs=SR,output="sos")
def hat(g=1.0,dec=110):
    n=int(0.05*SR); y=sosfilt(HP,rng.standard_normal(n))*np.exp(-tt(n)*dec); return np.stack([y*0.8,y],1)*g
def clap(g=1.0):
    n=int(0.22*SR); t=tt(n); y=np.zeros(n)
    for d in (0,0.009,0.018,0.027): k=int(d*SR); y[k:]+=rng.standard_normal(n-k)*np.exp(-t[:n-k]*(60 if d<0.027 else 18))
    y=sosfilt(BP,y); return np.stack([y,y*0.9],1)*g
def pluck(midis,dur=0.28,g=1.0):          # detuned saw chord through a decaying low-pass
    n=int(dur*SR); t=tt(n); y=np.zeros(n)
    for m in midis:
        f=440*2**((m-69)/12)
        for dt in (-0.12,0,0.12): y+=((t*f*2**(dt/12))%1*2-1)
    out=np.zeros(n); cut=600+5200*np.exp(-t*14); a=0.0
    for k in range(0,n,256):
        sos=butter(2,min(cut[k],20000),fs=SR,output="sos"); out[k:k+256]=sosfilt(sos,y[k:k+256])
    out*=np.exp(-t*7)*np.minimum(1,t/0.003); return np.stack([out*0.9,out],1)*g/len(midis)
def bell(m,g=1.0):
    n=int(0.9*SR); t=tt(n); f=440*2**((m-69)/12); y=np.sin(2*np.pi*f*t+2.2*np.exp(-t*6)*np.sin(2*np.pi*f*3.5*t))*np.exp(-t*4.5); return st2(y)*g
def riser(dur,g=1.0):
    n=int(dur*SR); t=tt(n); y=rng.standard_normal(n); out=np.zeros(n)
    for k in range(0,n,512):
        fc=400+9000*(k/n)**2; out[k:k+512]=sosfilt(butter(2,[fc,min(fc*1.6,22000)],btype="band",fs=SR,output="sos"),y[k:k+512])
    return st2(out*(t/dur)**2)*g
t_groove=P[2]["t"]; t_vel=P[8]["punch"]; t_end=P[14]["punch"]
CH=[[65,68,72],[63,68,72],[61,65,68],[60,64,67]]     # Fm, Ab/Eb, Db, C (one bar each)
RT=[29,32,25,24]                                       # 808 roots F Ab Db C
CLUB=[0,3,6,8,12]                                      # jersey-club kick 16ths in a bar of 16
for k,t0 in enumerate(G):
    if t0>=t_end-0.02: break
    beat=k%4; bar=k//4; s16=BT/4
    if t0<t_groove-0.02: continue
    drop=t0>=t_vel-0.02
    if not drop:                                       # thin groove: kick on 1, clap on 3, 8th hats
        if beat==0: put(B,t0,kick(0.9)); put(B,t0,b808(440*2**((RT[bar%4]-69)/12),BT*1.8,0.5))
        if beat==2: put(B,t0,clap(0.8))
        for j in range(2): put(B,t0+j*BT/2,hat(0.45 if j==0 else 0.3))
        if t0>=t_vel-BT*4-0.02:                         # last bar: 16th hats into the drop
            for j in range(4): put(B,t0+j*s16,hat(0.35+0.1*j))
        continue
    for j in range(4):
        pos=beat*4+j
        if pos in CLUB: put(B,t0+j*s16,kick(1.0))
        put(B,t0+j*s16,hat((0.55 if j%2==0 else 0.32)*(1.25 if j==2 else 1)))
    if beat in (1,3): put(B,t0,clap(1.0))
    if beat==0:
        put(B,t0,b808(440*2**((RT[bar%4]-69)/12),BT*3.6,0.75,glide=0.4))
        put(B,t0,bell(CH[bar%4][2]+12,0.35))
    for j in (0,1): put(B,t0+j*BT/2,pluck(CH[bar%4],g=0.55 if j==0 else 0.35))
# build: riser + stop into the drop
put(B,t_vel-BT*4,riser(BT*4,0.9))
# ending: a clean stop on "checkout", then one Fm chord and 808 ring under the end card
put(B,t_end,b808(440*2**((29-69)/12),2.2,0.8)); put(B,t_end,pluck([65,68,72,77],dur=1.6,g=0.8)); put(B,t_end,bell(84,0.4))
def W(i,w): return P[i]["t"]+(w/K-P[i]["a"])
def fx(name,t,g=1.0,lib=FX): put(FXB,t,wav(lib+name+".mp3"),g)
fx("scratch",P[0]["punch"]-0.04,1.1)
fx("tick",P[2]["punch"],0.8)                      # counter rolls to $1,635
fx("pop",W(3,3.92),0.6)                           # "three"
for i in (4,5,6): fx("delete",P[i]["punch"]-0.05,1.0)
for j in range(3): fx("pop",P[7]["punch"]+j*BT/2,0.8)   # three Velario bottles drop in
fx("impact",t_vel,1.1,FX9)
fx("tick",P[10]["punch"],0.75)                    # 0 -> 35%
fx("whoosh",P[11]["punch"]-0.1,0.6,FX9)
fx("kaching",W(12,17.24),1.0,FX9)                 # "one twenty-nine"
fx("sparkle",W(13,18.88)-0.05,2.2)                # "saved"
fx("tap",t_end,1.2)
A=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",TAKE,"-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout,np.float32).astype(np.float64)
for p in P:
    y=A[int(p["a"]*SR):int(p["b"]*SR)].copy(); f=int(0.008*SR); y[:f]*=np.linspace(0,1,f); y[-f:]*=np.linspace(1,0,f); put(VO,p["t"],y)
VO=VO+0.15*sosfilt(butter(2,200,fs=SR,output="sos"),VO)+0.35*sosfilt(butter(2,[2200,5500],btype="band",fs=SR,output="sos"),VO)
e=np.sqrt(np.convolve(VO**2,np.ones(int(0.05*SR))/int(0.05*SR),"same"))+1e-6; ref=np.percentile(e[e>0.01],70); VO=VO*np.clip((ref/e)**0.45,0.7,2.2)
env=np.convolve(np.abs(VO),np.ones(int(0.03*SR))/int(0.03*SR),"same")
duck=1/(1+(env/0.012)**1.2*0.8); duck=np.convolve(duck,np.ones(int(0.12*SR))/int(0.12*SR),"same"); duck=np.clip(duck,0.32,1)
def norm(x): return x/(np.sqrt(np.mean(x[np.abs(x).sum(1)>1e-4]**2))+1e-9)
MG=float(sys.argv[3]) if len(sys.argv)>3 else 0.040; FG=float(sys.argv[4]) if len(sys.argv)>4 else 0.042
BED=norm(B)*MG*duck[:,None]+norm(FXB)*FG*np.clip(duck,0.6,1)[:,None]
sp=env>0.02; print("speech-to-bed dB:",round(20*np.log10(np.sqrt(np.mean(VO[sp]**2))/np.sqrt(np.mean(BED[sp]**2))),1))
mix=BED+VO[:,None]
raw=OUT+".raw.wav"
subprocess.run(["ffmpeg","-v","error","-y","-f","f64le","-ar",str(SR),"-ac","2","-i","-","-c:a","pcm_s24le",raw],input=mix.tobytes(),check=True)
r=subprocess.run(["ffmpeg","-hide_banner","-i",raw,"-af","loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json","-f","null","-"],capture_output=True,text=True).stderr
j=json.loads(r[r.rindex("{"):r.rindex("}")+1])
ln=f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true,aresample=192000,alimiter=limit=0.81:level=false:attack=1:release=60,aresample=48000"
subprocess.run(["ffmpeg","-v","error","-y","-i",raw,"-af",ln,"-c:a","pcm_s16le",OUT],check=True); os.remove(raw)
json.dump({"P":P,"END":END,"G":G[G<END].round(3).tolist(),"BT":BT,"K":K},open(D+"timeline.json","w")); print("END",END,"ok")
