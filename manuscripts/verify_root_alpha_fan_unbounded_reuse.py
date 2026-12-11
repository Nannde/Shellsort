"""Independent analytic target construction, semigroup checks and distinct lift."""
from pathlib import Path
import hashlib,json


def member(pos,h,p):
    # p=h+2, h odd. Minimal nonnegative p-coefficient modulo h.
    a=(pos*((h+1)//2))%h
    return pos>=a*p


def row(r,materialize=False):
    p=4*r+1;h=4*r-1;q=4*r-3;A=3*q-h;n=2*r-1;u=n*h;z=u+4*r
    L=(2*r+1)//5;N=u+L*A+1
    assert A>=8 and L>=1 and p%4==q%4==1 and h%4==3
    assert member(u,h,p) and not member(z,h,p)
    targets=[]
    for k in range(1,L+1):
        i=u-k*h;t=3*k;v=i+t*q;alpha=k*A//4
        assert i>=0 and i<v<N and v==u+k*A
        assert member(i,h,p) and not member(v,h,p)
        assert n+5*k<h+2 and alpha>=r and z<=v
        assert i+k*h==u and z-u==4*r
        # Exact distinct lift comparison and the specified intermediate fan choice.
        value=lambda pos:(N+1)*int(member(pos,h,p))+pos
        assert value(i)>value(v) and value(u)>value(z)
        assert (z-u)//4<=alpha
        targets.append((i,v,alpha))
    if materialize:
        reach=[False]*N;reach[0]=True
        for i in range(N):
            if reach[i]:
                for gap in [p,h]:
                    if i+gap<N:reach[i+gap]=True
        assert all(reach[i]==member(i,h,p) for i in range(N))
        x=[(N+1)*int(reach[i])+i for i in range(N)]
        assert all(x[i]<x[i+gap] for gap in [p,h] for i in range(N-gap))
        for i,v,alpha in targets:
            # Materialize this target's full alpha fan independently.
            pairs=[]
            for ell in range(1,alpha):
                s=u+4*ell
                pairs.append((u,s) if x[s]<x[u] else (s,v))
            pairs.append((u,v))
            assert len(pairs)==alpha==len(set(pairs)) and (u,z) in pairs
            assert all(a<b and (b-a)%4==0 and x[a]>x[b] for a,b in pairs)
    return dict(r=r,d=4,p=p,h=h,q=q,N=N,reused_pair=[u,z],fan_reuse=L,
        actual_distinct_target_fans_materialized=materialize)


def main():
    small=[row(r,True) for r in range(2,65)]
    large=[row(r) for r in [128,256,512,1024,4096,16384]]
    note='scratch-root-alpha-fan-unbounded-reuse.md'
    out=dict(all_checks_passed=True,materialized_family_members=len(small),
        materialized_target_fans=sum(a['fan_reuse'] for a in small),
        analytic_large_members=large,small_members=small,proof=note,
        proof_hash=hashlib.sha256(Path(note).read_bytes()).hexdigest(),
        scope='Unbounded reuse for this explicit alpha-fan allocation; static inventory gate and full prefix remain open.')
    Path('scratch-root-alpha-fan-unbounded-reuse-audit.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
    print(json.dumps(dict(all_checks_passed=True,small_members=len(small),
        actual_target_fans=out['materialized_target_fans'],large_reuse=[a['fan_reuse'] for a in large])))

if __name__=='__main__':main()
