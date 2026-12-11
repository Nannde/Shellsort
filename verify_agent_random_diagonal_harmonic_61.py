"""Exact conditional drift audit, with coupled simultaneous color rounds."""
import itertools,json,random
from fractions import Fraction
from pathlib import Path
from verify_agent_multigeneration_lane_router_61 import tracepass

HARM=[Fraction()]
for k in range(1,65):HARM.append(HARM[-1]+Fraction(1,k))


def f(D,z):
    ans=Fraction(1)
    for k in range(1,D+1):ans*=1+Fraction(z-1,k)
    return ans


def macro(H):return [[(i,H+i+d) for i in range(H-d)] for d in range(H)]


def roundpass(x,edges):
    y=list(x);success=[]
    assert len({a for a,b in edges})==len(edges)==len({b for a,b in edges})
    for a,b in edges:
        if y[a]>y[b]:y[a],y[b]=y[b],y[a];success.append((a,b))
    return y,success


def inversions(x,rounds,remaining,p,q):
    left=[[] for _ in range(p)];right=[[] for _ in range(q)]
    for c in remaining:
        for a,b in rounds[c]:
            if x[a]>x[b]:left[a].append((c,b));right[b-p].append((c,a))
    return left,right


def conditional_check(x,rounds,remaining,p,q):
    left,right=inversions(x,rounds,remaining,p,q);R=len(remaining)
    assert R
    sumsL=[Fraction() for _ in range(p)];sumsR=[Fraction() for _ in range(q)]
    countsL=[0]*p;countsR=[0]*q
    mgfL={z:[Fraction() for _ in range(p)] for z in (2,3)}
    mgfR={z:[Fraction() for _ in range(q)] for z in (2,3)}
    for c in remaining:
        y,success=roundpass(x,rounds[c]);after=[d for d in remaining if d!=c]
        newL,newR=inversions(y,rounds,after,p,q)
        successL={a:b for a,b in success};successR={b-p:a for a,b in success}
        for i,partners in enumerate(left):
            D=len(partners);Dn=len(newL[i]);assert Dn<=D
            s=int(i in successL)
            if s:
                ordered=sorted((b for _,b in partners),key=lambda b:x[b])
                rank=ordered.index(successL[i])+1
                assert Dn<=rank-1
            sumsL[i]+=HARM[Dn];countsL[i]+=s
            for z in (2,3):mgfL[z][i]+=z**s*f(Dn,z)
        for k,partners in enumerate(right):
            D=len(partners);Dn=len(newR[k]);assert Dn<=D
            s=int(k in successR)
            if s:
                ordered=sorted((a for _,a in partners),key=lambda a:x[a])
                rank=ordered.index(successR[k])+1
                assert Dn<=D-rank
            sumsR[k]+=HARM[Dn];countsR[k]+=s
            for z in (2,3):mgfR[z][k]+=z**s*f(Dn,z)
    for i,partners in enumerate(left):
        D=len(partners)
        assert countsL[i]==D and sumsL[i]<=R*HARM[D]-D
        for z in (2,3):assert mgfL[z][i]<=R*f(D,z)
    for k,partners in enumerate(right):
        D=len(partners)
        assert countsR[k]==D and sumsR[k]<=R*HARM[D]-D
        for z in (2,3):assert mgfR[z][k]<=R*f(D,z)


def fullcost(x,rounds,order,p):
    x=list(x);counts=[0]*p
    for c in order:
        x,success=roundpass(x,rounds[c])
        for a,b in success:counts[a]+=1
    return sum(counts),counts


def main():
    drift=generic=inputs=actual=0;rng=random.Random(61195)
    for D in range(1,65):
        assert sum(HARM[:D],Fraction())==D*(HARM[D]-1)
        for z in (2,3):assert f(D,z)==Fraction(z,D)*sum((f(r,z) for r in range(D)),Fraction())
    for H in (1,2,3):
        rounds=macro(H)
        for x in itertools.permutations(range(2*H)):
            for mask in range(1,1<<H):
                remaining=[c for c in range(H) if mask>>c&1]
                conditional_check(x,rounds,remaining,H,H);drift+=1
    for H in (4,8,16):
        for _ in range(40):
            x=list(range(2*H));rng.shuffle(x);rounds=macro(H)
            remaining=rng.sample(range(H),rng.randint(1,H))
            conditional_check(x,rounds,remaining,H,H);drift+=1
    for p in range(1,5):
        for q in range(1,5):
            C=max(p,q)
            for _ in range(12):
                rounds=[[] for _ in range(C)]
                for a in range(p):
                    for b in range(q):
                        if rng.randrange(3):rounds[(a+b)%C].append((a,p+b))
                x=list(range(p+q));rng.shuffle(x)
                remaining=rng.sample(range(C),rng.randint(1,C))
                conditional_check(x,rounds,remaining,p,q);generic+=1
    for H in range(1,6):
        rounds=macro(H);orders=list(itertools.permutations(range(H)))
        candidates=set()
        if H<=3:candidates.update(itertools.permutations(range(2*H)))
        else:
            candidates.add(tuple(range(H,2*H))+tuple(range(H)))
            candidates.add(tuple(range(2*H-1,0,-2))+tuple(range(2*H-2,-1,-2)))
            for _ in range(18):
                x=list(range(2*H));rng.shuffle(x);candidates.add(tuple(x))
        for x in candidates:
            left,right=inversions(x,rounds,list(range(H)),H,H)
            B=min(sum((HARM[len(v)] for v in left),Fraction()),sum((HARM[len(v)] for v in right),Fraction()))
            total=0;mgf=[0]*H
            for order in orders:
                w,counts=fullcost(x,rounds,order,H);total+=w
                for i,s in enumerate(counts):mgf[i]+=2**s
            assert Fraction(total,len(orders))<=B
            for i in range(H):assert Fraction(mgf[i],len(orders))<=f(len(left[i]),2)
            inputs+=1
    for H in (2,4,8):
        x=list(range(2*H));rng.shuffle(x)
        for c in range(H):
            y,z=tracepass(x,H+c);r,s=roundpass(x,macro(H)[c])
            assert y==r and z['w']==len(s);actual+=1
    result=dict(exact_conditional_macro_states=drift,proper_colored_graph_conditional_states=generic,
                exact_fixed_input_order_expectations=inputs,actual_complete_insertion_checks=actual,
                harmonic_and_mgf_identity_sizes=64,all_checks_passed=True)
    Path('scratch-agent-random-diagonal-harmonic-audit-61.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(result))

if __name__=='__main__':main()
