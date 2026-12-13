import subprocess, sys, json
src, out, segs = sys.argv[1], sys.argv[2], json.loads(sys.argv[3])
vf, af = [], []
for i,(a,b) in enumerate(segs):
    d=b-a
    vf.append(f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS[v{i}]")
    af.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.012,afade=t=out:st={d-0.012:.3f}:d=0.012[a{i}]")
n=len(segs)
fc=";".join(vf+af)+";"+"".join(f"[v{i}][a{i}]" for i in range(n))+f"concat=n={n}:v=1:a=1[v][a0]"
# pass 1 loudness
tmp=out+".tmp.mp4"
subprocess.run(["ffmpeg","-y","-v","error","-i",src,"-filter_complex",fc,"-map","[v]","-map","[a0]","-c:v","libx264","-crf","18","-preset","medium","-pix_fmt","yuv420p","-c:a","pcm_s16le","-f","mov",tmp],check=True)
r=subprocess.run(["ffmpeg","-hide_banner","-i",tmp,"-af","loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json","-f","null","-"],capture_output=True,text=True).stderr
j=json.loads(r[r.rindex("{"):r.rindex("}")+1])
ln=f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true,aresample=192000,alimiter=limit=0.81:level=false:attack=1:release=60,aresample=48000"
subprocess.run(["ffmpeg","-y","-v","error","-i",tmp,"-c:v","copy","-af",ln,"-c:a","aac","-b:a","256k","-movflags","+faststart",out],check=True)
import os; os.remove(tmp)
