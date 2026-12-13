# Rebuild the reel picture track

`film-hf/assets/reel_picture.mp4` (170 MB) is not in git: it's over GitHub's 100 MB file limit. Rebuild it from `reel-src/`:

    python3 velario-1310/tools/conform.py /tmp/conform && cp /tmp/conform/picture.mp4 velario-1310/film-hf/assets/reel_picture.mp4

v3 (beat cut): python3 velario-1310/tools/conform2.py /tmp/c3 && cp /tmp/c3/picture.mp4 velario-1310/film-hf/assets/reel3_picture.mp4, then python3 velario-1310/tools/gen3.py /tmp/c3/cuts.json velario-1310/film-hf/index.html

- conform.py: the EDL, grades and grain
- cut.py: bottle cutouts
- cutdown.py: the 30s and 15s cutdowns, with loudness
