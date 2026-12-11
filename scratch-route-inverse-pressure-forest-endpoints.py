from importlib.util import spec_from_file_location,module_from_spec
from math import gcd,factorial
s=spec_from_file_location('F','scratch-route-inverse-pressure-forest-hook.py');F=module_from_spec(s);s.loader.exec_module(F)
checks=0
for R in range(2,35):
 for d in range(1,R):
  if gcd(d,R)>1:continue
  k=R-d;L,t=divmod(R,k);expected=factorial(L)**(k-t)*factorial(L+1)**t
  for n in range(2*R+1):
   a=tuple(max(0,(n-1-r)//R+1)for r in range(R))
   assert F.from_counts(d,R,a)['hook']==expected,(d,R,n)
   checks+=1
print(dict(prefix_endpoint_checks=checks,status='exact integer FH3'))
