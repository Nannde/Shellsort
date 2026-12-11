"""Actual minimal-parent requests intertwining initial and geometric seed rows.

No near-H first table is supplied for free. Pure integer Apéry arithmetic;
all additions below represent real paid matching complete insertion passes.
"""
from heapq import heappush,heappop
from math import isqrt
from pathlib import Path
from random import Random
import json


def adjoin(w,g,H):
    w=w[:];queue=[]
    for r in range(H):
        j=(r+g)%H;value=w[r]+g
        if value<w[j]:w[j]=value;heappush(queue,(value,j))
    while queue:
        value,r=heappop(queue)
        if value!=w[r]:continue
        j=(r+g)%H;value+=g
        if value<w[j]:w[j]=value;heappush(queue,(value,j))
    return w


def basis_energy(w,H):
    h=H.bit_length()-1
    gs=[min(w[r] for r in range(1,H) if r&-r==1<<v) for v in range(h)]
    return sum(g*g-4**v for v,g in enumerate(gs)),gs


def construct(h,t,cycles=1,preseed_levels=0):
    if not (h>=3 and 3<=t<=h and cycles>=1 and 0<=preseed_levels<=h):
        raise ValueError('Require h>=3, 3<=t<=h, positive cycles and 0<=preseed_levels<=h')
    H=1<<h;p=(1<<t)-3;inv=pow(-p,-1,H)
    L=0;power=1
    while power<H:L+=1;power*=p
    w=[r*(H+1) for r in range(H)];word=[];rows=[];c=1
    if preseed_levels:
        # True initial <H,H+1> conductor H(H-1), not an unpaid near table.
        multiplier=1
        while multiplier*H<H*(H-1):multiplier*=3
        multiplier//=3
        while multiplier:
            for v in range(h-1,max(-1,h-preseed_levels-1),-1):
                g=multiplier*(H+(1<<v))
                assert 2*g>=w[2*g%H] and 3*g>=w[3*g%H]
                if g>=w[g%H]:continue
                word.append(g);w=adjoin(w,g,H)
            multiplier//=3
    preseed_passes=len(word)
    for j in range(1,cycles*L+1):
        c=c*inv%H;start=len(word)
        for v in range(h-1,-1,-1):
            r=c*(1<<v)%H
            floor=max((w[2*r%H]+1)//2,(w[3*r%H]+2)//3,1)
            g=r+max(0,(floor-r+H-1)//H)*H
            assert 2*g>=w[2*g%H] and 3*g>=w[3*g%H]
            if g>=w[r]:continue
            word.append(g);w=adjoin(w,g,H)
        energy,gs=basis_energy(w,H)
        rows.append({'row':j,'coefficient':c,'new_passes':len(word)-start,
                     'passes':len(word),'conductor':max(w)-H+1,
                     'four_variance':energy,'basis':gs})
    return {'h':h,'t':t,'p':p,'nominal_rows':L,'cycles':cycles,
            'preseed_levels':preseed_levels,'preseed_passes':preseed_passes,
            'word':word,'rows':rows,'apery':w}


def rawpass(a,g):
    w=c=0;n=len(a);used=set()
    for i in range(g,n):
        j=i
        while j>=g:
            c+=1
            if a[j-g]<a[j]:break
            assert a[j-g] not in used and a[j] not in used
            used.update((a[j-g],a[j]));a[j-g],a[j]=a[j],a[j-g]
            w+=1;j-=g
    return w,c,max(0,n-g)


def ordinary_pass(a,g):
    w=c=0;n=len(a)
    for i in range(g,n):
        j=i
        while j>=g:
            c+=1
            if a[j-g]<a[j]:break
            a[j-g],a[j]=a[j],a[j-g];w+=1;j-=g
    return w,c,max(0,n-g)


def verify(result,rng):
    H=1<<result['h'];stats={'histories':0,'parents':0,'moves':0,'comparisons':0,'scans':0,'entry_acquisition_total':0}
    for n in (H+3,3*H+1,H*H+3):
        for mode in range(3):
            a=list(range(n))
            if mode==0:a.reverse()
            else:rng.shuffle(a)
            # Real acquisition, kept separate from conditional package price.
            for g in (H,H+1):stats['entry_acquisition_total']+=sum(ordinary_pass(a,g))
            for g in result['word']:
                for parent in (2*g,3*g):
                    assert all(a[i]<a[i+parent] for i in range(max(0,n-parent)))
                    stats['parents']+=1
                fee=rawpass(a,g)
                for key,value in zip(('moves','comparisons','scans'),fee):stats[key]+=value
            assert all(a[i]<a[i+H] for i in range(max(0,n-H)))
            for g in result['apery'][1:]:
                assert all(a[i]<a[i+g] for i in range(max(0,n-g)))
            energy,_=basis_energy(result['apery'],H)
            assert 4*sum((i-v)**2 for i,v in enumerate(a))<=n*energy
            stats['histories']+=1
    return stats


def main():
    rng=Random(271032);results=[];checks=[]
    for h in range(3,15):
        for t in sorted({3,min(h,max(3,h.bit_length()))}):
            result=construct(h,t,1)
            results.append({k:v for k,v in result.items() if k!='apery'})
            if h<=6:checks.append({'h':h,'t':t,**verify(result,rng)})
    out={'scope':'Exact minimal-parent interleaved conditional acquisition; no first near-H table, no inferred asymptotic rate.',
         'results':results,'literal_checks':checks}
    Path(__file__).with_name('scratch-root-oct27-interleaved-geometric-acquisition-lab.json').write_text(json.dumps(out,indent=2),encoding='utf8')
    print(json.dumps({'literal_checks':checks,'endpoints':[
        {'h':r['h'],'t':r['t'],**{k:r['rows'][-1][k] for k in ('passes','conductor','four_variance')}} for r in results]}),flush=True)


if __name__=='__main__':main()
