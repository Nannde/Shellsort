"""Actual spatial chip-entropy bank and its paid joint quotient probe."""
from pathlib import Path
from importlib.util import spec_from_file_location,module_from_spec
import math

def load(name,file):
 s=spec_from_file_location(name,Path(__file__).with_name(file));m=module_from_spec(s);s.loader.exec_module(m);return m
U=load('under','scratch-route-word-selection-underload.py')
D=load('direct','scratch-route-word-selection-direct-quotient.py')

def entropy(a):return sum(x*math.log(x) for x in U.chips(a) if x)

def trace(a,r,word):
 E0=entropy(a);f=0
 for g in word:
  d=U.underload_pass(a,r,g);a=d['state'];r=d['residue'];f+=d['moves']
 return f,E0-entropy(a)

def price_test(G,fields,lam,price,passes=100):
 h=[0.0]*len(G['states'])
 for it in range(passes):
  change=0.0
  for (u,v,r,_),(f,drop) in zip(G['edges'],fields):
   value=h[u]+f-lam*drop/G['physical_modulus']-price
   if value>h[v]+1e-10:change=max(change,value-h[v]);h[v]=value
  if change<=1e-10:return True,it+1
 return False,passes
if __name__=='__main__':
 from scratch_root_halfband_marker_probe import median
 for q,hcap in [(4,None),(6,None),(8,None),(8,3),(9,3)]:
  c=q*(q-1) if hcap is None else q*(hcap+1);H=c//2
  gens=(q,q+1) if hcap is None else(q,q+1)+tuple(range(c,c+q))
  B=tuple(g for g in range(H,H+q) if g//q<g%q);word=median(B)
  G=D.direct_quotient(gens,(),max_states=20000,max_edges=200000,max_work=None)
  assert G['status']=='exact'
  fields=[trace(G['states'][u],r,word) for u,v,r,_ in G['edges']]
  assert all(drop>=-1e-8 for f,drop in fields)
  rows=[]
  for lam in (0,0.5,1,2,4,8):
   # Numeric calibration only; exact proof still required.
   for price in (0,0.25,0.5,0.75,1,1.5,2):
    ok,it=price_test(G,fields,lam,price)
    if ok:rows.append((lam,price,it));break
  print(dict(q=q,hcap=hcap,V=len(G['states']),E=len(G['edges']),word=word,calibration=rows,scope='floating all-edge feasibility calibration, no asymptotic theorem'),flush=True)
