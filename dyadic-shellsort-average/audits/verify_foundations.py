"""New exact foundation audit; no old checker imports and no floating DFT.

Exact integer autocorrelation tests the character-orthogonality Parseval
identity. It is finite evidence, not a proof of the external large sieve.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations,product
from pathlib import Path
import importlib.util
import json

ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('impl',ROOT/'implementation'/'dyadic.py')
impl=importlib.util.module_from_spec(spec);spec.loader.exec_module(impl)


def inv(x):return sum(a>b for i,a in enumerate(x) for b in x[i+1:])
def energy(x):return sum((i-a)**2 for i,a in enumerate(x))
def foot(x):return sum(abs(i-a) for i,a in enumerate(x))
def sortgap(x,g):
    a=list(x)
    for r in range(min(g,len(a))):a[r::g]=sorted(a[r::g])
    return a


def main():
    c=Counter()
    for n in range(1,10):
        for y in product((0,1),repeat=n):
            M=inv(y);z=y.count(0)
            f={i-z:int(v==0)-int(i<z) for i,v in enumerate(y)}
            f={i:v for i,v in f.items() if v}
            assert sum(f.values())==0 and sum(i*v for i,v in f.items())==M
            assert sum(abs(i)*abs(v) for i,v in f.items())==M
            m=sum(v==1 for v in f.values());assert m*m<=M
            for g in range(1,n+3):
                out=sortgap(y,g);I=sum(inv(y[r::g]) for r in range(min(g,n)))
                assert M-inv(out)==g*I
                c['descent_identities']+=1
                for ell in range(1,n+3):
                    assert sum(out[i]>out[i+ell] for i in range(n-ell))<=sum(y[i]>y[i+ell] for i in range(n-ell))
                    # Lemma 3.1 (padding proof): extend by 0 on the left and 1 on the right;
                    # per residue class, sum(a-b) is invariant under sorting and the
                    # sorted step sequences give exactly (sum(a-b))_+.
                    pad=g*(n+ell+2)
                    Y=[0]*pad+list(y)+[1]*pad;Z=[0]*pad+list(out)+[1]*pad
                    total_before=total_after=0
                    for r in range(g):
                        idx=range(r,len(Y)-ell,g)
                        before=[Y[i]-Y[i+ell] for i in idx];after=[Z[i]-Z[i+ell] for i in idx]
                        assert sum(before)==sum(after)
                        assert sum(max(d,0) for d in after)==max(sum(after),0)
                        total_before+=sum(max(d,0) for d in before);total_after+=sum(max(d,0) for d in after)
                        c['padded_chain_cases']+=1
                    assert total_before==sum(y[i]>y[i+ell] for i in range(n-ell))
                    assert total_after==sum(out[i]>out[i+ell] for i in range(n-ell))
                b=[sum(v for i,v in f.items() if i%g==r) for r in range(g)]
                linear=sum((F(r)-F(g,2))*b[r] for r in range(g))
                assert inv(out)==F(g,2)*sum(v*v for v in b)+linear
                assert abs(linear)<=g*m
                # (4.3): |l_g| <= (g/sqrt2) sqrt(A_g), checked exactly as l_g^2 <= (g^2/2) A_g;
                # (4.3a) for zeta = 1/16 and 1/4096.
                Ag=F(g,2)*sum(v*v for v in b)
                assert linear*linear<=F(g*g,2)*Ag
                for zeta in (F(1,16),F(1,4096)):
                    assert (1-zeta)*Ag-F(g*g)/(8*zeta)<=inv(out)<=(1+zeta)*Ag+F(g*g)/(8*zeta)
                c['sqrt_A_linear_bounds']+=1
                # Exact zero/nonzero character sum after expanding |F|².
                orthogonal=sum(v*w*(g-1 if (i-j)%g==0 else -1) for i,v in f.items() for j,w in f.items())
                assert orthogonal==g*sum(v*v for v in b)
                c['exact_residue_parseval']+=1
    for n in range(2,8):
        for x in permutations(range(n)):
            assert 2*sum(inv([int(a>=t) for a in x]) for t in range(1,n))==energy(x)
            a=list(x)
            while a!=sorted(a):
                i=next(i for i,v in enumerate(a) if i!=v);j=a.index(i);value=a[i]
                oldI,oldF=inv(a),foot(a)
                middle=sum(i<v<value for v in a[i+1:j])
                a[i],a[j]=a[j],a[i]
                assert oldI-inv(a)==1+2*middle<=oldF-foot(a)==2*min(value-i,j-i)
                c['footrule_fix_steps']+=1
            for g in range(1,n):
                out=sortgap(x,g);W=sum(inv(x[r::g]) for r in range(g))
                # Lemma 3.5 (chain footrule): g*W <= sum_v |i(v)-j(v)| <= foot(x)+foot(out).
                before={v:i for i,v in enumerate(x)};after={v:i for i,v in enumerate(out)}
                moved=sum(abs(before[v]-after[v]) for v in range(n))
                assert g*W<=moved<=foot(x)+foot(out) and (g*W)**2<=4*n*energy(x)
                assert energy(out)<=energy(x)
                for t in range(1,n):assert [int(v>=t) for v in out]==sortgap([int(v>=t) for v in x],g)
                c['permutation_passes']+=1
    for q in range(3,40,2):
        C=q*q-1;held={0}
        for i in range(C+q+3):
            if i>=q and i-q in held:held.add(i)
            if i>=q+2 and i-q-2 in held:held.add(i)
        assert C-1 not in held and all(i in held for i in range(C,C+q+3))
        c['exact_conductors']+=1
    # Same-entry adjacent-pair descent with actual nontrivial binary states.
    # First check small complete populations, then deterministic longer shapes.
    pair_inputs=[]
    for n in range(2,11):pair_inputs.extend(product((0,1),repeat=n))
    for n in (24,49,80,121):
        for cut in range(1,n):
            pair_inputs.append(tuple([1]*cut+[0]*(n-cut)))
            pair_inputs.append(tuple(int((i*7+cut)%11<5) for i in range(n)))
    for y in pair_inputs:
        n=len(y);M=inv(y)
        for q in range(3,min(16,n-2),2):
            first=sortgap(y,q);last=sortgap(first,q+2)
            Dq=M-inv(first);Dr=M-inv(sortgap(y,q+2))
            assert Dq+Dr>=M-inv(last)
            assert inv(last)<=(q*q-1)**2//4
            c['actual_adjacent_pair_histories']+=1
        for T in range(4,min(12,n//2)+1,2):
            G=list(range(T+1,2*T,2))
            drop=F(sum(M-inv(sortgap(y,q)) for q in G),len(G))
            assert drop>=(F(1,2)-F(1,T))*(M-4*T**4)
            c['actual_reference_drifts']+=1
    # Tagged duplicate keys: compare values AND tie identities at every call.
    for n in range(2,8):
        for values in product(range(3),repeat=n):
            original=list(zip(values,range(n)))
            for word in [[1],[n-1,1],list(range(n-1,0,-1))]:
                a,left=impl.sort_count(original,word,False,lambda x,y:x[0]<y[0],True)
                b,right=impl.sort_count(original,word,True,lambda x,y:x[0]<y[0],True)
                assert a==b and left['comparison_trace']==right['comparison_trace']
                assert all(left[key]==right[key] for key in ('W','C','B','Z','F','R'))
                assert left['source_object_transfers']-right['source_object_transfers']==2*left['Z']
                c['duplicate_key_trace_histories']+=1
    result=dict(status='PASS',counts=dict(c),scope='exact finite fundamentals and logical traces; universal proofs are in documents, external large sieve not finite-tested')
    (ROOT/'audits'/'foundations-results.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result))


if __name__=='__main__':main()
