def inv_update(states,q,K):
 out=dict(states)
 for val,cost in list(states.items()):
  for d in range(1,K-cost+1):
   z=q*d + (val if d%2==0 else -val)
   if z>=0 and (z not in out or cost+d<out[z]):out[z]=cost+d
 return out
def greedy(m,K):
 states={0:0};qs=[1];states=inv_update(states,1,K)
 def prefix(st):
  z=0
  while z in st and st[z]<=K:z+=1
  return z-1
 for q in range(3,2*m,2):
  cand=inv_update(states,q,K);old=prefix(states);new=prefix(cand)
  if new>old:
   states=cand;qs.append(q)
   if new>=m:break
 return qs,prefix(states),len([v for v,c in states.items() if c<=K])
for K in (2,3,4,5,6):
 for m in (50,100,200,500,1000):
  q,prefix,size=greedy(m,K)
  print('K',K,'m',m,'p',len(q),'prefix',prefix,'last',q[-1],'states',size)

