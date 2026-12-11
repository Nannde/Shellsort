exec(open('scratch-route-actual-positive-gray-unit-mixed-probe.py').read().split('rng=Random')[0])
rng=Random(291018)
for m in [4,8,16,32,64]:
 es=gates(m);a=list(range(2*m));best=(0,0);bestv=None
 for restart in range(8):
  rng.shuffle(a);now=run(a,es)
  for step in range(6000):
   i,j=rng.sample(range(2*m),2);a[i],a[j]=a[j],a[i]
   val=run(a,es)
   if val[1]>=now[1] or rng.random()<.003:now=val
   else:a[i],a[j]=a[j],a[i]
   if now[1]>best[1]:best=now;bestv=a[:]
 print(dict(m=m,maxunit=best[0],maxmoves=best[1],threepow=3**(m.bit_length()-1),ratio=best[1]/m,source=bestv),flush=True)
