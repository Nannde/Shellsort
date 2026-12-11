exec(open('scratch-joint-history-oct19-stable-sweep.py').read().split("if __name__")[0])
import json,math

def diagnose(src):
 m=len(src)//2;word=gray_edges(m);ms=[matching(src,word,m,k) for k in range(m+1)];out,_=numeric(src,word)
 cols=[]
 for i,j in word:
  c=(j-m-i)%m
  if c not in cols:cols.append(c)
 rr={c:t for t,c in enumerate(cols)}
 U=set(range(m));Fs=[]
 for k,M in enumerate(ms):
  Q=[min((rr[(j-u)%m] for u in U),default=m) for j in range(m)]
  H=[0.,0.,0.]
  for t in M:
   i,j=word[t];j-=m;P=rr[(j-i)%m];q=Q[j]
   assert P<q
   H[0]+=math.log(q-P)
   H[1]+=(P^q).bit_length()
   H[2]+=math.log((q+1)/(P+1))
  Fs.append(H)
  if k<m:U.remove(out.index(k))
 worst=[(0,None) for _ in range(3)]
 for k in range(m):
  cost=len(ms[k]^ms[k+1])
  for v in range(3):
   residual=cost+Fs[k+1][v]-Fs[k][v]
   if residual>worst[v][0]:worst[v]=residual,(k,cost,Fs[k][v],Fs[k+1][v])
 return worst
for line in open('scratch-route-inverse-pressure-biclique-climb.txt'):
 src=json.loads(line.split('source=')[1]);print(len(src)//2,diagnose(src),flush=True)
