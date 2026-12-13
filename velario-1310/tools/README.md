# Rebuild the reel picture track

`film-hf/assets/reel_picture.mp4` (170 MB) is not in git: it's over GitHub's 100 MB file limit. Rebuild it from `reel-src/`:

    python3 velario-1310/tools/conform.py /tmp/conform && cp /tmp/conform/picture.mp4 velario-1310/film-hf/assets/reel_picture.mp4

- conform.py: the EDL, grades and grain
- cut.py: bottle cutouts
- cutdown.py: the 30s and 15s cutdowns, with loudness
