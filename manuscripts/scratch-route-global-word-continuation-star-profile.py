"""Exact evolving-star Gray profiles; exploratory, not an asymptotic claim."""
from importlib.util import spec_from_file_location,module_from_spec
s=spec_from_file_location('G','scratch-route-global-word-continuation-gray-word.py');G=module_from_spec(s);s.loader.exec_module(G)

def run(q):
 a=list(range(q));p=0;d=G.build(q);Ltot=0;last=0
 print(dict(q=q,start=a))
 for j,g in enumerate(d['word']):
  t,s=divmod(g,q);e=[a[r]-a[(r-s)%q]-t-int(r<s)for r in range(q)];u=[max(0,x)for x in e]
  r=p%q;L=e[r]>=0;R=e[(r+s)%q]>0;assert not(L and R);p+=g*(R-L);Ltot+=L
  a=[a[r]-u[r]+u[(r+s)%q]for r in range(q)]
  if j+1 in [b[3]for b in d['batches']]:
   print(dict(passindex=j+1,p=p,lefts=Ltot-last,counts=a));last=Ltot
if __name__=='__main__':run(16)
