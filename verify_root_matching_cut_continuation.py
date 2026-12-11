"""Validate new cuts using the existing integer-only proof checker and literal runs.

No numerical optimizer or candidate-generator module is imported.
"""
from pathlib import Path
import json
import random
from verify_root_oct28_integer_cut_search import certify


def literal(source,word):
    a=list(source);n=len(a);W=C=B=0
    for g in word:
        assert all(a[i]<a[i+p*g] for p in (2,3) for i in range(n-p*g))
        swaps=set();w=c=0
        for i in range(g,n):
            key,j=a[i],i
            while j>=g:
                c+=1
                if a[j-g]<key:break
                assert j not in swaps and j-g not in swaps
                swaps.update((j,j-g));a[j]=a[j-g];j-=g;w+=1
            a[j]=key
        b=n-g
        assert 2*c<=3*b and w+c+b<=3*b
        W+=w;C+=c;B+=b
    assert a==sorted(source)
    return dict(W=W,C=C,B=B,TOTAL=W+C+B)


def main():
    first=json.loads(Path('scratch_root_matching_cut_continuation.json').read_text())
    last=json.loads(Path('scratch_root_matching_cut_n64_exact.json').read_text())
    sources=[next(r for r in first if r['n']==48),last[0]]
    rng=random.Random(103101);results=[];runs=passes=0
    for r in sources:
        item=dict(n=r['n'],cuts=r['cuts'],solution=dict(word=r['best_word'],scans=r['best_scans']))
        proof=certify(item,seconds=30)
        assert proof['status']=='EXACT_OPTIMUM_CERTIFIED'
        n=r['n'];word=r['best_word'];checks=[]
        inputs=[list(range(n)),list(range(n-1,-1,-1))]
        inputs += [list(range(k,n))+list(range(k)) for k in range(n)]
        inputs += [rng.sample(range(n),n) for _ in range(20)]
        for x in inputs:
            fee=literal(x,word)
            assert fee['B']==r['best_scans'] and fee['TOTAL']<=3*r['best_scans']
            checks.append(fee);runs+=1;passes+=len(word)
        results.append(dict(proof=proof,literal_costs=checks))
    worse=next(r for r in first if r['n']==64)['discovered_candidate']
    assert worse['scans']==984
    assert literal(list(range(63,-1,-1)),worse['word'])['B']==984
    assert next(r for r in first if r['n']==64)['best_scans']==724
    out=dict(status='PASS',results=results,literal_histories=runs,literal_passes=passes,
             rejected_worse_candidate_scans=984,
             scope='Exact finite universally matching scan optima only; no asymptotic extrapolation.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(dict(status='PASS',proofs=[r['proof'] for r in results],
                         literal_histories=runs,literal_passes=passes)))


if __name__=='__main__':main()
