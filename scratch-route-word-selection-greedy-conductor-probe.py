import heapq,math

def apery(q,gens):
 d=[10**30]*q;d[0]=0;todo=[(0,0)]
 while todo:
  x,r=heapq.heappop(todo)
  if x!=d[r]:continue
  for g in gens:
   nr=(r+g)%q;y=x+g
   if y<d[nr]:d[nr]=y;heapq.heappush(todo,(y,nr))
 return d
for q in [8,16,32,64,128,256,]:
 gens=[q,q+1];d=apery(q,gens);cs=[];gs=[]
 while max(d)-q+1>q**1.3:
  c=max(d)-q+1;H=(c+1)//2
  missing=[g for g in range(H,H+q) if g<d[g%q]]
  if not missing:break
  g=missing[len(missing)//2];gens.append(g);d=apery(q,gens);cs.append(c);gs.append(g)
 print(q,len(gs),max(d)-q+1,[(round(cs[i+1]/cs[i],3) if i+1<len(cs) else 0) for i in range(min(8,len(cs)))],gs[:5],flush=True)
