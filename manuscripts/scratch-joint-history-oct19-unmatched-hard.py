exec(open('scratch-joint-history-oct19-stable-sweep.py').read().split("if __name__")[0])
import json

def binsfor(src):
 m=len(src)//2;word=gray_edges(m);ms=[matching(src,word,m,k) for k in range(2*m+1)];out,_=numeric(src,word)
 bins=[[0]*m.bit_length() for _ in (0,1)]
 for k in range(2*m):
  d=out.index(k);side=k>=m
  # Compare endpoint coordinate on final marker's physical side.
  for t in ms[k]^ms[k+1]:
   i,j=word[t];v=j if side else i
   z=(v-d)%m;level=(z&-z).bit_length()-1 if z else m.bit_length()-1
   bins[side][level]+=1
 return bins
for line in open('scratch-route-inverse-pressure-biclique-climb.txt'):
 src=json.loads(line.split('source=')[1]);m=len(src)//2
 print(m,binsfor(src),flush=True)
