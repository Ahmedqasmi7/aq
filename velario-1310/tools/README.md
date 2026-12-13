# Rebuild the reel picture track

`film-hf/assets/reel_picture.mp4` (170 MB) is not in git: it's over GitHub's 100 MB file limit. Rebuild it from `reel-src/`:

    python3 velario-1310/tools/conform.py /tmp/conform && cp /tmp/conform/picture.mp4 velario-1310/film-hf/assets/reel_picture.mp4

v3 (beat cut): python3 velario-1310/tools/conform2.py /tmp/c3 && cp /tmp/c3/picture.mp4 velario-1310/film-hf/assets/reel3_picture.mp4, then python3 velario-1310/tools/gen3.py /tmp/c3/cuts.json velario-1310/film-hf/index.html

- conform.py: the EDL, grades and grain
- cut.py: bottle cutouts
- cutdown.py: the 30s and 15s cutdowns, with loudness

## v5 (accelerating cut, 52s)
S=scratch dir
python3 tools/vo5.py                      # VO plan -> $S/v5/vo.json (edit D path inside)
python3 tools/plan5.py                    # music rate curve, beat grid, shot list -> $S/v5/plan.json
python3 tools/conform5.py $S/v5/plan.json $S/c5 && cp $S/c5/picture.mp4 film-hf/assets/reel5_picture.mp4
python3 tools/mix5.py $S/v5/plan.json $S/v5/vo.json reel-src/The_Prime_Asset.mp3 reel-src/vo/v5_markmont_crafted_takeA.mp3 reel-src/vo/pickup_dontwant.mp3 film-hf/assets/audio/reel5_mix.wav
cd film-hf && python3 ../tools/gen5.py $S/c5/shots.json $S/v5/plan.json $S/v5/vo.json index.html
