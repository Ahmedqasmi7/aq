# v8 VO chunks from take B (ElevenLabs eleven_v4, Markmont). Edges sit in measured silences (-40dB, 0.12s).
# pk = the punch word's time in the take, pw = hit weight (0 none, 1 light, 2 hit, 3 big).
import json
C=[(0.00,1.79,0.80,3,"Sixteen thirty-five."),(2.14,4.31,3.68,1,"For three bottles of designer perfume."),
(4.74,5.34,4.80,1,"Most of it?"),(5.56,6.17,5.68,2,"Alcohol."),(6.53,7.07,6.56,1,"The rest?"),
(7.36,8.07,7.52,2,"A billboard."),(8.20,8.99,8.40,2,"A red carpet."),(9.18,10.35,9.44,2,"A famous face."),
(10.66,11.97,11.56,1,"You're not paying for the scent..."),(12.26,13.44,13.16,3,"you're paying for the name."),
(13.87,16.89,16.60,2,"We're the brand the designer houses don't want you to find."),
(17.23,18.98,17.36,2,"Thirty-five percent perfume oil."),(19.19,20.32,19.36,2,"Extrait de Parfum."),
(20.57,22.24,20.76,2,"Ten-plus hours on skin."),(22.43,24.56,24.32,1,"Inspired by the scents you already love,"),
(24.66,26.04,25.04,2,"at a sixth of the cost."),(26.20,27.60,26.453,3,"Velario Fragrances."),
(27.83,30.12,29.84,2,"Designer-inspired extraits that last."),(30.35,30.93,30.56,0,"So..."),
(31.34,33.86,33.52,2,"will you still spend your hard-earned money on a name?")]
K=1.1   # take B played at 1.1x (atempo, pitch kept): all times scale by 1/K
json.dump([{"a":round(a/K,3),"b":round(b/K,3),"pk":round(pk/K,3),"pw":pw,"txt":t} for a,b,pk,pw,t in C],open("/tmp/claude-0/s/698467489436/scratchpad/v8/chunks.json","w"),indent=0)
print(len(C))
