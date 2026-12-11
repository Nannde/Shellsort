from importlib.machinery import SourceFileLoader
C=SourceFileLoader('fresh','scratch_root_oct19_coherent_mask.py').load_module()
def word(m):return [(i,m+(i^c)) for c in range(m) for i in range(m)]
def pattern(xs,ys,es):
 if len(xs)==1:return set(es)
 h=len(xs)//2;x=[xs[:h],xs[h:]];y=[ys[:h],ys[h:]]
 ans=set()
 for a,b in ((0,0),(1,1),(0,1)):
  ww=[e for e in es if e[0] in x[a] and e[1] in y[b]]
  ans|=pattern(x[a],y[b],ww)
 return ans
for m in (2,4,8,16,32,64):
 es=word(m);p=pattern(list(range(m)),list(range(m,2*m)),es);r=C.certificate(2*m,es,{t for t,e in enumerate(es) if e in p})
 print(m,len(p),r,flush=True)
