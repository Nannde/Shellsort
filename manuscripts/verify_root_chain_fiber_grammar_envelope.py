"""Full-fiber / all-partition independent audit for the 509 positive theorem."""
from collections import defaultdict
from functools import lru_cache
from itertools import permutations,product
from pathlib import Path
from random import Random
from fractions import Fraction
import json
from scratch_root_chain_fiber_grammar_envelope import (
    complete_pass,canonical_lift,grammar_envelope)
from scratch_root_coherent_word_grammar_potential import grammar_envelope as old_envelope


def literal_pass(x,g):
    y=list(x);W=C=B=0
    for i in range(g,len(y)):
        a=y[i];j=i;B+=1
        while j>=g:
            C+=1
            if y[j-g]<a:break
            y[j]=y[j-g];j-=g;W+=1
        y[j]=a
    return tuple(y),W,C,B


def run(x,Q):
    W=C=B=0;x=tuple(x)
    for g in Q:
        x,w,c,b=literal_pass(x,g);W+=w;C+=c;B+=b
    return dict(output=x,W=W,C=C,B=B)


def inv(x):return sum(x[i]>x[j] for i in range(len(x)) for j in range(i+1,len(x)))


def dist(x,y):
    return sum((x[i]-x[j])*(y[i]-y[j])<0 for i in range(len(x)) for j in range(i+1,len(x)))


def fibers(z,g):
    choices=[tuple(permutations(z[r::g])) for r in range(min(g,len(z)))]
    for values in product(*choices):
        out=list(z)
        for r,v in enumerate(values):out[r::g]=v
        yield tuple(out)


def compositions(n,g):
    if n==0:
        yield ();return
    for a in range(1,min(n,g)+1):
        for rest in compositions(n-a,g):yield (a,)+rest


@lru_cache(None)
def complete_grammar(n,Q):
    """All free splits, all bounded compositions, factorial full chain fibers."""
    if n==1 or not Q:return {tuple(range(n)):0}
    g=Q[0]
    if g>=n:return complete_grammar(n,Q[1:])
    out={tuple(range(n)):0}
    for h in range(1,n):
        for a,wa in complete_grammar(h,Q).items():
            for b,wb in complete_grammar(n-h,Q).items():
                y=a+tuple(h+r for r in b);w=wa+wb
                assert y not in out or out[y]==w;out[y]=w
    for lengths in compositions(n,g):
        options=[tuple(complete_grammar(a,Q[1:]).items()) for a in lengths]
        for children in product(*options):
            z=[];offset=0;future=0
            for length,(a,fee) in zip(lengths,children):
                z.extend(offset+r for r in a);offset+=length;future+=fee
            z=tuple(z)
            for y in fibers(z,g):
                actual,w,_,_=literal_pass(y,g);assert actual==z
                total=w+future
                assert y not in out or out[y]==total;out[y]=total
    return out


def main():
    rng=Random(50920261016)
    count=dict(ordinaryPassCrosschecks=0,canonicalCostIsometries=0,
               allFiberTransportMinima=0,weightedMoveComparisonMinima=0,
               originalInputUniformPushforwards=0,grammarWords=0,
               completeReferenceReplays=0,completeGrammarMinima=0,
               actualBellmanSteps=0,oldGrammarDominations=0,
               paidOriginalPrefixes=0,positiveTerminalRefunds=0,
               stateLimitUnknowns=0,retainedOrderBoundaryChecks=0,
               exactOriginalComparisonMeans=0,sharpDistancePriceChecks=0)
    # Complete fiber minima, including exact C and weighted C+W; all arithmetic
    # integer, lambda >= a+b so no floating/empirical convexity inference.
    for n in range(1,7):
        allinputs=tuple(permutations(range(n)))
        for g in range(1,n+2):
            grouped=defaultdict(list)
            for x in allinputs:
                z,w,c,b=literal_pass(x,g)
                assert (z,w,c,b)==complete_pass(x,g)
                grouped[z].append((x,w,c));count['ordinaryPassCrosschecks']+=1
            targets=list(grouped)
            if n>=5 and len(targets)>25:targets=rng.sample(targets,25)
            sources=list(allinputs) if n<=4 else rng.sample(allinputs,min(15,len(allinputs)))
            for z in targets:
                for x in sources:
                    out,w,c,b=literal_pass(x,g);y=canonical_lift(x,z,g)
                    yy,wy,cy,by=literal_pass(y,g)
                    assert yy==z and w==wy and c==cy and b==by
                    assert dist(x,y)==dist(out,z)
                    count['canonicalCostIsometries']+=1
                    for a,beta,lam in ((1,0,1),(0,1,1),(1,1,2),(2,3,7)):
                        target=a*w+beta*c+lam*dist(out,z)
                        actual=min(a*wy+beta*cy+lam*dist(x,yy) for yy,wy,cy in grouped[z])
                        assert target==actual
                        count['allFiberTransportMinima']+=1
                        count['weightedMoveComparisonMinima']+=beta>0
            # The one-pass ORIGINAL uniform law really pushes to uniform Fix(g);
            # this is NOT reused for an arbitrary multi-pass output image.
            sizes={len(v) for v in grouped.values()};assert len(sizes)==1
            lengths=[len(range(r,n,g)) for r in range(min(g,n))]
            # Exact rational record expectation, including roots and uneven
            # chains. No pass-entry law reset is involved.
            harmonic=sum((sum((Fraction(1,j) for j in range(1,a+1)),Fraction(0))
                          for a in lengths),Fraction(0))
            expectedC=Fraction(sum(a*(a-1) for a in lengths),4)+n-harmonic
            assert sum(literal_pass(x,g)[2] for x in allinputs)==len(allinputs)*expectedC
            assert Fraction(sum(literal_pass(x,g)[1] for x in allinputs),len(allinputs))==Fraction(sum(a*(a-1) for a in lengths),4)
            count['exactOriginalComparisonMeans']+=1
            # Deterministic target price p(z)=Inv(z) suffices to check the
            # exact mean paid-prefix identity without a new sampling law.
            if n<=4:
                target=tuple(sorted(grouped)[:min(4,len(grouped))])
                lhs=sum(literal_pass(x,g)[1]+min(inv(z)+dist(literal_pass(x,g)[0],z) for z in target)
                        for x in allinputs)
                meanW=sum(literal_pass(x,g)[1] for x in allinputs)
                targetsum=sum(min(inv(z)+dist(u,z) for z in target) for u in grouped)
                assert lhs==meanW+next(iter(sizes))*targetsum
                count['originalInputUniformPushforwards']+=1
    for n in range(2,7):
        words=[(),(1,), (n-1,1),(max(1,n//4),1), (n+1,2,1,2)]
        words.extend(tuple(rng.randrange(1,n+3) for _ in range(rng.randrange(1,5))) for _ in range(10))
        for Q in dict.fromkeys(words):
            refs=complete_grammar(n,Q)
            for y,w in refs.items():
                actual=run(y,Q);assert actual['W']==w and actual['output']==tuple(range(n))
                if Q:
                    nextstate,paid,_,_=literal_pass(y,Q[0])
                    future=complete_grammar(n,Q[1:])
                    assert nextstate in future and future[nextstate]==w-paid
                count['completeReferenceReplays']+=1
            inputs=list(permutations(range(n))) if n<=3 else [tuple(rng.sample(range(n),n)) for _ in range(12)]
            for x in inputs:
                exact=min(w+dist(x,y) for y,w in refs.items())
                found=grammar_envelope(x,Q);assert found['value']==exact
                assert found['reference'] in refs and refs[found['reference']]==found['reference_moves']
                old=old_envelope(x,Q);assert found['value']<=old['value']
                count['oldGrammarDominations']+=1
                actual=run(x,Q);refund=inv(actual['output'])
                assert actual['W']+refund<=exact
                assert actual['W']+actual['C']+actual['B']<=2*(exact-refund)+2*actual['B']
                count['positiveTerminalRefunds']+=refund>0
                count['completeGrammarMinima']+=1
                if Q:
                    out,w,_,_=literal_pass(x,Q[0]);nextv=grammar_envelope(out,Q[1:])
                    assert w+nextv['value']<=exact
                    count['actualBellmanSteps']+=1
            count['grammarWords']+=1
    for n in range(7,17):
        for _ in range(18):
            x=tuple(rng.sample(range(n),n));Q=tuple(rng.randrange(1,n+3) for _ in range(rng.randrange(1,6)))
            found=grammar_envelope(x,Q);old=old_envelope(x,Q)
            assert found['status']=='EXACT_FULL_CHAIN_GRAMMAR_ENVELOPE'
            assert found['value']<=old['value'];count['oldGrammarDominations']+=1
            actual=run(x,Q);ref=run(found['reference'],Q)
            assert ref['W']==found['reference_moves'] and ref['output']==tuple(range(n))
            assert actual['W']+inv(actual['output'])<=found['value']
            out,w,_,_=literal_pass(x,Q[0]);future=grammar_envelope(out,Q[1:])
            assert w+future['value']<=found['value'];count['actualBellmanSteps']+=1
            P=tuple(rng.randrange(1,n) for _ in range(4));paid=run(x,P)
            entry=grammar_envelope(paid['output'],Q);whole=run(x,P+Q)
            assert whole['W']<=paid['W']+entry['value']-inv(whole['output'])
            assert whole['W']+whole['C']+whole['B']<=paid['W']+paid['C']+paid['B']+2*(entry['value']-inv(whole['output']))+2*actual['B']
            count['paidOriginalPrefixes']+=1
    fixtures=[]
    for g in (1,2,3,4,6,8,12,16):
        n=4*g;x=tuple((3-u)*g+r for u in range(4) for r in range(g));Q=(g,1)
        old=old_envelope(x,Q);new=grammar_envelope(x,Q);actual=run(x,Q)
        assert old['value']>=2*g*g+2*g and new['value']==6*g
        assert actual['W']==6*g and actual['C']==10*g-1 and actual['B']==7*g-1
        assert actual['W']+actual['C']+actual['B']==23*g-2
        assert actual['output']==tuple(range(n))
        fixtures.append(dict(n=n,g=g,oldPotential=old['value'],newPotential=new['value'],
                             moves=actual['W'],comparisons=actual['C'],scans=actual['B']))
    # Canonical lift does NOT silently retain an additional old sortedness.
    x=(2,0,3,1);z=(1,0,2,3);g=3;y=canonical_lift(x,z,g)
    assert all(x[i]<x[i+2] and z[i]<z[i+2] for i in range(2))
    assert y==(3,0,2,1) and y[0]>y[2]
    count['retainedOrderBoundaryChecks']+=1
    # A leading smaller key makes the adjacent-rank inversion change BOTH
    # W and C by one. A two-key example would not change actual C.
    for a,beta,lam in ((1,0,0),(0,1,0),(1,1,1)):
        x=(0,2,1);z=(0,1,2);right=a+3*beta
        left=min(a*literal_pass(y,1)[1]+beta*literal_pass(y,1)[2]+lam*dist(x,y)
                 for y in permutations(range(3)))
        assert left<right;count['sharpDistancePriceChecks']+=1
    for x,g,z in (((1,0),1,(1,0)),):
        rejected=False
        try:canonical_lift(x,z,g)
        except ValueError:rejected=True
        assert rejected
    unknown=grammar_envelope(tuple(reversed(range(9))),(2,1),state_limit=1)
    assert unknown['status']=='UNKNOWN' and unknown['value'] is None and unknown['reference'] is None
    count['stateLimitUnknowns']+=1
    data=dict(status='passed',**count,infiniteFourRowReversalFixtures=fixtures,
              scope='exact long-chain transport and expanded same-word envelope, final matching open')
    Path('scratch-root-chain-fiber-grammar-envelope-audit.json').write_text(
        json.dumps(data,ensure_ascii=False,indent=2),encoding='utf8')
    print(json.dumps(data,ensure_ascii=False))


if __name__=='__main__':main()
