"""Exact same-input periodic affine row by interval translations.

No free numerical pass: each interval computes the actual complete-fold
endpoint from all its true entry inversion partners, with all parent checks.
"""
import bisect
import importlib.util
import json
import sys

spec=importlib.util.spec_from_file_location('fresh_sf','scratch-agent-oct27b-global-single-far.py')
sf=importlib.util.module_from_spec(spec);spec.loader.exec_module(sf)


def value(C, starts, H, pos):
    q,r=divmod(pos,H)
    return -(H-1)*r+C[bisect.bisect_right(starts,r)-1]+H*q


def fold(H, segments, g, ell):
    starts=[l for l,r,c in segments]
    constants=[c for l,r,c in segments]
    breaks=set(starts+[H])
    for k in range(1,ell,2):
        shift=k*g % H
        for z in starts:
            breaks.add((z-shift)%H)
            breaks.add((z+shift)%H)
    breaks=sorted(breaks)
    images=[];cost=0
    for left,right in zip(breaks,breaks[1:]):
        entry=value(constants,starts,H,left)
        assert value(constants,starts,H,left+2*g)>entry
        assert value(constants,starts,H,left+ell*g)>entry
        out=sum(entry>value(constants,starts,H,left+k*g) for k in range(1,ell,2))
        incoming=sum(value(constants,starts,H,left-k*g)>entry for k in range(1,ell,2))
        assert not out*incoming
        hop=out-incoming
        cost+=(right-left)*out
        C=constants[bisect.bisect_right(starts,left)-1]
        dest=left+hop*g
        q,r=divmod(dest,H)
        length=right-left
        first=min(length,H-r)
        images.append((r,r+first,C+(H-1)*hop*g-H*H*q))
        if first<length:
            images.append((0,length-first,C+(H-1)*hop*g-H*H*(q+1)))
    images.sort()
    result=[];end=0
    for left,right,C in images:
        assert left==end and right>left
        end=right
        if result and result[-1][2]==C:
            result[-1]=(result[-1][0],right,C)
        else:
            result.append((left,right,C))
    assert end==H
    return result,cost


def run(h,t):
    p=sf.construct(h,[t]);H=1<<h
    segments=[(0,H,0)]
    costs=[];sizes=[]
    for j,v,g,nxt,prev,far,ell,a in p['modules']:
        segments,cost=fold(H,segments,g,ell)
        costs.append(cost);sizes.append(len(segments))
        if len(segments)>2_000_000:
            raise RuntimeError('explicit interval cap; not a completed case')
    return dict(h=h,t=t,H=H,B=1<<t,cost_per_period=sum(costs),
                node_costs=costs,segment_counts=sizes,segments=segments,
                gaps=[m[2] for m in p['modules']])


def main():
    hs=[int(x) for x in sys.argv[1].split(',')] if len(sys.argv)>1 else [8,10,12,16,20,24,32,48,64]
    t=int(sys.argv[2]) if len(sys.argv)>2 else 3
    results=[]
    for h in hs:
        p=run(h,t)
        summary={k:v for k,v in p.items() if k not in ('segments','gaps')}
        results.append(summary)
        print(json.dumps(dict(h=h,t=t,cost_per_key=p['cost_per_period']/p['H'],
                              ratio=p['cost_per_period']/(p['H']*h*p['B']),
                              maxsegments=max(p['segment_counts']),
                              nodes=[x/p['H'] for x in p['node_costs']])),flush=True)
        if h<=10:
            with open('scratch-agent-oct27b-global-affine-interval-h'+str(h)+'-t'+str(t)+'.json','w') as f:
                json.dump(p,f)
    with open('scratch-agent-oct27b-global-affine-row-intervals-t'+str(t)+'-audit.json','w') as f:
        json.dump(dict(results=results,status='all exact cases passed'),f,indent=2)


if __name__=='__main__':main()
