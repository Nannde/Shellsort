"""QR finite identity and exact periodic NR-to-ordinary convex bridge."""
from pathlib import Path
from random import Random
from collections import Counter
from itertools import product
import importlib.util
import json

spec=importlib.util.spec_from_file_location('qf','scratch-agent-oct28-algebra-global-periodic-quantile-operator.py')
qf=importlib.util.module_from_spec(spec);spec.loader.exec_module(qf)


def run(x,g):
    W=C=0
    for root in range(g,len(x)):
        key=x[root];j=root
        while j>=g:
            C+=1
            if x[j-g]<key:break
            x[j]=x[j-g];j-=g;W+=1
        x[j]=key
    return W,C,max(0,len(x)-g)


def main():
    rng=Random(28102867);stats=Counter()
    for N in [4,9,16,31]:
        for trial in range(15):
            raw=[rng.randrange(-3*N,4*N) for _ in range(N)]
            x=list(zip(raw,range(N)));ordered=sorted(x);y=[v for v,_ in ordered]
            mapping={key:k for k,key in enumerate(ordered)}
            ranks=[mapping[key] for key in x]
            z=list(zip(ranks,range(N)))
            muN=sum(raw)-N*(N-1)//2
            qN=[N*(y[k]-k)-muN for k in range(N)]
            for g in [max(1,N//2),3,2,1]:
                a=run(x,g);b=run(z,g);assert a==b
                F=[N*(x[i][0]-i)-muN for i in range(N)]
                D=[z[i][0]-i for i in range(N)]
                for i in range(N):
                    assert x[i][0]==y[z[i][0]]
                    assert N*D[i]==F[i]-qN[z[i][0]]
                for threshold in set(F+qN):
                    assert sum(max(0,v-threshold) for v in qN)<=sum(max(0,v-threshold) for v in F)
                    stats['finite_quantile_call_checks']+=1
                for p in [1,2,4]:
                    assert sum(abs(N*v)**p for v in D)<=2**p*sum(abs(v)**p for v in F)
                    stats['finite_moment_checks']+=1
                stats.update(finite_common_passes=1,finite_moves=a[0],finite_comparisons=a[1],finite_scans=a[2])
            stats['finite_originals']+=1
    for H,B,M in [(16,4,2),(64,4,2),(32,8,2),(64,8,4)]:
        ds=[];d=1
        while d<H:ds.append(d);d*=B
        qs=[min(M,H//d) for d in ds]
        for trial in range(6):
            old=rng.randrange(1,H,2);new=rng.randrange(1,H,2);inv=pow(old,-1,H)
            table={z:rng.randrange(-3*H,3*H+1) for z in product(*(range(q) for q in qs))}
            v=[table[tuple(((inv*i%H)//d)%q for d,q in zip(ds,qs))] for i in range(H)]
            sorted_v,sorted_ids,_=qf.fullpass(v,[0]*H,1)
            rank_v=[None]*H
            for k in range(H):
                original=k+sorted_ids[k]
                rank_v[original%H]=-sorted_ids[k]
            assert None not in rank_v and sum(rank_v)==0
            rawids=[0]*H;rankids=[0]*H
            gaps=[H]+[H+new*d%H for d in reversed(ds)]
            for g in gaps:
                v,rawids,w=qf.fullpass(v,rawids,g)
                rank_v,rankids,wz=qf.fullpass(rank_v,rankids,g)
                assert w==wz and rawids==rankids
                for i in range(H):
                    k=i+rank_v[i]
                    assert i+v[i]==k+sorted_v[k%H]
                stats.update(periodic_common_passes=1,periodic_moves=w,periodic_identity_checks=H)
            # NR certificate S=sum_j g_j(U_q-(q-1)/2); QR yields2S.
            target_g=[H+new*d%H for d in ds]
            cert=[sum(g*(2*u-q+1) for g,u,q in zip(target_g,z,qs)) for z in product(*(range(q) for q in qs))]
            assert sum(rank_v)==sum(cert)==0
            for threshold in set(rank_v+cert):
                assert len(cert)*sum(max(0,v-threshold) for v in rank_v)<=H*sum(max(0,v-threshold) for v in cert)
                stats['periodic_ordinary_convex_calls']+=1
            stats['periodic_originals']+=1
    output=dict(scope='QR one-original rank trajectories: finite exact quantile correction; separate periodic nonlinear-row ordinary convex certificates',stats=dict(stats))
    Path(__file__).with_suffix('.json').write_text(json.dumps(output,indent=2),encoding='utf8')
    print(json.dumps(stats))


if __name__=='__main__':main()
