"""Independent exact audit of random proper-colored bipartite comparators.
Every color is a matching, oriented L=min/R=max. No agent-code imports.
2026-10-11. The theorem is analytic; this audits conditional inequalities.
"""
from fractions import Fraction as F
from itertools import permutations
import json, random

H=[F(0)]
for d in range(1,33): H.append(H[-1]+F(1,d))

def record(d,z):
    out=F(1)
    for j in range(1,d+1): out*=1+F(z-1,j)
    return out

def check_graph(left,right,colors,inputs):
    seen=set(); transitions=0; checks=0; roots=0
    for es in colors:
        assert len({a for a,b in es})==len(es)
        assert len({b for a,b in es})==len(es)
    edges=[e for es in colors for e in es]
    assert len(set(edges))==len(edges)
    assert all(a in left and b in right for a,b in edges)
    def eligible(x,mask,vertex,onleft):
        vals=[]
        for c,es in enumerate(colors):
            if not mask>>c&1: continue
            for a,b in es:
                if x[a]>x[b] and (a if onleft else b)==vertex:
                    vals.append(x[b] if onleft else x[a])
        return sorted(vals)
    def visit(x,mask):
        nonlocal transitions,checks
        key=x,mask
        if key in seen:return
        seen.add(key)
        choices=[c for c in range(len(colors)) if mask>>c&1]
        if not choices:return
        before={(v,side):eligible(x,mask,v,side) for side,vs in [(True,left),(False,right)] for v in vs}
        sums={k:F(0) for k in before}
        mgfs={(k,z):F(0) for k in before for z in (2,3)}
        nextstates=[]
        for c in choices:
            y=list(x); succeeded=set()
            for a,b in colors[c]:
                if y[a]>y[b]:
                    succeeded.add(a);succeeded.add(b)
                    y[a],y[b]=y[b],y[a]
            newmask=mask^(1<<c);y=tuple(y)
            assert all(y[a]<=y[b] for cc,es in enumerate(colors) if not newmask>>cc&1 for a,b in es)
            for k,values in before.items():
                v,side=k; d=len(values); dnew=len(eligible(y,newmask,v,side));succ=int(v in succeeded)
                assert dnew<=d
                if succ:
                    partner=next((x[b] if side else x[a]) for a,b in colors[c] if (a if side else b)==v)
                    ordinal=values.index(partner)+1
                    ceiling=ordinal-1 if side else d-ordinal
                    assert dnew<=ceiling
                sums[k]+=succ+H[dnew]
                for z in (2,3): mgfs[k,z]+=z**succ*record(dnew,z)
                checks+=1
            transitions+=1;nextstates.append((y,newmask))
        for k,values in before.items():
            d=len(values)
            assert sums[k]<=len(choices)*H[d]
            for z in (2,3): assert mgfs[k,z]<=len(choices)*record(d,z)
        for y,m in nextstates:visit(y,m)
    for x in inputs:
        roots+=1;visit(tuple(x),(1<<len(colors))-1)
    return dict(inputs=roots,states=len(seen),transitions=transitions,vertex_checks=checks)

results=[]
for h in range(1,4):
    colors=[[(i,h+i+d) for i in range(h-d)] for d in range(h)]
    results.append(check_graph(list(range(h)),list(range(h,2*h)),colors,permutations(range(2*h))))
# Proper cyclic coloring of K_(2,3), plus incomplete nontriangular graphs.
for deleted in (set(),{(0,3),(1,2)},{(0,2),(0,4),(1,3)}):
    colors=[[(a,2+b) for a in range(2) for b in range(3) if (b-a)%3==c and (a,2+b) not in deleted] for c in range(3)]
    results.append(check_graph([0,1],[2,3,4],colors,permutations(range(5))))
rng=random.Random(20261011)
for h in (4,5,6):
    colors=[[(i,h+i+d) for i in range(h-d)] for d in range(h)]
    inputs=[]
    for _ in range(40):
        x=list(range(2*h));rng.shuffle(x);inputs.append(x)
    results.append(check_graph(list(range(h)),list(range(h,2*h)),colors,inputs))
# Exact identities used by analytic harmonic and exponential proofs.
for d in range(1,33):
    assert sum(H[:d],F(0))/d==H[d]-1
    for z in (2,3,4): assert F(z,d)*sum((record(s,z) for s in range(d)),F(0))==record(d,z)
print(json.dumps(dict(all_checks_passed=True,cases=results,totals={key:sum(r[key] for r in results) for key in ('inputs','states','transitions','vertex_checks')})))
