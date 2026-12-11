exec(open('scratch-joint-history-oct19-passive-cover.py').read().split('rng=Random')[0])
import json
from math import log
for line in open('scratch-route-inverse-pressure-biclique-climb.txt'):
 src=json.loads(line.split('source=')[1]);m=len(src)//2;H,_,_=trace(src,gates(m));P={(i,j) for i in range(m) for j in range(m,2*m) if src[i]>src[j]}-H
 print(m,'W',len(H),'cover',flow(m,H,P),'mHm',m*sum(1/r for r in range(1,m+1)),flush=True)
