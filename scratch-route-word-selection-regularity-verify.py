"""Independent verification of the new finite-to-all-N regularity route.

Only its new scratch-route-word-selection-regularity-audit.json is written.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations
from pathlib import Path
from random import Random
import importlib.util
import json

ROOT = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('regularity_route', ROOT/'scratch-route-word-selection-regularity.py')
route = importlib.util.module_from_spec(spec)
spec.loader.exec_module(route)
from scratch_root_rank_block_cycle_envelope import graph_at_modulus
from scratch_root_anchored_rank_transfer import _edge_fee, certify_cycle_price


def chain_sort(x,word):
    result = list(x)
    W = C = B = 0
    for g in word:
        for r in range(min(g,len(x))):
            chain = result[r::g]
            B += max(0,len(chain)-1)
            for k in range(1,len(chain)):
                j = k
                while j:
                    C += 1
                    if chain[j-1] < chain[j]:
                        break
                    chain[j-1],chain[j] = chain[j],chain[j-1]
                    W += 1
                    j -= 1
            result[r::g] = chain
    return tuple(result),W,C,B


def holds(x,gens):
    return all(x[i]<x[i+g] for g in gens for i in range(len(x)-g))


def standardized(x):
    ranks = {v:i for i,v in enumerate(sorted(x))}
    return tuple(ranks[v] for v in x)


def independent_holes(q):
    c = q*(q-1)
    reachable = {0}
    for h in range(1,c+q+1):
        if h-q in reachable or h-(q+1) in reachable:
            reachable.add(h)
    holes = [h for h in range(1,c) if h not in reachable]
    assert all(h in reachable for h in range(c,c+q))
    return holes


def main():
    counts = Counter()
    rng = Random(20261017)
    rows = []
    sources = []
    cases = [(4,(3,2,1)),(4,(2,3,1)),(5,(4,3,2,1)),(5,(3,2,1)),
             (6,(4,3,2,1)),(6,(5,3,1)),(7,(5,3,2,1)),(7,(6,4,3,1)),
             (8,(5,3,2,1))]
    for n,w in cases:
        weights_list = ((1,0,0),(0,1,0),(1,1,1)) if n<8 else ((0,1,0),)
        numeric = [chain_sort(x,w) for x in permutations(range(n))]
        assert all(y==tuple(range(n)) for y,W,C,B in numeric)
        for weights in weights_list:
            source = route.finite_original_certificate(n,w,weights=weights)
            assert source['status']=='EXACT_ALL_ORIGINAL_INPUTS'
            assert source['bound']==max(sum(F(t)*v for t,v in zip(weights,result[1:])) for result in numeric)
            counts['allOriginalFiniteSourceCosts'] += len(numeric)
            sources.append(source)
    for source in sources:
        for q in (2,3,4):
            cert = route.transfer_certificate(source,q)
            assert cert['status']=='PROVED_TRANSFER_OF_ALL_INPUT_CERTIFICATE'
            holes = independent_holes(q)
            assert sum(holes)==cert['hole_first_moment']
            assert all(g in holes for g in cert['macro'])
            a,b,c = cert['weights']
            graph = graph_at_modulus((q,q+1),cert['macro'])
            exact = certify_cycle_price(graph)
            assert exact['status']=='exact'
            rho = F(exact['mean'])
            intrinsic_price = (a+b)*rho+(b+c)*len(cert['macro'])
            assert intrinsic_price<=cert['price']
            counts['independentIntrinsicPriceTransfers'] += 1
            for n in range(2,7):
                output = route.all_n_word(n,cert)
                assert output['status']=='PROVED_ALL_ORIGINAL_INPUTS_GRID_WORD'
                for x in permutations(range(n)):
                    y = x
                    costs = [0,0,0]
                    for H,block in output['blocks']:
                        assert holds(y,(q*H,(q+1)*H))
                        actual = chain_sort(y,block)
                        locals_ = [chain_sort(y[r::H],cert['macro']) for r in range(min(H,n))]
                        recombined = list(y)
                        for r,z in enumerate(locals_):
                            recombined[r::H] = z[0]
                        assert actual[0]==tuple(recombined)
                        assert actual[1:]==tuple(sum(z[k] for z in locals_) for k in (1,2,3))
                        assert sum(w*v for w,v in zip(cert['weights'],actual[1:])) <= n*cert['price']
                        costs = [v+actual[j+1] for j,v in enumerate(costs)]
                        y = actual[0]
                        counts['literalPaidMacroEntrances'] += 1
                    whole = chain_sort(x,output['word'])
                    assert y==whole[0]==tuple(range(n))
                    assert tuple(costs)==whole[1:]
                    assert sum(w*v for w,v in zip(cert['weights'],costs)) <= output['bound']
                    counts['allOriginalCompleteGridHistories'] += 1
            rows.append(dict(source_n=source['n'],source_word=source['word'],weights=tuple(str(v) for v in source['weights']),
                             finite_bound=str(source['bound']),q=q,macro=cert['macro'],
                             exact_intrinsic_price=str(intrinsic_price),transferred_price=str(cert['price'])))
    # Larger complete ORIGINAL histories: parent orders are checked on the
    # actual array before every macro. No retained entrance is supplied.
    for source in (sources[0],sources[1],sources[-1]):
        for q in (2,3,4):
            cert = route.transfer_certificate(source,q)
            for n in (11,22,47,100):
                output = route.all_n_word(n,cert)
                for trial in range(5):
                    x = tuple(rng.sample(range(n),n))
                    y = x
                    for H,block in output['blocks']:
                        assert holds(y,(q*H,(q+1)*H))
                        actual = chain_sort(y,block)
                        fee = sum(w*v for w,v in zip(cert['weights'],actual[1:]))
                        assert fee<=n*cert['price']
                        y = actual[0]
                        counts['largerPaidMacroEntrances'] += 1
                    whole = chain_sort(x,output['word'])
                    assert whole[0]==tuple(range(n))
                    assert sum(w*v for w,v in zip(cert['weights'],whole[1:]))<=output['bound']
                    counts['largerOriginalGridHistories'] += 1
    for q in range(2,150):
        assert sum(independent_holes(q))==q*(q-1)*(q*q-1)//6
        counts['exactHoleMomentFormulas'] += 1
    for n in list(range(16,3000))+[10**j+r for j in range(5,121,5) for r in (-1,0,1)]:
        data = route.regularity_arithmetic(n,weights=(1,1,1))
        assert data['normalized_boundary']<=F(5,6)
        assert data['q']**4<=n<(data['q']+1)**4
        counts['quarticAllSizeArithmetic'] += 1
    for source in (sources[0],sources[-1]):
        for q in (2,3,4):
            cert = route.transfer_certificate(source,q)
            for n in (10**20,10**60,10**100):
                output = route.all_n_word(n,cert)
                assert output['status']=='PROVED_ALL_ORIGINAL_INPUTS_GRID_WORD'
                nodes = {H for H,block in output['blocks']}
                assert all(q*H>=n or q*H in nodes for H in nodes)
                assert all((q+1)*H>=n or (q+1)*H in nodes for H in nodes)
                assert all(1<=g<n for g in output['word'])
                assert len(output['word'])==len(set(output['word']))
                counts['hugeCompleteLegalWordConstructions'] += 1
    # Honest limits and rejection of sample-only evidence.
    r = route.finite_original_certificate(12,(1,),max_inputs=10)
    assert r['status']=='UNKNOWN' and r['bound'] is None
    counts['unknownLimits'] += 1
    r = route.transfer_certificate(dict(status='SAMPLED',bound=0),2)
    assert r['status']=='UNKNOWN' and r['price'] is None
    counts['sampleBoundsNotAccepted'] += 1
    cert = route.transfer_certificate(sources[0],2)
    for kwargs in (dict(max_nodes=0),dict(max_passes=0)):
        r = route.all_n_word(20,cert,**kwargs)
        assert r['status']=='UNKNOWN' and r['word'] is None and r['bound'] is None
        counts['unknownLimits'] += 1
    audit = dict(status='passed',counts=dict(counts),cases=rows,
                 scope='finite checks; factor8 limsup/liminf and dichotomy are analytic theorems in the new note')
    (ROOT/'scratch-route-word-selection-regularity-audit.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(dict(status='passed',counts=dict(counts),case_count=len(rows)),ensure_ascii=False))


if __name__=='__main__':
    main()
