# v6 picture conform from shots_plan.json -> 1080x1920 30fps picture track.
import json, subprocess, sys, os
plan=json.load(open(sys.argv[1])); out=sys.argv[2]; os.makedirs(out,exist_ok=True)
GR="eq=contrast=1.07:saturation=0.94:gamma=0.97,colorbalance=rs=0.025:bs=-0.03:rm=0.01:bm=-0.015,unsharp=5:5:0.6:5:5:0.0,noise=alls=4:allf=t"
FRZ=",eq=saturation=0.5:contrast=1.15"
def dims(p):
    r=subprocess.run(["ffprobe","-v","error","-select_streams","v","-show_entries","stream=width,height","-of","csv=p=0",p],capture_output=True,text=True).stdout.strip().split(",")
    return int(r[0]),int(r[1])
pos={}; shots=[]
for k,(t0,t1,p,i,sp,x,mode) in enumerate(plan["S"]):
    n=round(t1*30)-round(t0*30); f=f"{out}/s{k:03d}.mp4"
    if p=="BLACK":
        cmd=["ffmpeg","-v","error","-y","-f","lavfi","-i","color=c=0x030303:s=1080x1920:r=30","-frames:v",str(n)]
    else:
        w,h=dims(p)
        if mode=="crop": fr="crop=iw/1.45:ih/1.45:(iw-ow)/2:ih-oh,"
        elif w/h>0.6: cw=f"ih*9/16"; fr=f"crop={cw}:ih:(iw-{cw})*{x}:0,"
        else: fr=""
        base=fr+"scale=1080:1920:flags=lanczos,setsar=1"
        if mode=="freeze":
            src=pos.get(p,0.5); cmd=["ffmpeg","-v","error","-y","-ss",f"{max(src-0.05,0):.3f}","-i",p,"-an","-vf",f"trim=end_frame=1,{base},fps=30,tpad=stop_mode=clone:stop_duration={n/30+0.3},{GR}{FRZ}","-frames:v",str(n)]
        else:
            src=pos.get(p,0.0) if i is None else i; use=n/30*sp
            if mode=="slow": vf=f"setpts=PTS/{sp},scale=540:960:force_original_aspect_ratio=increase,crop=540:960,minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1,{base}" if fr=="" else f"{fr}scale=540:960,setsar=1,setpts=PTS/{sp},minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1,scale=1080:1920:flags=lanczos"
            else: vf=f"setpts=PTS/{sp},{base},fps=30"
            cmd=["ffmpeg","-v","error","-y","-ss",f"{src:.3f}","-t",f"{use+0.4:.3f}","-i",p,"-an","-vf",vf+","+GR,"-frames:v",str(n)]
            pos[p]=src+use
    cmd+=["-r","30","-c:v","libx264","-crf","16","-preset","fast","-pix_fmt","yuv420p",f]
    subprocess.run(cmd,check=True)
    got=int(subprocess.run(["ffprobe","-v","error","-count_frames","-select_streams","v","-show_entries","stream=nb_read_frames","-of","csv=p=0",f],capture_output=True,text=True).stdout)
    if got!=n: print("SHORT",k,p.split("/")[-1],got,n)
    shots.append({"t":t0,"end":t1,"src":p.split("/")[-1],"mode":mode,"file":f})
open(f"{out}/list.txt","w").write("".join(f"file '{s['file']}'\n" for s in shots))
subprocess.run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i",f"{out}/list.txt","-c","copy",f"{out}/picture.mp4"],check=True)
json.dump(shots,open(f"{out}/shots.json","w"))
print("frames",subprocess.run(["ffprobe","-v","error","-count_frames","-show_entries","stream=nb_read_frames","-of","csv=p=0",f"{out}/picture.mp4"],capture_output=True,text=True).stdout.strip(),"shots",len(shots))
