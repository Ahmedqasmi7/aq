"""remap md/full (old timeline) onto 120bpm beat grid, mix audio, encode.
usage: python3 build.py"""
import os, shutil, subprocess
S = '/tmp/claude-0/s/242261611449/scratchpad/'
SRC = S + 'md/full/'; OUT = S + 'md/final/'; os.makedirs(OUT, exist_ok=True)
A = [(1, 1), (7, 7), (13, 13), (16, 17), (17, 19), (36, 37), (39, 40), (53, 54), (54, 55), (77, 79), (85, 85), (91, 91),
     (103, 103), (115, 115), (116, 116), (129, 127), (145, 145), (152, 151), (156, 156), (172, 175), (197, 199), (203, 205),
     (243, 247), (291, 297)]
MAP = {}
for (o0, n0), (o1, n1) in zip(A, A[1:]):
    for n in range(n0, n1):
        MAP[n] = o0 + (n-n0)*(o1-o0)//(n1-n0)
assert sorted(MAP) == list(range(1, 297))
for n, o in MAP.items():
    shutil.copyfile(f'{SRC}{o:03d}.png', f'{OUT}{n:03d}.png')
open(S+'md/remap.txt', 'w').write('\n'.join(f'{n} {o}' for n, o in sorted(MAP.items())))

DUR = 296/24
M = S + 'music/677.mp3'; X = S + 'sfx/'
MSTART = 58.03-4.75  # track's own drop lands on f115 (4.75s)
# sfx: (file, offset into file, place time in film, gain dB)
SFX = [
    (X+'1153.mp3', 64.0, 0.0, -20, 4.6),   # desert ambience bed, act 1 only
    (X+'1491.mp3', 0.0, (17-1)/24-0.28, -9, None),  # whoosh peak on whip f17
    (X+'788.mp3', 0.0, 4.75-2.18, -8, None),        # whoosh-into-impact peak on the drop
    (X+'1461.mp3', 0.0, (199-1)/24-0.16, -12, None),  # wind swoosh as the profile burns to ivory
]
inputs = ['-ss', f'{MSTART:.3f}', '-t', f'{DUR+0.5:.3f}', '-i', M]
filt = [f'[0:a]aresample=48000,atrim=0:{DUR:.4f},afade=t=out:st={DUR-0.30:.3f}:d=0.30[m]']
labels = ['[m]']
for i, (f, off, at, g, ln) in enumerate(SFX, 1):
    inputs += ['-ss', str(off), '-i', f]
    tr = f',atrim=0:{ln},afade=t=in:d=0.4,afade=t=out:st={ln-0.8}:d=0.8' if ln else ''
    filt.append(f'[{i}:a]aresample=48000,aformat=channel_layouts=stereo{tr},volume={g}dB,adelay={int(at*1000)}|{int(at*1000)}[s{i}]')
    labels.append(f'[s{i}]')
filt.append(f"{''.join(labels)}amix=inputs={len(labels)}:normalize=0,atrim=0:{DUR:.4f}[mix]")
subprocess.run(['ffmpeg', '-v', 'error', '-y', *inputs, '-filter_complex', ';'.join(filt), '-map', '[mix]', '-ar', '48000', S+'md/mix_raw.wav'], check=True)
# two-pass loudnorm to -14 LUFS / -1 dBTP
import json
r = subprocess.run(['ffmpeg', '-hide_banner', '-i', S+'md/mix_raw.wav', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
j = json.loads(r[r.rfind('{'):r.rfind('}')+1])
af = (f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:"
      f"measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true,alimiter=limit=0.89:level=false")
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', S+'md/mix_raw.wav', '-af', af, '-ar', '48000', S+'md/mix.wav'], check=True)
os.makedirs(S+'deliver', exist_ok=True)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', '24', '-i', OUT+'%03d.png', '-i', S+'md/mix.wav',
                '-c:v', 'libx264', '-preset', 'slow', '-crf', '20', '-maxrate', '22M', '-bufsize', '44M', '-pix_fmt', 'yuv420p', '-profile:v', 'high', '-movflags', '+faststart',
                '-c:a', 'aac', '-b:a', '320k', '-frames:v', '296', '-t', f'{DUR:.4f}', S+'deliver/Velario-Nomade-Origin-Of-A-Scent-9x16.mp4'], check=True)
print('built')
