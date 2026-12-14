# Beat-cut picture track for the v3 reel. Grid: 92.3 BPM, beat 0.65s, film 0 = downbeat.
import subprocess, sys, os, json
here=os.path.dirname(os.path.abspath(__file__)); R=os.path.join(here,"..","reel-src")+"/"
out=sys.argv[1]; os.makedirs(out,exist_ok=True)
C={"MONEY":"r5_moneyrain.mp4","AISLE":"Camera_rushing_down_empty_aisle_f57811ca.mp4",
"BILL":"Model_beside_perfume_billboard_M…_7c589bb9_1080p.mp4","CARPET":"Woman_walking_down_red_carpet_54926ffd.mp4",
"QUEUE":"r3_queue.mp4","ROPE":"r3_rope.mp4","DISS":"Fragrance_oil_dissolving_in_alcohol_b2256ff3.mp4",
"ALC":"Alcohol_pouring_into_glass_cylinder_0e6c35d0.mp4","BOTL":"Industrial_perfume_bottling_line…_15b7dcf1.mp4",
"WRIST":"Man_resting_wrist_on_desk_02d99e96_1080p.mp4","CROWN":"Oil_drop_hitting_liquid_pool_46e05c2a.mp4",
"POUR":"Pouring_oil_into_perfume_bottle_4a76e189.mp4","SINK":"Oil_drop_sinking_in_liquid_a7dbdac8.mp4",
"CRIMP":"Hand_squeezing_crimping_tool_f5adb2f1.mp4","FLAG":"rcpt_v_wrist.mp4","BRASS":"rcpt_test_brass.mp4",
"BURN":"rc2_burn.mp4","AUR":"hero/v_aurus.mp4","AZU":"hero/v_azur.mp4","IMA":"hero/v_imagine.mp4",
"NOM":"hero/v_nomade.mp4","ROU":"hero/v_rougeon.mp4"}
h=0.325
# (start, clip, in, speed, grade, flags)   end = next start. flags: w = whip-in blur
E=[
(0.000,"MONEY",0.3,1.5,"warm",""),(0.325,"MONEY",1.5,1.5,"warm",""),(0.650,"AISLE",0.4,2.0,"warm","w"),
(1.300,"ALC",0.3,1.0,"cold","w"),(1.950,"ALC",1.6,1.3,"cold",""),
(2.600,"BILL",0.2,1.0,"warm","w"),(3.250,"BILL",1.4,1.2,"warm",""),
(3.900,"AISLE",1.4,2.0,"warm","w"),(4.225,"MONEY",2.1,1.5,"warm",""),(4.550,"BILL",2.2,1.0,"warm",""),
(5.200,"CARPET",0.4,1.0,"none","w"),(5.850,"CARPET",1.5,1.2,"none",""),
(6.500,"QUEUE",0.3,1.5,"warm","w"),(6.825,"MONEY",0.9,1.5,"warm",""),(7.150,"QUEUE",1.7,1.2,"warm",""),
(7.800,"ROPE",0.3,1.0,"warm","w"),(8.450,"ROPE",1.4,1.2,"warm",""),
(9.100,"MONEY",0.0,2.0,"warm","w"),(9.425,"CARPET",2.2,1.0,"none",""),(9.750,"MONEY",1.9,1.5,"warm",""),
(10.400,"DISS",0.4,1.0,"warm","w"),(11.050,"BOTL",0.6,1.3,"warm",""),
# strobe into the drop: shots shrink 0.4 > 1 frame
(11.700,"SINK",1.4,1.0,"warm",""),(12.100,"BILL",0.9,1.0,"warm",""),(12.400,"CARPET",1.0,1.0,"none",""),
(12.600,"QUEUE",1.0,1.0,"warm",""),(12.733,"MONEY",1.2,1.0,"warm",""),(12.833,"ROPE",1.0,1.0,"warm",""),
(12.900,"BILL",1.8,1.0,"warm",""),(12.950,"AISLE",2.0,1.0,"warm",""),(12.967,"BLACK",0,1,"none",""),
# DROP
(13.000,"CROWN",0.0,1.0,"warm",""),(13.650,"POUR",0.6,1.2,"warm","w"),
(14.300,"SINK",0.3,1.0,"warm","w"),(14.950,"POUR",1.8,1.0,"warm",""),
(15.600,"CRIMP",0.2,1.2,"warm","w"),(16.250,"ROU",0.8,1.3,"hero",""),
(16.900,"WRIST",0.3,1.2,"warm","w"),(17.550,"WRIST",1.6,1.2,"warm",""),
(18.200,"FLAG",0.4,1.2,"warm","w"),(18.850,"BRASS",1.0,1.2,"warm",""),
(19.500,"AUR",0.4,1.5,"hero","w"),(19.825,"AZU",0.4,1.5,"hero",""),(20.150,"IMA",0.4,1.5,"hero",""),(20.475,"NOM",0.4,1.5,"hero",""),
(20.800,"ROU",0.2,1.2,"hero","w"),(21.450,"AZU",1.3,1.2,"hero","w"),(22.100,"IMA",1.4,1.2,"hero","w"),(22.750,"NOM",1.4,1.2,"hero","w"),
(23.400,"AUR",1.4,1.2,"hero","w"),(24.050,"ROU",1.6,1.2,"hero",""),
(24.700,"BURN",0.4,1.0,"warm","w"),(25.350,"BURN",1.3,1.0,"warm",""),(26.000,"BURN",2.1,1.0,"warm",""),(26.650,"BILL",0.7,1.5,"warm","w"),(26.975,"MONEY",2.3,1.0,"warm",""),
(27.300,"AUR",2.0,1.5,"hero","w"),(27.625,"AZU",2.1,1.5,"hero",""),(27.950,"IMA",2.1,1.5,"hero",""),(28.275,"NOM",2.1,1.5,"hero",""),
(28.600,"ROU",0.0,0.75,"hero","w"),
]
END=32.5
G={"warm":"eq=contrast=1.08:saturation=0.95:gamma=0.97,colorbalance=rs=0.02:bs=-0.03:rh=0.02:bh=-0.02",
   "cold":"eq=contrast=1.10:saturation=0.85,colorbalance=bs=0.06:rs=-0.04:bm=0.04",
   "none":"eq=contrast=1.08","hero":"eq=contrast=1.04:saturation=1.03"}
lst=[];cuts=[]
for k,(a,clip,si,sp,g,fl) in enumerate(E):
    b=E[k+1][0] if k+1<len(E) else END
    n=round(b*30)-round(a*30); f=f"{out}/s{k:02d}.mp4"; lst.append(f); cuts.append([round(a,3),clip,fl])
    if clip=="BLACK":
        cmd=["ffmpeg","-v","error","-y","-f","lavfi","-i","color=c=0x050505:s=1080x1920:r=30","-frames:v",str(n)]
    else:
        need=si+n/30*sp
        if need>3.0: print("OVERRUN",k,clip,round(need,2))
        vf=f"setpts=PTS/{sp},scale=1080:1920:flags=lanczos,setsar=1,fps=30,{G[g]}"
        if "w" in fl: vf+=",dblur=angle=0:radius=70:enable='eq(n\\,0)',dblur=angle=0:radius=35:enable='eq(n\\,1)',dblur=angle=0:radius=12:enable='eq(n\\,2)'"
        vf+=",noise=alls=5:allf=t,format=yuv420p"
        cmd=["ffmpeg","-v","error","-y","-ss",str(si),"-i",R+C[clip],"-an","-vf",vf,"-frames:v",str(n)]
    cmd+=["-c:v","libx264","-crf","16","-preset","fast","-pix_fmt","yuv420p",f]
    subprocess.run(cmd,check=True)
    got=int(subprocess.run(["ffprobe","-v","error","-count_frames","-select_streams","v","-show_entries","stream=nb_read_frames","-of","csv=p=0",f],capture_output=True,text=True).stdout)
    if got!=n: print("SHORT",k,clip,got,n)
open(f"{out}/list.txt","w").write("".join(f"file '{x}'\n" for x in lst))
subprocess.run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i",f"{out}/list.txt","-c","copy",f"{out}/picture.mp4"],check=True)
json.dump(cuts,open(f"{out}/cuts.json","w"))
print("frames",subprocess.run(["ffprobe","-v","error","-count_frames","-show_entries","stream=nb_read_frames","-of","csv=p=0",f"{out}/picture.mp4"],capture_output=True,text=True).stdout.strip(),"shots",len(E))
