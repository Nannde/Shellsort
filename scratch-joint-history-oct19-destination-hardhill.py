from importlib.machinery import SourceFileLoader
M = SourceFileLoader('destination_probe', 'scratch-joint-history-oct19-destination-level.py').load_module()
price, gray_edges, Random = M.price, M.gray_edges, M.Random
import json
rng=Random(191926)
for m in (32,64,128):
 word=gray_edges(m)
 sources=[json.loads(line.split('source=')[1]) for line in open('scratch-route-inverse-pressure-biclique-climb.txt')]
 a=next(x for x in sources if len(x)==2*m);now=price(a,word,m,0);best=now[0];bp=a[:]
 for t in range(30000):
  i,j=rng.sample(range(2*m),2);a[i],a[j]=a[j],a[i];b=price(a,word,m,0)
  if b[0]>=now[0] or rng.random()<.002:now=b
  else:a[i],a[j]=a[j],a[i]
  if now[0]>best:best=now[0];bp=a[:]
 print(m,best,price(bp,word,m,0),bp,flush=True)
