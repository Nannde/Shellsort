"""Independent periodic whole words, literal finite histories and core pairs.

No candidate, affine kernel, discovery driver or registered verifier imported.
Universal finite lower comes from the analytic all-time numerical-core proof.
"""
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import hashlib
import json
import random


def candidate_word(n):
    H=(n-1).bit_length();K=1
    while 1<<K<H+2:K+=1
    R=(H+K-1)//K;rng=random.Random(332061+n*1000003);gaps={1}
    for j in range(H):
        m=1<<(H-j)
        for q in [m,m-1]:
            if 0<q<n:gaps.add(q)
        if j%K:continue
        width=m//2;count=min(R,width)
        for t in range(count):
            q=rng.randrange(width+t*width//count,width+(t+1)*width//count)
            if q<n:gaps.add(q)
    return sorted(gaps,reverse=True),H,K,R


def slopes_for(H,K):
    selected=[(1<<(H-j))-1 for j in range(K,H//2+1,K)]
    slopes={};A=0
    for q in reversed(selected):
        A=2*q-A;slopes[q]=A
        assert q<A<=2*q and A%2==0
    return selected,slopes,A


def direct(v,q):
    d=len(v)
    if all(q+v[(r+q)%d]-v[r]>0 for r in range(d)):
        return v[:],0
    length=d//gcd(d,q);P=length*q;out=[None]*d;W=0
    for root in range(gcd(d,q)):
        residues=[(root+j*q)%d for j in range(length)]
        y=[v[r]+j*q for j,r in enumerate(residues)]
        for i in range(length):
            for j in range(i+1,length):W+=abs((y[j]-y[i])//P)
        phase=sorted(z%P for z in y)
        assert len(set(phase))==length
        mass=sum(y)-sum(phase);assert mass%P==0
        common,rotation=divmod(mass//P,length)
        order=phase[rotation:]+[z+P for z in phase[:rotation]]
        for j,r in enumerate(residues):out[r]=order[j]+common*P-j*q
    assert sum(out)==sum(v)==0
    return out,W


def ramp(A,d):return [A*(2*a-(d-1))//2 for a in range(d)]


def roots_in_interval(lo,hi,residue,d):
    first=lo+(residue-lo)%d
    return max(0,1+(hi-1-first)//d)


def main():
    root=Path(__file__).resolve().parent
    periodic_path=root/'scratch-root-burst-coherent-sawtooth-probe.json'
    pdata=json.loads(periodic_path.read_text())
    periodic_passes=periodic_selected=symbolic_stages=symbolic_gap_checks=0
    periodic_rows=[];symbolic_rows=[]
    for c in pdata:
        n=int(c['n']);word,H,K,R=candidate_word(n);d=1<<(K-3)
        assert word==list(map(int,c['word'])) and d==c['d']
        selected,slopes,A=slopes_for(H,K)
        assert selected==list(map(int,c['selected'])) and str(A)==c['initialSlope']
        v=ramp(A,d);total=0
        for q,expected in zip(word,c['perPassMoves']):
            before=v[:];v,w=direct(v,q)
            assert w==int(expected)
            if q in slopes:
                assert before==ramp(slopes[q],d) and v==ramp(2*q-slopes[q],d)
                assert w==d*(d-1)//2;periodic_selected+=1
            else:assert v==before and w==0
            total+=w;periodic_passes+=1
        assert v==[0]*d and F(total,d)==F(c['periodicMovesPerN'])
        periodic_rows.append(dict(H=H,d=d,selected=len(selected),completePasses=len(word),periodicMovesPerN=str(F(total,d))))
        print(json.dumps(periodic_rows[-1]),flush=True)
    # Actual arbitrary-N sample choices are independently reconstructed and
    # every original gap's inactivity/selected fold verified arithmetically.
    for H in [64,65,127,128,129,255,256,257,511,512,1024]:
        for n in [1<<H,(1<<(H-1))+1]:
            word,_,K,R=candidate_word(n);d=1<<(K-3)
            selected,slopes,A=slopes_for(H,K);J=len(selected);Vbar=1<<(H-3)
            assert max(map(abs,ramp(A,d)))<=Vbar and 4*Vbar<n
            assert n>=8*d and J>=F(H,4*K)
            total_protected=0;current=A
            for q in word:
                if q in slopes:
                    assert current==slopes[q] and q%d==d-1
                    counts=[]
                    for a,v in enumerate(ramp(current,d)):
                        keyres=(a+v)%d
                        count=roots_in_interval(2*Vbar,n-Vbar,keyres,d)
                        assert count>=F(n,8*d)
                        assert a*(current-q)<=d*selected[0]<Vbar
                        counts.append(count*a)
                    protected=sum(counts)
                    assert protected>=F(n*(d-1),16)>=F(n*d,32)>=F(n*H,256)
                    total_protected+=protected;current=2*q-current;symbolic_stages+=1
                else:
                    # Check the EXACT minimum q increment of the ramp,
                    # rather than omit the sampled gap or fit a float mode.
                    s=q%d
                    minimum=q+current*(s-d) if s else q
                    assert minimum>0
                symbolic_gap_checks+=1
            assert current==0
            lower=F(n*H*H,1024*K);scan=sum(n-q for q in word)
            assert total_protected>=lower and lower/scan>=F(K,6144)
            symbolic_rows.append(dict(H=H,n=str(n),d=d,J=J,
                                      exactProtectedWholeWordPairs=str(total_protected),
                                      protectedPairsToScans=str(F(total_protected,scan))))
    # Independent literal ordinary insertion replay of ALL finite runner
    # datasets; original raw numerical labels and entire gap word are retained.
    finite_path=root/'scratch-root-coherent-sawtooth-finite-probe.json'
    fdata=json.loads(finite_path.read_text())
    finite_passes=core_coords=pair_coords=literal_moves=literal_comparisons=0;finite_rows=[]
    for c in fdata:
        n=c['n'];word,H,K,R=candidate_word(n);d=1<<(K-3);Vbar=1<<(H-3)
        assert word==c['word'] and (H,K,d,Vbar)==(c['H'],c['K'],c['d'],c['Vbar'])
        selected,slopes,A=slopes_for(H,K);current=A
        assert A==c['initialSlope']
        finite=[i+ramp(A,d)[i%d] for i in range(n)]
        W=C=0;protected_total=0
        def key_positions(array):
            out=[-1]*(n+2*Vbar)
            for i,x in enumerate(array):out[x+Vbar]=i
            return out
        positions=key_positions(finite)
        for q,expectw,expectc,expectprotected in zip(word,c['passMoves'],c['passComparisons'],c['protectedPassMoves']):
            protected=0
            if q in slopes:
                assert current==slopes[q]
                physical=[None]*d
                for a,v in enumerate(ramp(current,d)):physical[(a+v)%d]=a
                for key in range(2*Vbar,n-Vbar):
                    a=physical[key%d]
                    for k in range(1,a+1):
                        other=key-k*(current-q)
                        assert Vbar<=other<n-Vbar
                        assert positions[other+Vbar]==positions[key+Vbar]+k*q
                        protected+=1;pair_coords+=1
            w=comp=0
            for i in range(q,n):
                key=finite[i];j=i
                while j>=q:
                    comp+=1
                    if finite[j-q]<key:break
                    finite[j]=finite[j-q];j-=q;w+=1
                finite[j]=key
            assert (w,comp,protected)==(expectw,expectc,expectprotected)
            assert w>=protected and comp>=w
            if q in slopes:current=2*q-current
            positions=key_positions(finite)
            u=[None]*d
            for a,v in enumerate(ramp(current,d)):u[(a+v)%d]=-v
            for key in range(Vbar,n-Vbar):
                assert positions[key+Vbar]==key+u[key%d]
                core_coords+=1
            W+=w;C+=comp;protected_total+=protected;finite_passes+=1
        assert current==0 and finite==sorted(finite)
        assert (W,C,protected_total)==(c['moves'],c['comparisons'],c['protectedMoves'])
        literal_moves+=W;literal_comparisons+=C
        finite_rows.append(dict(n=n,H=H,d=d,J=len(selected),moves=W,comparisons=C,protectedPairs=protected_total))
        print(json.dumps(finite_rows[-1]),flush=True)
    audit=dict(scope='One-source actual whole-word lower for the burst architecture; unrestricted optimum remains unresolved.',
               completeIndependentPeriodicHistories=len(periodic_rows),independentPeriodicPasses=periodic_passes,
               independentSelectedPeriodicPasses=periodic_selected,
               arbitraryNSymbolicSchedules=len(symbolic_rows),sameSourceSymbolicSelectedStages=symbolic_stages,
               allOriginalGapSymbolicChecks=symbolic_gap_checks,
               completeLiteralFiniteHistories=len(finite_rows),literalFinitePasses=finite_passes,
               literalInsertionMoves=literal_moves,literalKeyComparisons=literal_comparisons,
               directCentralOriginalKeyCoordinates=core_coords,protectedActualInversionPairChecks=pair_coords,
               periodicRows=periodic_rows,symbolicRows=symbolic_rows,finiteRows=finite_rows,
               wholeWordLower='N*H^2/(1024*K)',ratioToScansLower='K/6144',
               periodicDataSHA256=hashlib.sha256(periodic_path.read_bytes()).hexdigest(),
               finiteDataSHA256=hashlib.sha256(finite_path.read_bytes()).hexdigest())
    (root/'scratch-root-burst-coherent-sawtooth-lower-audit.json').write_text(json.dumps(audit,indent=2),encoding='utf-8')
    print(json.dumps({k:v for k,v in audit.items() if k not in ['periodicRows','symbolicRows','finiteRows']}),flush=True)


if __name__=='__main__':main()
