import subprocess, sys, os
src=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","reel-src")+"/"; out=sys.argv[1]; os.makedirs(out,exist_ok=True)
# (film_start, film_end, clip, src_in, grade)  grade: warm|cold|none
E=[
(0.00,1.20,"r5_moneyrain.mp4",0.2,"warm"),
(1.20,2.60,"Camera_rushing_down_empty_aisle_f57811ca.mp4",0.0,"warm"),
(2.60,4.59,"Model_beside_perfume_billboard_M…_7c589bb9_1080p.mp4",0.6,"warm"),
(4.59,5.89,"Woman_walking_down_red_carpet_54926ffd.mp4",0.6,"none"),
(5.89,7.19,"r3_queue.mp4",0.5,"warm"),
(7.19,8.49,"r3_rope.mp4",0.4,"warm"),
(8.49,9.79,"r5_moneyrain.mp4",1.5,"warm"),
(9.79,11.09,"Fragrance_oil_dissolving_in_alcohol_b2256ff3.mp4",1.3,"warm"),
(11.09,13.04,"Alcohol_pouring_into_glass_cylinder_0e6c35d0.mp4",0.4,"cold"),
(13.04,14.34,"Industrial_perfume_bottling_line…_15b7dcf1.mp4",0.8,"warm"),
(14.34,15.64,"Man_resting_wrist_on_desk_02d99e96_1080p.mp4",0.1,"warm"),
(15.64,16.90,"Camera_rushing_down_empty_aisle_f57811ca.mp4",1.6,"warm"),
(16.90,17.60,"black",0,"none"),
(17.60,19.00,"Oil_drop_hitting_liquid_pool_46e05c2a.mp4",0.0,"warm"),
(19.00,20.90,"Pouring_oil_into_perfume_bottle_4a76e189.mp4",1.0,"warm"),
(20.90,22.45,"Oil_drop_sinking_in_liquid_a7dbdac8.mp4",0.4,"warm"),
(22.45,24.05,"Hand_squeezing_crimping_tool_f5adb2f1.mp4",0.2,"warm"),
(24.05,25.80,"Man_resting_wrist_on_desk_02d99e96_1080p.mp4",1.2,"warm"),
(25.80,26.90,"rcpt_v_wrist.mp4",0.5,"warm"),
(26.90,27.99,"rcpt_test_brass.mp4",1.2,"warm"),
(27.99,29.29,"Woman_walking_down_red_carpet_54926ffd.mp4",1.6,"none"),
(29.29,30.59,"r3_rope.mp4",1.6,"warm"),
(30.59,37.34,"TRIO",0,"none"),
(37.34,39.69,"rc2_burn.mp4",0.6,"warm"),
(39.69,45.00,"END",0,"none"),
]
G={"warm":"eq=contrast=1.06:saturation=0.92:gamma=0.97,colorbalance=rs=0.02:bs=-0.03:rh=0.02:bh=-0.02",
   "cold":"eq=contrast=1.08:saturation=0.85,colorbalance=bs=0.06:rs=-0.04:bm=0.04","none":"eq=contrast=1.05"}
lst=[]
for k,(a,b,clip,si,g) in enumerate(E):
    n=round(b*30)-round(a*30); f=f"{out}/s{k:02d}.mp4"; lst.append(f)
    vf=f"scale=1080:1920:flags=lanczos,setsar=1,fps=30,{G[g]},noise=alls=5:allf=t,format=yuv420p"
    if clip in("black","TRIO","END"):
        cmd=["ffmpeg","-v","error","-y","-f","lavfi","-i","color=c=0x050505:s=1080x1920:r=30","-frames:v",str(n)]
    else:
        cmd=["ffmpeg","-v","error","-y","-ss",str(si),"-i",src+clip,"-an","-vf",vf,"-frames:v",str(n)]
    cmd+=["-c:v","libx264","-crf","14","-preset","fast","-pix_fmt","yuv420p",f]
    subprocess.run(cmd,check=True)
    got=int(subprocess.run(["ffprobe","-v","error","-count_frames","-select_streams","v","-show_entries","stream=nb_read_frames","-of","csv=p=0",f],capture_output=True,text=True).stdout)
    if got!=n: print("SHORT",k,clip,got,n)
open(f"{out}/list.txt","w").write("".join(f"file '{x}'\n" for x in lst))
subprocess.run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i",f"{out}/list.txt","-c","copy",f"{out}/picture.mp4"],check=True)
print(subprocess.run(["ffprobe","-v","error","-count_frames","-show_entries","stream=nb_read_frames","-of","csv=p=0",f"{out}/picture.mp4"],capture_output=True,text=True).stdout)
