exec(open('scratch-joint-history-oct19-passive-cover.py').read().split('rng=Random')[0])

def parts(src,m,eps):
 a=src[:];H=set();P=set();T=set();thick=set()
 for i,j in gates(m):
  if a[i]>a[j]:
   A,B=a[i],a[j];H.add((i,j));a[i],a[j]=a[j],a[i]
   c=sum(a[i]>a[v] for v in range(m,2*m));d=sum(a[u]>a[j] for u in range(m));delta=A-B
   if delta+1>=eps*(c+d+2):thick.add((i,j))
   else:T.add((i,j))
 P={(i,j) for i in range(m) for j in range(m,2*m) if src[i]>src[j]}-H
 return H,P,T,thick
rng=Random(19)
for m in (8,16,32,64):
 maxima={.1:(0,None),.25:(0,None),.5:(0,None),1.:(0,None)}
 for z in range(200):
  src=rng.sample(range(2*m),2*m)
  for eps in maxima:
   H,P,T,X=parts(src,m,eps);v=flow(m,T,P)
   if len(T)>maxima[eps][0]:maxima[eps]=len(T),(v,len(H),len(X))
 print(m,maxima,flush=True)
