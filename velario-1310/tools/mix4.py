# v4 rollercoaster score + VO mix. Music: The Prime Asset re-arranged (downbeats every 2.6s, src drop 41.02).
import numpy as np, subprocess, sys, json
from scipy.signal import butter, sosfilt
SR=48000; END=42.35
song, vo_path, out = sys.argv[1], sys.argv[2], sys.argv[3]
def load(f, ch=2):
    raw=subprocess.run(["ffmpeg","-v","error","-i",f,"-ac",str(ch),"-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout
    return np.frombuffer(raw,np.float32).reshape(-1,ch).astype(np.float64)
S=load(song); V=load(vo_path,1)[:,0]
N=int(END*SR); M=np.zeros((N,2)); VO=np.zeros(N); FX=np.zeros(N); rng=np.random.default_rng(11)
def src(a,b): return S[int(a*SR):int(b*SR)].copy()
def fade(x,fi=0.008,fo=0.008):
    x=x.copy(); i=int(fi*SR); o=int(fo*SR)
    if i: x[:i]*=np.linspace(0,1,i)[:,None]
    if o: x[-o:]*=np.linspace(1,0,o)[:,None]
    return x
def place(t,x):
    i=int(round(t*SR)); j=min(N,i+len(x)); M[i:j]+=x[:j-i]
def tapestop(a,dur_out):
    L=int(dur_out*SR); r=np.linspace(1,0,L)**1.4; pos=np.cumsum(r)/SR
    seg=src(a,a+pos[-1]+0.05); idx=pos*SR
    return np.stack([np.interp(idx,np.arange(len(seg)),seg[:,c]) for c in (0,1)],1)*np.linspace(1,0.2,L)[:,None]
def lp(x,f): return sosfilt(butter(2,f,fs=SR,output="sos"),x,axis=0)
# arrangement
place(0.00, fade(src(17.62,30.62)))                       # fast hook
place(13.00, tapestop(30.62,0.35))                         # stop-down 1
place(15.05, fade(src(39.07,41.02),fi=0.4))               # breakdown into drop
place(17.00, fade(src(41.02,49.47)))                       # drop 1
half=src(49.47,52.07); idx=np.arange(int(len(half)*2))/2   # slowed half-speed dip
slow=np.stack([np.interp(idx,np.arange(len(half)),half[:,c]) for c in (0,1)],1)[:int(5.2*SR)]
L=len(slow); out_=np.zeros_like(slow); seg=L//26
for k in range(26):
    s=k*seg; e=L if k==25 else s+seg
    f=450 if k<20 else 450*(2**((k-19)*0.9))
    out_[s:e]=lp(slow[s:e],min(f,16000))
place(25.45, fade(out_*0.9,fi=0.05))
place(30.65, fade(src(41.02,44.92)))                       # drop 2
place(34.55, tapestop(44.92,0.30))                         # stop-down 2
tail=fade(src(51.42,56.62)); fo=int(0.75*SR); tail[-fo:]*=np.linspace(1,0,fo)[:,None]**2
place(37.15, tail)                                         # final
# VO lines (take start, take end, offset)
LINES=[(0.10,13.15,0.0),(13.12,14.30,0.0),(14.74,16.45,0.27),(16.80,25.30,0.20),(25.40,29.75,0.30),
       (29.98,33.50,0.70),(33.84,35.86,0.85),(36.26,40.70,1.0)]
for a,b,off in LINES:
    x=V[int(a*SR):int(b*SR)].copy(); f=int(0.01*SR); x[:f]*=np.linspace(0,1,f); x[-f:]*=np.linspace(1,0,f)
    i=int((a+off)*SR); j=min(N,i+len(x)); VO[i:j]+=x[:j-i]
# VO warmth: gentle low shelf via blend of lowpassed copy, light presence
VO=VO+0.25*sosfilt(butter(2,220,fs=SR,output="sos"),VO)
# sidechain duck music under VO (deep, not loud)
env=np.abs(VO); w=int(0.03*SR); env=np.convolve(env,np.ones(w)/w,"same")
duck=1/(1+ (env/0.01)**1.2*0.9); duck=np.convolve(duck,np.ones(int(0.12*SR))/int(0.12*SR),"same")
duck=np.clip(duck,0.38,1.0)
M*= (0.55*duck)[:,None]
# subtle FX: soft sub at drops, riser in stop-down 1, reverse swell for rewind, shutter clicks on freezes
def sub(d=1.4):
    t=np.arange(int(d*SR))/SR; f=48*np.exp(-t*1.0)+30; return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*2.4)
def put(t,x,g): i=int(t*SR); j=min(N,i+len(x)); FX[i:j]+=g*x[:j-i]
def click():
    t=np.arange(int(0.04*SR))/SR; return sosfilt(butter(2,[1500,6000],btype="band",fs=SR,output="sos"),rng.standard_normal(len(t)))*np.exp(-t*120)
def riser(d):
    L=int(d*SR); t=np.arange(L)/SR; tone=np.sin(2*np.pi*np.cumsum(70*2**(t/d*1.5))/SR)
    n=sosfilt(butter(2,[400,3000],btype="band",fs=SR,output="sos"),rng.standard_normal(L))*0.3
    return (tone*0.6+n)*(t/d)**2.5
for t,g in [(17.0,0.35),(30.65,0.28),(37.15,0.30)]: put(t,sub(),g)
put(15.05,riser(1.95),0.10)
for t in [4.55,13.0,35.85]: put(t,click(),0.25)
put(32.6,riser(0.33)[::-1],0.10)
mix=M+VO[:,None]*1.0+FX[:,None]
raw=out+".raw.wav"
subprocess.run(["ffmpeg","-v","error","-y","-f","f64le","-ar",str(SR),"-ac","2","-i","-","-c:a","pcm_s24le",raw],input=mix.tobytes(),check=True)
r=subprocess.run(["ffmpeg","-hide_banner","-i",raw,"-af","loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json","-f","null","-"],capture_output=True,text=True).stderr
j=json.loads(r[r.rindex("{"):r.rindex("}")+1])
ln=f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true,aresample=192000,alimiter=limit=0.81:level=false:attack=1:release=60,aresample=48000"
subprocess.run(["ffmpeg","-v","error","-y","-i",raw,"-af",ln,"-c:a","pcm_s16le",out],check=True)
import os; os.remove(raw)
