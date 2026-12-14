# v6: VO chunks from take A, each chunk's punch word snapped onto the accelerating beat grid (VO edited to the music).
import json, numpy as np
D="/tmp/claude-0/s/698467489436/scratchpad/v6/"; import os; os.makedirs(D,exist_ok=True)
SIL=[(0,0.08),(2.110,2.945),(5.580,6.230),(7.220,7.880),(9.496,10.183),(11.415,11.811),(12.554,13.097),(13.569,14.115),(14.790,15.221),
(16.010,16.451),(17.482,18.009),(18.766,19.146),(20.439,20.945),(22.290,22.985),(23.369,23.886),(24.359,25.371),(26.100,26.599),
(29.734,30.040),(31.797,32.082),(33.154,33.446),(35.074,35.364),(37.680,37.923),(39.243,39.544),(40.172,40.427),(41.324,41.769),
(42.440,42.849),(43.277,43.778),(45.128,45.525),(46.207,46.512),(48.133,48.35)]
# text, punch-word offset from chunk speech start (sec, from word timings), punch strength (2=hit, 1=accent, 0=none)
TX=[("Sixteen thirty-five.",0.0,2),("That's what three bottles of designer perfume cost.",2.0,1),("Now ask yourself...",0.0,0),
("what did you actually pay for?",1.2,1),("Most of what's inside...",0.0,0),("is alcohol.",0.16,2),("The rest?",0.1,1),
("A billboard.",0.1,2),("A red carpet.",0.2,2),("A famous face.",0.2,2),("And a name...",0.3,1),("you were taught to want.",0.9,2),
("So who chose that bottle?",0.95,1),("You...",0.0,2),("or them?",0.15,2),("Velario.",0.05,3),
("The perfume brand the designer houses don't want you to find.",2.75,2),("Thirty-five percent perfume oil.",1.3,2),
("Extrait de Parfum.",0.4,2),("Ten-plus hours on skin.",1.1,2),("Inspired by the scents you already love.",1.7,1),
("At a sixth of the cost.",0.25,2),("Any three.",0.15,2),("One twenty-nine.",0.2,3),("Now you know.",0.25,1),
("So...",0.0,1),("what will you pay for next?",0.9,3),("Velario.",0.05,3),("Wear velario dot com.",0.0,0)]
ch=[]
for i in range(len(SIL)-1):
    a=SIL[i][1]; b=SIL[i+1][0]
    ch.append({"a":round(max(SIL[i][0],a-0.06),3),"b":round(min(SIL[i+1][1],b+0.14),3),"sp":round(a,3),"txt":TX[i][0],"po":TX[i][1],"pw":TX[i][2]})
assert len(ch)==len(TX),(len(ch),len(TX))
json.dump(ch,open(D+"chunks.json","w"),indent=0)
for i,c in enumerate(ch): print(i,c["a"],c["b"],round(c["b"]-c["a"],2),c["pw"],c["txt"])
