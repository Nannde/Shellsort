"""One original, baseline word, fixed deletion mask, and signed distance injections."""
from pathlib import Path
from random import Random
import json


def inv(p):
    tree=[0]*(len(p)+1);total=0
    for value in reversed(p):
        k=value;s=0
        while k:s+=tree[k];k-=k&-k
        total+=s;k=value+1
        while k<len(tree):tree[k]+=1;k+=k&-k
    return total


def distance(x,y):
    t=[0]*len(x)
    for a,b in zip(x,y):t[a]=b
    return inv(t)


def run(a,g):
    W=C=0
    for i in range(g,len(a)):
        key=a[i];j=i
        while j>=g:
            C+=1
            if a[j-g]<key:break
            a[j]=a[j-g];j-=g;W+=1
        a[j]=key
    return dict(W=W,C=C,S=max(0,len(a)-g))


def pratt(N):
    values=set();two=1
    while two<N:
        v=two
        while v<N:values.add(v);v*=3
        two*=2
    return sorted(values,reverse=True)


def check(original,word,keep,check_parents=False):
    x=list(original);y=x[:];N=len(x);injected=0;local_sum=0
    baseline={k:0 for k in ['W','C','S']};target=baseline.copy();skipped=baseline.copy()
    previous=0;negative=0;rows=[]
    for g,shared in zip(word,keep):
        if check_parents:
            assert all(y[i]<y[i+d] for d in [2*g,3*g] for i in range(max(0,N-d)))
        before=y[:];b=run(y,g)
        a=run(x,g) if shared else dict(W=0,C=0,S=0)
        after=distance(x,y)
        for k in baseline:baseline[k]+=b[k];target[k]+=a[k]
        if shared:
            assert after<=previous
            assert abs(a['W']-b['W'])<=previous-after
            assert abs(a['C']-b['C'])<=previous-after
        else:
            delta=after-previous;injected+=delta;negative+=delta<0
            kappa=distance(before,y);local_sum+=kappa
            assert delta<=kappa
            for k in skipped:skipped[k]+=b[k]
        assert target['W']-baseline['W']<=injected-skipped['W']-after
        assert target['C']-baseline['C']<=injected-skipped['C']-after
        assert target['S']-baseline['S']==-skipped['S']
        assert sum(target.values())-sum(baseline.values())<=2*injected-sum(skipped.values())-2*after
        rows.append(dict(g=g,kept=shared,distance_before=previous,distance_after=after,
                         target_fee=a,baseline_fee=b))
        previous=after
    assert x==y==list(range(N)) and previous==0
    return dict(N=N,word=word,keep=keep,signed_injection=injected,
                sum_individual_repair_distances=local_sum,negative_injections=negative,
                target_totals=target,baseline_totals=baseline,skipped_baseline_totals=skipped,
                exact_move_penalty=target['W']-baseline['W'],
                move_penalty_bound=injected-skipped['W'],rows=rows)


def main():
    rng=Random(281135);cases=[];sharp=[];negative_case=None
    for N in [8,16,31,64,127]:
        w=pratt(N)
        for trial in range(40):
            p=list(range(N));rng.shuffle(p)
            keep=[rng.randrange(2)==0 or g==1 for g in w]
            case=check(p,w,keep,True);cases.append(case)
            if case['negative_injections'] and negative_case is None:
                negative_case=dict(original=p,**case)
    for N in [8,16,32,64,128,256,512]:
        w=pratt(N);p=list(range(N-1,-1,-1));case=check(p,w,[g==1 for g in w],True)
        assert case['target_totals']['W']==N*(N-1)//2
        assert case['exact_move_penalty']==case['move_penalty_bound']
        assert case['signed_injection']==N*(N-1)//2-case['baseline_totals']['W']+case['skipped_baseline_totals']['W']
        sharp.append({k:v for k,v in case.items() if k!='rows'})
    # Arbitrary request order/repetitions, not just a descending parent family.
    for trial in range(60):
        N=32;p=list(range(N));rng.shuffle(p)
        w=[rng.randrange(1,N+5) for _ in range(18)]+[1]
        keep=[rng.randrange(2)==0 for _ in w[:-1]]+[True]
        cases.append(check(p,w,keep))
    result=dict(scope='Exact signed-injection budget for fixed multi-pass deletions on one original; baseline parent premises used only where checked on baseline. Reverse originals show sharp quadratic batch penalty; no sparse-word upper claim.',
                paired_complete_histories=len(cases)+len(sharp),
                common_or_deleted_checkpoints=sum(len(c['rows']) for c in cases)+sum(len(c['word']) for c in sharp),
                negative_injection_events=sum(c['negative_injections'] for c in cases),
                reverse_sharp_cases=sharp,negative_example=negative_case,failures=0)
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2),encoding='utf8')
    print(json.dumps({k:v for k,v in result.items() if k not in ['reverse_sharp_cases','negative_example']}))
    print(json.dumps(sharp[-1]))


if __name__=='__main__':main()
