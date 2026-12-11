"""Common-entry wholeword marker calibration for cyclic residue acquisition."""
from importlib.util import spec_from_file_location,module_from_spec
from random import Random
def load(n,p):
 s=spec_from_file_location(n,p);m=module_from_spec(s);s.loader.exec_module(m);return m
G=load('G','scratch-route-global-word-continuation-residue-acquire.py')
M=load('M','scratch-route-global-word-continuation-residue-gray.py')
if __name__=='__main__':
 rng=Random(261017)
 for q in(32,64,128,256,512,1024,2048):
  w=G.build(q,policy='cycle')['word'];best=0
  for trial in range(80):
   z=[0]*q
   if trial<8:
    mass=1
    while mass<q:z[((q-mass)if trial%2 else mass)^trial]+=mass;mass*=2
    z[trial]+=2
   else:
    support=rng.sample(range(q),rng.randrange(1,min(q,20)))
    for _ in range(q+1):z[rng.choice(support)]+=1
   best=max(best,M.marked(z,w))
  print(dict(q=q,passes=len(w),same_entry_maxmarker=best),flush=True)
