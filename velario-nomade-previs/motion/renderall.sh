cd /tmp/claude-0/s/242261611449/scratchpad/bottle
export PCT=75
blender -b -noaudio -P bottle.py -- xray R_xray 1 12 24 > log_xray.txt 2>&1
blender -b -noaudio -P bottle.py -- hero R_hero 1 16 160 > log_hero.txt 2>&1
blender -b -noaudio -P bottle.py -- macro R_macro 1 7 256 > log_macro.txt 2>&1
blender -b -noaudio -P bottle.py -- ec R_ec 1 48 160 > log_ec.txt 2>&1
echo ALLDONE
