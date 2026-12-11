from importlib.util import spec_from_file_location,module_from_spec
s=spec_from_file_location('v','verify_root_residue_congestion_potential.py');v=module_from_spec(s);s.loader.exec_module(v)
def inv(x):
 import bisect
 a=[];n=0
 for z in x:
  n+=len(a)-bisect.bisect_right(a,z);bisect.insort(a,z)
 return n
for k in range(3,31):
 n=k*500
 x=[k*a-(k-1)*r for a in range(500) for r in range(k)]
 y,w=v.insertion(x,(k-1,))
 d=inv(x)-inv(y)
 print(k,w/n,d/n,d/max(1,w),((k-1)*w-d)/n)
