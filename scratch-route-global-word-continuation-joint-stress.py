"""Joint spatial-bank stress sources; mutable unregistered research only."""
from math import log
from scratch_root_periodic_entropy_fee import matching_pass,held
from importlib.util import spec_from_file_location,module_from_spec
s=spec_from_file_location('ef','scratch-route-entropy-fee-continuation-probe.py');M=module_from_spec(s);s.loader.exec_module(M)

def losses(v,w):
 q=len(v); bs=M.rank_chips(v);cs=M.rank_chips(w)
 out=[]
 for h in range(1,q):
  total=0.
  for z,zp in zip(bs,cs):
   for r in range(q):
    x=sum(z[(r-j)%q] for j in range(h)); y=sum(zp[(r-j)%q] for j in range(h))
    if x:total+=x/h*log(x/h)
    if y:total-=y/h*log(y/h)
  out.append(total/(q*q))
 return out

def motif(q):
 v=tuple((q+r+1 if r%4==0 else r-2 if r%4==2 else r+1 if r%4==1 else r) for r in range(q))
 # block residues permute [0,1,2,3] -> [1,2,0,3]
 assert sorted(x%q for x in v)==list(range(q))
 g=q+2
 assert all(held(v,h) for h in(q,q+1,2*g,3*g))
 w,f=matching_pass(v,g);d=losses(v,w);J=d[0]+sum(d)/q
 print(dict(q=q,g=g,fee=f/q,Bdrop=d[0],Adrop=sum(d)/q,Jdrop=J,ratio=(f/q)**2/J if J>1e-14 else 'inf'),flush=True)
if __name__=='__main__':
 for q in(8,16,32,64):motif(q)
