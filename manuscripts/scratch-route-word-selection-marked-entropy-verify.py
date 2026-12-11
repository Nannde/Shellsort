from pathlib import Path
import importlib.util,json,math
s=importlib.util.spec_from_file_location('u',Path(__file__).with_name('scratch-route-word-selection-underload.py'));u=importlib.util.module_from_spec(s);s.loader.exec_module(u)
from scratch_root_rank_block_cycle_envelope import graph_at_modulus
from scratch_root_anchored_rank_transfer import _ideal
out={'left':0,'right':0,'stationary':0,'neutral_left':0,'neutral_right':0,'mixed_derivatives':0}
p=lambda x:max(0,x)
for q in range(2,8):
 G=graph_at_modulus((q,q+1),(),max_states=4000,max_work=100000000);c=q*(q-1)
 for a in G['states']:
  z=u.chips(a)
  for g in range(max(1,c//2),c+q):
   s=g%q
   for r in range(q):
    raw=tuple(x+int(i==r) for i,x in enumerate(a))
    if not _ideal(raw,(q,q+1,2*g,3*g)):continue
    d=u.underload_pass(a,r,g);zp=u.chips(d['state']);k=d['residue'];e=d['underload'];un=d['overflow'];x,y=z[r],z[(r+1)%q];xp,yp=zp[k],zp[(k+1)%q]
    if d['moves']:
     X=p(-e[(r-1)%q])-p(e[(k-1)%q]);Y=p(-e[(r+1)%q])-p(e[(k+1)%q])
     assert X>=0 and Y>=0 and (xp,yp)==(x+X,y-Y)
     out['left']+=1;out['neutral_left']+=int(X==Y==0)
    elif d['right']:
     X=p(-e[(k-1)%q])-p(e[(k+s-1)%q]);Y=p(-e[(k+1)%q])-p(e[(k+s+1)%q])
     assert X>=0 and Y>=0 and (xp,yp)==(x-X,y+Y)
     out['right']+=1;out['neutral_right']+=int(X==Y==0)
    else:
     assert xp==x-un[(r-1)%q]+un[(r+s-1)%q]
     assert yp==y+un[(r+1)%q]-un[(r+s+1)%q]
     out['stationary']+=1
    # Independently compute the entropy-production mixed derivative.
    t=g//q;er=tuple(raw[j]-raw[(j-s)%q]-t-int(j<s) for j in range(q));ur=tuple(p(v) for v in er);rawp=tuple(raw[j]-ur[j]+ur[(j+s)%q] for j in range(q));zraw=u.chips(raw);zrawp=u.chips(rawp)
    H=lambda zz:-sum(math.lgamma(v+1) for v in zz)
    mixed=(H(zrawp)-H(zraw))-(H(zp)-H(z))
    exact=math.log(xp/(yp+1))-math.log(x/(y+1))
    assert abs(mixed-exact)<1e-9
    out['mixed_derivatives']+=1
out['status']='PASS';Path(__file__).with_name('scratch-route-word-selection-marked-entropy-audit.json').write_text(json.dumps(out,indent=2));print(json.dumps(out))
