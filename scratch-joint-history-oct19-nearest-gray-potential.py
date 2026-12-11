exec(open('scratch-joint-history-oct19-stable-sweep.py').read().split("if __name__")[0])
import json, math

def diagnose(src,active_only):
 m=len(src)//2;word=gray_edges(m);ms=[matching(src,word,m,k) for k in range(m+1)];out,_=numeric(src,word)
 cols=[]
 for i,j in word:
  c=(j-m-i)%m
  if c not in cols:cols.append(c)
 ranks={c:t+1 for t,c in enumerate(cols)}
 U=set(range(m));p=0;worst=(0,None)
 for k in range(m):
  U.remove(out.index(k))
  sinks=[j for j in range(m) if not active_only or src[m+j]<k+1]
  q=sum(math.log(min((ranks[(j-u)%m] for u in U),default=m+1)) for j in sinks)
  cost=len(ms[k]^ms[k+1]);gain=q-p;p=q
  ratio=cost/(1+gain)
  if ratio>worst[0]:worst=ratio,(k,cost,gain)
 return worst
for line in open('scratch-route-inverse-pressure-biclique-climb.txt'):
 src=json.loads(line.split('source=')[1]);print(len(src)//2,diagnose(src,True),diagnose(src,False),flush=True)
