"""Independent grammar enumeration / complete insertion / cross-scale audit.

Frozen earlier verifiers are not run. Whole-word reference witnesses are
replayed by standard insertion, not by the analysis network defining masks.
"""
from collections import Counter
from functools import lru_cache
from itertools import permutations
from math import comb
from pathlib import Path
from random import Random
import json
from scratch_root_coherent_word_grammar_potential import (
    grammar_envelope,sparse_word,sparse_forest_potential,sparse_bits,
    decode_sparse,binary_forest,matching_pass,standardize)


def literal_pass(x,g):
    out=list(x);W=C=B=0
    for i in range(g,len(x)):
        a=out[i];j=i;B+=1
        while j>=g:
            C+=1
            if out[j-g]<a:break
            out[j]=out[j-g];j-=g;W+=1
        out[j]=a
    return tuple(out),W,C,B


def run(x,Q):
    W=C=B=0;x=tuple(x)
    for g in Q:
        x,w,c,b=literal_pass(x,g);W+=w;C+=c;B+=b
    return dict(output=x,W=W,C=C,B=B)


def inv(x):return sum(x[i]>x[j] for i in range(len(x)) for j in range(i+1,len(x)))


def dist(x,y):
    return sum((x[i]-x[j])*(y[i]-y[j])<0 for i in range(len(x)) for j in range(i+1,len(x)))


@lru_cache(None)
def complete_grammar(n,Q):
    """Enumerates ALL masks, ALL splits; no greedy-optimization assumption."""
    if n==1 or not Q:return {tuple(range(n)):0}
    g=Q[0]
    if g>=n:return complete_grammar(n,Q[1:])
    out={tuple(range(n)):0}
    for h in range(1,n):
        for a,wa in complete_grammar(h,Q).items():
            for b,wb in complete_grammar(n-h,Q).items():
                y=a+tuple(h+r for r in b);W=wa+wb
                assert y not in out or out[y]==W
                out[y]=W
    if 2*g>=n:
        for h in range(n-g,g+1):
            for a,wa in complete_grammar(h,Q[1:]).items():
                for b,wb in complete_grammar(n-h,Q[1:]).items():
                    z=a+tuple(h+r for r in b)
                    for mask in range(1<<(n-g)):
                        y=list(z)
                        for i in range(n-g):
                            if mask>>i&1:y[i],y[i+g]=y[i+g],y[i]
                        y=tuple(y);W=wa+wb+mask.bit_count()
                        assert y not in out or out[y]==W
                        out[y]=W
    return out


def forest_refs(n,stage=0):
    from scratch_root_coherent_word_grammar_potential import sparse_components
    blocks=sparse_components(n,stage);out={():0}
    for s,m in blocks:
        nxt={}
        for left,w in out.items():
            for code in range(1<<sparse_bits(m)):
                y=left+tuple(s+a for a in decode_sparse(m,code))
                assert y not in nxt
                nxt[y]=w+code.bit_count()
        out=nxt
    return out


def main():
    rng=Random(50820261016)
    count=dict(completeGrammarWords=0,completeGrammarReferenceReplays=0,
               grammarExactMinima=0,grammarActualBellmanSteps=0,
               greedyMaskOptima=0,sparseTemplateCodes=0,sparseInjectiveClasses=0,
               forestExactMinima=0,forestStageBellmanSteps=0,
               wholeWordRefundLedgers=0,nonzeroTerminalRefunds=0,
               arbitraryLengthForests=0,referenceWitnessReplays=0,
               paidPrefixTransfers=0,unknownBoundaries=0,
               strictGrammarImprovements=0,strictForestImprovements=0)
    # Enumerate complete small grammar, not only optimizers returned by code.
    words=[]
    for n in range(1,8):
        samples=[(),(1,),sparse_word(n),(n+2,1,n+1,1)]
        samples.extend(tuple(rng.randrange(1,n+3) for _ in range(rng.randrange(1,6)))
                       for _ in range(15))
        for Q in dict.fromkeys(samples):
            refs=complete_grammar(n,Q);suffix=complete_grammar(n,Q[1:]) if Q else None
            for y,w in refs.items():
                literal=run(y,Q)
                assert literal['output']==tuple(range(n)) and literal['W']==w
                if Q:
                    z,paid,_,_=literal_pass(y,Q[0])
                    assert z in suffix and suffix[z]==w-paid
                count['completeGrammarReferenceReplays']+=1
            inputs=list(permutations(range(n))) if n<=4 else [tuple(rng.sample(range(n),n)) for _ in range(14)]
            for x in inputs:
                target=min(w+dist(x,y) for y,w in refs.items())
                actual=grammar_envelope(x,Q)
                assert actual['status']=='EXACT_GRAMMAR_ENVELOPE' and actual['value']==target
                assert actual['reference'] in refs and refs[actual['reference']]==actual['reference_moves']
                literal=run(x,Q);refund=inv(literal['output'])
                assert literal['W']+refund<=target
                assert literal['W']+literal['C']+literal['B']<=2*(target-refund)+2*literal['B']
                count['nonzeroTerminalRefunds']+=refund>0
                count['grammarExactMinima']+=1
                count['strictGrammarImprovements']+=target<inv(x)
                if Q:
                    z,w,_,_=literal_pass(x,Q[0]);future=grammar_envelope(z,Q[1:])
                    assert w+future['value']<=target
                    count['grammarActualBellmanSteps']+=1
            count['completeGrammarWords']+=1
    # Independent greedy-mask lemma against every mask, varied descendant order.
    for n in range(2,13):
        for g in range((n+1)//2,n):
            for _ in range(16):
                h=rng.randrange(n-g,g+1)
                z=tuple(rng.sample(range(h),h))+tuple(rng.sample(range(h,n),n-h))
                x=tuple(rng.sample(range(n),n));after,mask=matching_pass(x,g)
                target=mask.bit_count()+dist(after,z)
                allcost=[]
                for b in range(1<<(n-g)):
                    y=list(z)
                    for i in range(n-g):
                        if b>>i&1:y[i],y[i+g]=y[i+g],y[i]
                    allcost.append(b.bit_count()+dist(x,y))
                assert target==min(allcost)
                count['greedyMaskOptima']+=1
    # Huge reference library has a bijection; all codes are feasible, not a
    # collection of incompatible per-stage source maxima.
    histograms=[]
    for n in (1,2,4,8):
        B=sparse_bits(n);seen=set();hist=Counter()
        for code in range(1<<B):
            y=decode_sparse(n,code);assert y not in seen;seen.add(y)
            literal=run(y,sparse_word(n));p=sparse_forest_potential(y)
            assert literal['output']==tuple(range(n))
            assert literal['W']==p['value']==code.bit_count()
            assert p['distance']==0 and p['reference']==y
            hist[literal['W']]+=1;count['sparseTemplateCodes']+=1
        assert all(hist[k]==comb(B,k) for k in range(B+1))
        histograms.append(dict(n=n,bits=B,size=len(seen),movesHistogram=dict(sorted(hist.items()))))
        count['sparseInjectiveClasses']+=1
    # Independent all-library min at EVERY remaining coherent forest stage.
    for n in range(1,11):
        Q=sparse_word(n)
        for stage in range(len(Q)+1):
            refs=forest_refs(n,stage)
            for _ in range(12):
                x=tuple(rng.sample(range(n),n))
                target=min(w+dist(x,y) for y,w in refs.items())
                p=sparse_forest_potential(x,stage)
                assert p['value']==target
                count['forestExactMinima']+=1
    fixtures=[]
    for n in range(1,130):
        Q=sparse_word(n);L=n.bit_length()-1
        assert len(Q)==L
        assert all(1<=g<n for g in Q)
        B=sum(n-g for g in Q)
        assert B==(L*n-3*(1<<(L-1))+2 if L else 0)
        cap=sum(sparse_bits(m) for _,m in binary_forest(n))
        assert cap<=n*(L+1)//4
        for _ in range(4):
            x=tuple(rng.sample(range(n),n));original=x
            p0=sparse_forest_potential(x);W=C=BB=0
            witness=run(p0['reference'],Q)
            assert witness['W']==p0['reference_moves'] and witness['output']==tuple(range(n))
            count['referenceWitnessReplays']+=1
            for stage,g in enumerate(Q):
                before=sparse_forest_potential(x,stage)
                y,w,c,b=literal_pass(x,g);after=sparse_forest_potential(y,stage+1)
                assert w+after['value']<=before['value']
                count['forestStageBellmanSteps']+=1
                x=y;W+=w;C+=c;BB+=b
            assert x==tuple(range(n)) and BB==B and W<=p0['value']
            assert W+C+BB<=2*p0['value']+2*B
            count['wholeWordRefundLedgers']+=1
            count['strictForestImprovements']+=p0['value']<inv(original)
        # Uniform-reference measure, no original-INPUT mean claim.
        y=[];refW=0
        for s,m in binary_forest(n):
            code=rng.getrandbits(sparse_bits(m));refW+=code.bit_count()
            y.extend(s+r for r in decode_sparse(m,code))
        actual=run(y,Q);assert actual['W']==refW<=cap
        assert actual['W']+actual['C']+actual['B']<=2*cap+2*B
        count['arbitraryLengthForests']+=1
        if n>1:
            P=tuple(rng.randrange(1,n) for _ in range(5));inp=tuple(rng.sample(range(n),n))
            paid=run(inp,P);entry=paid['output'];tail=sparse_forest_potential(entry)
            whole=run(inp,P+Q)
            assert whole['W']<=paid['W']+tail['value']
            assert whole['W']+whole['C']+whole['B']<=paid['W']+paid['C']+paid['B']+2*tail['value']+2*B
            count['paidPrefixTransfers']+=1
    # Infinite dyadic source family: quadratic initial Inv, exact n/4 total
    # shifts for the complete standard insertion word (not just a macroband).
    for j in range(2,13):
        n=1<<j;m=n//4;Q=sparse_word(n)
        y=list(range(n));g=3*n//4
        for i in range(m):y[i],y[i+g]=y[i+g],y[i]
        p=sparse_forest_potential(y);actual=run(y,Q)
        assert p['value']==actual['W']==m
        assert inv(y)==5*n*n//16
        assert actual['output']==tuple(range(n))
        fixtures.append(dict(n=n,inversions=5*n*n//16,potential=p['value'],moves=actual['W'],
                             comparisons=actual['C'],scans=actual['B']))
    # Exact engine must not silently substitute a cheaper heuristic on limit.
    limit=grammar_envelope(tuple(reversed(range(10))),(7,3,1),state_limit=1)
    assert limit['status']=='UNKNOWN' and limit['value'] is None and limit['reference'] is None
    count['unknownBoundaries']+=1
    assert count['strictGrammarImprovements'] and count['strictForestImprovements']
    output=dict(status='passed',**count,templateDistributions=histograms,
                infiniteFamilyFixtures=fixtures,
                scope='coherent all-word upper and complete sorting reference family; final worst/mean goal open')
    Path('scratch-root-coherent-word-grammar-potential-audit.json').write_text(
        json.dumps(output,ensure_ascii=False,indent=2),encoding='utf8')
    print(json.dumps(output,ensure_ascii=False))


if __name__=='__main__':main()
