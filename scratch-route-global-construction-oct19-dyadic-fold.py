from importlib.util import spec_from_file_location,module_from_spec
from random import Random

def load():
 s=spec_from_file_location('base','scratch-route-global-positive-radix-window.py');m=module_from_spec(s);s.loader.exec_module(m);return m
P=load()
def fast(v,h):
 p=len(v);out=[None]*p;W=0
 for r,value in enumerate(v):
  a=b=0
  for t in range(1,p):
   sl,s=divmod(r-t*h,p);u=v[s]+sl*p-value
   if u>0:a+=(u+p*h-1)//(p*h)
   sl,s=divmod(r+t*h,p);u=value-v[s]-sl*p
   if u>0:b+=(u+p*h-1)//(p*h)
  W+=a;sl,s=divmod(r+h*(b-a),p);assert out[s] is None;out[s]=value-p*sl
 assert P.held(out,h)
 return out,W

def source(p,b,rng):
 R=p*b+1;cuts=sorted(rng.sample(range(R+p-1),p-1));z=[];prev=-1
 for c in cuts:z.append(c-prev-1);prev=c
 z.append(R+p-2-prev)
 assert sum(z)==R
 a=[0]
 for r in range(1,p):a.append(a[-1]+b-z[r])
 return [r-p*a[r] for r in range(p)]

if __name__=='__main__':
 rng=Random(191019)
 for p in (3,5,7,11,17,31,61,127):
  for bits in (16,32,60):
   b=(2**bits-1)//p;R=p*b+1;h=1
   while h<(p-1)*(R-1):h*=2
   words=[]
   while h:words.append(h);h//=2
   totals=[];means=[]
   for rep in range(8):
    v=source(p,b,rng);assert P.held(v,R);total=0;fee=[]
    for h in words:
     if p<20 and bits==16:
      vv,ww=P.complete(v,h)
     v,w=fast(v,h)
     if p<20 and bits==16:assert v==vv and w==ww
     total+=w;fee.append(w/p)
    assert P.held(v,1);totals.append(total/p);means.append(sum(fee[-bits+6:-6])/max(1,bits-12))
   print(dict(p=p,bits=bits,max=max(totals),avg=sum(totals)/len(totals),slope=sum(means)/len(means),slope_per_p=sum(means)/len(means)/p),flush=True)
