from pathlib import Path
import importlib.util,random,json
s=importlib.util.spec_from_file_location('m',Path(__file__).with_name('scratch-route-word-selection-sliding-diffusion.py'));m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
rng=random.Random(20261018);out={'binary_passes':0,'full_window_diffusions':0,'strict_profile_square_drops':0}
for q in range(2,13):
 for b in range(1,5):
  for it in range(2*q+12):
   z=[0]*q;M=b*q+1
   if it<q:z[it]=M
   elif it<2*q:
    r=it-q;z[r]=M//2;z[(r+q//2)%q]+=M-M//2
   else:
    for _ in range(M):z[rng.randrange(q)]+=1
   a=[0]
   for r in range(1,q):a.append(a[-1]+b-z[r])
   k=min(a);a=tuple(x-k for x in a)
   g=rng.randrange(max(1,(b*q*(q-1)+1)//2),b*q*(q-1)+q+1)
   out['binary_passes']+=1
   for L in range(1,q+1):
    d=m.sliding_diffusion(a,g,L,b);w=d['before'];wp=d['after']
    assert sum(w)==sum(wp)==L*M
    ws=sorted(w,reverse=True);ps=sorted(wp,reverse=True)
    assert all(sum(ws[:j])>=sum(ps[:j]) for j in range(1,q+1))
    out['full_window_diffusions']+=1
    out['strict_profile_square_drops']+=sum(x*x for x in w)>sum(x*x for x in wp)
out['status']='PASS';Path(__file__).with_name('scratch-route-word-selection-sliding-diffusion-audit.json').write_text(json.dumps(out,indent=2));print(json.dumps(out))
