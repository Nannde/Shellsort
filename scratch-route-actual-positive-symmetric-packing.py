"""Schedule-only AP packing certificates, on one true semigroup history.
Pure two-bank constructor is used, never an old registered verifier.
"""
from importlib.util import spec_from_file_location,module_from_spec

s=spec_from_file_location('TB','scratch-route-global-positive-two-bank.py')
TB=module_from_spec(s);s.loader.exec_module(TB)

def run(q):
 B=TB.build(q,q+1);w=[r*(q+1)for r in range(q)];rows=[];fee=0
 def held(h):return h>=w[h%q]if h>=0 else False
 for g in B['word']:
  best=(2,g) # genuine matching gives the universal T={0,g} certificate
  # All finite AP directions <=q. A found AP is a proved certificate;
  # no optimality is claimed for this bounded candidate collection.
  for a in range(1,min(q,g-1)+1):
   L=0
   while (L+1)*a<=g and held(g-(L+1)*a)and held(g+(L+1)*a):L+=1
   if L+1>best[0]:best=(L+1,a)
  fee+=1/best[0];rows.append((g,*best))
  assert held(2*g)and held(3*g)
  old=w;w=[min(old[r],g+old[(r-g)%q])for r in range(q)]
 print(dict(q=q,passes=len(rows),certified_fee_per_key=fee,
            over_log2_squared=fee/(q.bit_length()-1)**2,
            uncompressed=sum(M==1 for _,M,_ in rows),
            rows=rows if q<=32 else None),flush=True)

if __name__=='__main__':
 import sys
 for q in map(int,sys.argv[1:]or['16','32','64','128','256','512','1024']):run(q)
