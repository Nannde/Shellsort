exec(open('scratch-joint-history-oct19-stable-sweep.py').read().split("if __name__")[0])
import json

def cluster(m,U):
 J=m.bit_length()-1
 if not U:return m*(J+1)
 return sum(next(t for t in range(J+1) if any((v-u)%(m>>t)==0 for u in U)) for v in range(m))
def diagnose(src):
 m=len(src)//2;word=gray_edges(m);ms=[matching(src,word,m,k) for k in range(m+1)];out,_=numeric(src,word);U=set(range(m));p=cluster(m,U);maxratio=(0,None);rows=[]
 for k in range(m):
  U.remove(out.index(k));q=cluster(m,U);cost=len(ms[k]^ms[k+1]);gain=q-p;p=q
  rows.append((cost,gain))
  if cost/gain>maxratio[0]:maxratio=cost/gain,(k,cost,gain)
 return maxratio,rows
for line in open('scratch-route-inverse-pressure-biclique-climb.txt'):
 src=json.loads(line.split('source=')[1]);print(len(src)//2,diagnose(src)[0],flush=True)
rng=Random(19)
for m in (8,16,32):
 best=(0,None)
 for _ in range(1000):
  src=rng.sample(range(2*m),2*m);r,_=diagnose(src)
  if r[0]>best[0]:best=r[0],(r[1],src)
 print('random',m,best,flush=True)
