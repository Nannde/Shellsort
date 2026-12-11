exec(open('scratch-joint-history-oct19-stable-sweep.py').read().split("if __name__")[0])
import json,math

def diagnose(src,C):
 m=len(src)//2;word=gray_edges(m);ms=[matching(src,word,m,k) for k in range(m+1)];out,_=numeric(src,word);cols=[]
 for i,j in word:
  c=(j-m-i)%m
  if c not in cols:cols.append(c)
 rr={c:t for t,c in enumerate(cols)};U=set(range(m));Fs=[]
 for k,M in enumerate(ms):
  Q=[min((rr[(j-u)%m] for u in U),default=m) for j in range(m)];H=0
  for t in M:
   i,j=word[t];j-=m;P=rr[(j-i)%m];q=Q[j];assert P<q
   H+=math.log(q-P)
  Fs.append(H-C*sum(math.log(q+1) for q in Q))
  if k<m:U.remove(out.index(k))
 return max((len(ms[k]^ms[k+1])+Fs[k+1]-Fs[k],k) for k in range(m))
for line in open('scratch-route-inverse-pressure-biclique-climb.txt'):
 src=json.loads(line.split('source=')[1]);print(len(src)//2,[(C,diagnose(src,C)) for C in (.5,1,2,4)],flush=True)
