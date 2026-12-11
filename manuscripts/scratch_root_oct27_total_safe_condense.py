"""Input-independent certified TOTAL/C-safe adjacent (2d,d) condensation."""
import json
from random import Random
from scratch_root_oct27_direct_join_condensation import sharp_bounds
from scratch_root_oct27_gray_prefix_module import execute,pratt
from scratch_root_oct27_gray_residue_record_compiler import word as gray_word


def compile_word(n,original):
    reachable=[False]*n;reachable[0]=True
    parents=[]
    for g in original:
        parents.append(all(h>=n or reachable[h] for h in (2*g,3*g)))
        if g<n:
            for x in range(g,n):
                if reachable[x-g]:reachable[x]=True
    keep=[True]*len(original);certs=[]
    for i in range(len(original)-1,-1,-1):
        a=original[i]
        if not parents[i] or a%2:continue
        nxt=next((j for j in range(i+1,len(original)) if keep[j]),None)
        d=a//2
        if nxt is None or original[nxt]!=d:continue
        bounds=[sharp_bounds(len(range(r,n,d))) for r in range(min(d,n))]
        wmax=sum(b[0] for b in bounds);cmax=sum(b[1] for b in bounds);tmax=sum(b[2] for b in bounds)
        if cmax<=0 and tmax<0:
            keep[i]=False
            certs.append(dict(index=i,gap=a,parent=d,next_index=nxt,
                              moves_delta_upper=wmax,comparisons_delta_upper=cmax,total_delta_upper=tmax))
    return [g for i,g in enumerate(original) if keep[i]],certs


if __name__=='__main__':
    rng=Random(271041);results=[]
    for n in (8,16,31,64,127,256):
        for name in ('pratt','rough_gray'):
            baseline=pratt(n) if name=='pratt' else gray_word(n,3,True)[0]
            reduced,certs=compile_word(n,baseline)
            for trial in range(10):
                x=list(range(n));rng.shuffle(x);y=x[:]
                old=execute(x,baseline);new=execute(y,reduced)
                assert x==y==list(range(n))
                assert new['moves']-old['moves']<=sum(c['moves_delta_upper'] for c in certs)
                assert new['comparisons']-old['comparisons']<=sum(c['comparisons_delta_upper'] for c in certs)
                assert sum(new.values())-sum(old.values())<=sum(c['total_delta_upper'] for c in certs)
                results.append(dict(n=n,family=name,deletions=len(certs),old=old,new=new,
                    certified_total_saving=-sum(c['total_delta_upper'] for c in certs)))
    with open('scratch-root-oct27-total-safe-condense-audit.json','w',encoding='utf-8') as f:
        json.dump(dict(results=results,scope='pointwise TOTAL/C improvement under verified parent-order certificates; no new asymptotic order'),f,indent=2)
    print(json.dumps(dict(histories=len(results),examples=[r for r in results if r['n']==256][:1]+
                         [r for r in results if r['n']==256 and r['family']=='rough_gray'][:1])))
