"""Actual pre-half prefixes, support propagation and stable cost checks."""
from pathlib import Path
import hashlib,json,math,random
from verify_agent_half_anchor_fold_cost_61 import sort_pass,cd


def source(N,g):return [(i%g,i) for i in range(N)]
def in_boundary(i,g,H):return i%g<H or i%g>=g-H


def random_support_case(rng):
    g=1531;N=rng.randrange(7000,18000);x=source(N,g);y=x;H=0;passes=0
    for _ in range(5):
        gap=rng.randrange(1,5)*g+rng.randrange(0,10)
        y,moves=sort_pass(y,gap);H+=(gap%g)*(cd(N,gap)-1)
        assert all(a==b or in_boundary(i,g,H) for i,(a,b) in enumerate(zip(x,y)))
        if gap%g==0:assert moves==0
        passes+=1
    return passes


def actual_prefix(g,Hbase,R):
    M=Hbase*g+5;assert M%2==0
    q=(Hbase-8)*g-2;N=q*R;T=3*M//2
    assert q>=3*M/4 and g>240*R+30
    J=0
    while (1<<J)*M<N:J+=1
    assert J<=math.ceil(math.log2(R))
    x=source(N,g);y=x;H=0;events=[]
    for j in range(J,0,-1):
        band=(1<<j)*M
        anchors=[band-1,band-5,3*band//4,band//2]
        # A representative zero-phase regular is enough to test inertness;
        # the analytic theorem covers every selected regular in its windows.
        regular=(band*7//8)//g*g
        gaps=sorted(set(anchors+[regular]),reverse=True)
        for gap in gaps:
            if gap<=T:continue
            out,W=sort_pass(y,gap);a=gap%g;H+=a*(cd(N,gap)-1)
            assert all(v==w or in_boundary(i,g,H) for i,(v,w) in enumerate(zip(x,out)))
            if a==0:assert W==0
            events.append(dict(gap=gap,phase=a,moves=W,width=H))
            y=out
    assert H<=30*R*(J+1)
    A=sum(v!=w for v,w in zip(x,y));assert A<=2*H*cd(N,g)
    folded,Wfold=sort_pass(y,T);baseline,_=sort_pass(x,T)
    _,Wactual=sort_pass(folded,q);_,Wbase=sort_pass(baseline,q)
    spread=sum(v!=w for v,w in zip(folded,baseline))
    assert spread<=A*cd(N,T)
    assert abs(Wactual-Wbase)<=A*cd(N,T)*(R-1)
    bound=25*N+2*R+(360*R+8)*cd(T,g)*cd(N,T)*R+2*H*cd(N,g)*cd(N,T)*(R-1)
    assert Wactual<=bound
    return dict(g=g,R=R,M=M,N=N,q=q,T=T,J=J,prehalf_events=events,
        boundary_width=H,width_bound=30*R*(J+1),changed_sites=A,
        fold_changed_sites=spread,q_cost_after_actual_prehalf_and_fold=Wactual,
        q_cost_after_source_fold=Wbase,bound=bound,
        scope='Materialized algebraic local scales; not labeled as dyadic high-fit registered choices.')


def main():
    rng=random.Random(2026101107)
    random_passes=sum(random_support_case(rng) for _ in range(50))
    rows=[actual_prefix(*args) for args in [(1531,33,4),(2043,33,6),(4091,33,12)]]
    note='scratch-root-prehalf-boundary-support.md'
    out=dict(all_checks_passed=True,independent_support_passes=random_passes,
        materialized_actual_prefixes=rows,proof=note,
        proof_hash=hashlib.sha256(Path(note).read_bytes()).hexdigest(),
        scope='Selected older prefix up to exact 3M/2 fold; later passes and all-input cost remain open.')
    Path('scratch-root-prehalf-boundary-support-audit.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
    print(json.dumps(dict(all_checks_passed=True,support_passes=random_passes,
        prefixes=len(rows),actual_q_costs=[r['q_cost_after_actual_prehalf_and_fold'] for r in rows])))

if __name__=='__main__':main()
