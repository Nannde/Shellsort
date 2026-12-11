"""Exact same-source dilation on global Gray sweep phase banks.
Every row is ordinary numeric matching, not a binary proxy.
"""
from importlib.util import spec_from_file_location,module_from_spec
from pathlib import Path
from math import log
import numpy as np
s=spec_from_file_location('B',Path(__file__).with_name('scratch-route-transport-fee-continuation-sweep-bank.py'));B=module_from_spec(s);s.loader.exec_module(B)

def run(baseq,k):
 q=baseq*k;v=np.array([k*x+j for x in B.HARD.hard_source(baseq)for j in range(k)],dtype=np.int64);assert B.held(v,q+1)
 assert sorted((v%q).tolist())==list(range(q))
 ww=B.S.build(q)['word'];ids=np.arange(q);rows=[];start=B.banks(v);fee=0;d=(ww[0]&-ww[0]).bit_length()-1
 def row():
  end=B.banks(v);rho=fee/q;loss=sum(start)-sum(end)
  return dict(baseq=baseq,k=k,q=q,v2=d,rho=rho,Bdrop=start[0]-end[0],FRdrop=start[1]-end[1],ratio1=max(0,rho-1)**2/max(loss,1e-30)/log(q))
 for g in ww:
  dd=(g&-g).bit_length()-1
  if dd!=d:rows.append(row());start=B.banks(v);fee=0;d=dd
  assert B.held(v,2*g)and B.held(v,3*g)
  t=(ids+g)//q;ss=(ids+g)%q;mask=v>v[ss]+t*q;L=ids[mask];R=ss[mask];assert len(set(L.tolist()+R.tolist()))==2*len(L)
  old=v.copy();v[L]=old[R]+t[mask]*q;v[R]=old[L]-t[mask]*q;fee+=len(L)
 rows.append(row());best=max(rows,key=lambda r:r['ratio1']);print(dict(worst=best,totalrho=sum(r['rho']for r in rows)),flush=True)
 return rows

if __name__=='__main__':
 import sys,json
 base=int(sys.argv[1])if len(sys.argv)>1 else 16
 ks=tuple(map(int,sys.argv[2:]))or(16,32,64,128,256)
 rows=[]
 for k in ks:rows+=run(base,k)
 Path(__file__).with_name('scratch-route-transport-fee-continuation-sweep-dilution-'+str(base)+'.json').write_text(json.dumps(rows,indent=2),encoding='utf8')
