"""Independent set-closure and literal-history audit of joint-target lookahead."""
from pathlib import Path
import json
import random


def closure(S,g,n):
    T=set(S)
    for i in range(g,n):
        if i-g in T:T.add(i)
    return T


def cone(n,h):
    out=set();a=h
    while a<n:
        b=a
        while b<n:out.add(b);b*=3
        a*=2
    return sorted(out,reverse=True)


def profile(S,n,hs):
    result=[]
    for h in hs:
        T=set(S);fee=0
        for g in cone(n,h):
            if g in T:continue
            assert all(p>=n or p in T for p in(2*g,3*g))
            fee+=n-g;T=closure(T,g,n)
        assert h in T;result.append(fee)
    return result


def literal(n,word,x):
    a=list(x);W=C=B=R=0
    for g in word:
        assert all(a[i]<=a[i+p*g] for p in(2,3) for i in range(n-p*g))
        for i in range(g,n):
            v=a[i];j=i;shifts=0;B+=1
            while j>=g:
                C+=1
                if a[j-g]<=v:break
                a[j]=a[j-g];j-=g;W+=1;shifts+=1
            a[j]=v;R+=int(shifts>0 and j<g)
    assert a==sorted(x) and C==B+W-R and 2*C<=3*B
    return dict(W=W,C=C,B=B,R=R)


def main():
    sources=['scratch_constructive_companion_joint_lookahead.json',
             'scratch_constructive_companion_joint_lookahead_k5.json']
    output=[];rng=random.Random(617);histories=0;steps_checked=0
    for path in sources:
        if not Path(path).exists():continue
        for row in json.loads(Path(path).read_text()):
            k=row['k'];n=row['n'];g=3**k;hs=[4**j*3**(k-j)-g for j in range(2,k+1)]
            target={0}
            for h in hs:target=closure(target,h,n)
            S={0};word=[];mixed=[];shared=[];zero_credit_scans=0;zero_credit_blocks=0
            aggregate=sum if row['policy'].endswith('sum') else max
            for block in row['history']:
                before=profile(S,n,hs);assert before==block['residual_before']
                for step in block['steps']:
                    h=step['gap'];assert h in target and h not in S
                    assert all(p>=n or p in S for p in(2*h,3*h))
                    assert int(step['closure_before'],16)==sum(1<<i for i in S)
                    entry=profile(S,n,hs);T=closure(S,h,n);after=profile(T,n,hs)
                    assert entry==step['entry_residuals'] and after==step['exit_residuals']
                    assert int(step['closure_after'],16)==sum(1<<i for i in T)
                    improved=[a for a,x,y in zip(hs,entry,after) if x>y]
                    assert improved==step['improved_targets'] and all(x>=y for x,y in zip(entry,after))
                    if all(h%a for a in hs):mixed.append(h)
                    if len(improved)>1:shared.append(dict(gap=h,targets=improved,
                         per_target_gain=[x-y for x,y in zip(entry,after)],actual_scans=n-h))
                    S=T;word.append(h);steps_checked+=1
                after=profile(S,n,hs);fee=sum(n-h for h in block['selected'])
                assert after==block['residual_after'] and fee==block['actual_scans']
                assert aggregate(before)-aggregate(after)==block['aggregate_gain']
                assert block['heuristic_net']==block['aggregate_gain']-fee
                if block['aggregate_gain']==0:zero_credit_scans+=fee;zero_credit_blocks+=1
            assert word==row['word']
            if row['status']!='VERIFIED_FEASIBLE_PREFIX':
                output.append(dict(k=k,policy=row['policy'],status=row['status'],verified_partial_scans=sum(n-h for h in word)))
                continue
            assert S==target and row['scans']==sum(n-h for h in word)
            suffix=[]
            def acquire(h):
                nonlocal S
                if h>=n or h in S:return
                acquire(2*h);acquire(3*h)
                if h in S:return
                assert all(p>=n or p in S for p in(2*h,3*h))
                suffix.append(h);S=closure(S,h,n)
            for h in(12*g,6*g,4*g,3*g,2*g,g):acquire(h)
            acquire(1);assert S==set(range(n))
            costs=[]
            for x in(list(range(n-1,-1,-1)),rng.sample(range(n),n)):
                costs.append(literal(n,word+suffix,x));histories+=1
            output.append(dict(k=k,policy=row['policy'],status='PASS',prefix_word=word,
                prefix_passes=len(word),prefix_scans=row['scans'],first_h2=row['first_h2'],
                mixed_requests=mixed,simultaneous_credit_steps=shared,completion_word=suffix,
                zero_credit_blocks=zero_credit_blocks,zero_credit_scans=zero_credit_scans,
                whole_scans=sum(n-h for h in word+suffix),pratt_scans=sum(n-h for h in cone(n,1)),actual_costs=costs))
    result=dict(status='PASS',steps_checked=steps_checked,actual_complete_histories=histories,rows=output,
                scope='Exact chosen actions and actual complete costs; residual-credit scores are not optimality certificates.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(dict(status='PASS',steps_checked=steps_checked,actual_complete_histories=histories,
          results=[{k:v for k,v in r.items() if k in('k','policy','status','prefix_passes','prefix_scans','whole_scans','pratt_scans','verified_partial_scans','zero_credit_blocks','zero_credit_scans')}
                   |dict(mixed_count=len(r.get('mixed_requests',[])),simultaneous_steps=len(r.get('simultaneous_credit_steps',[]))) for r in output])))


if __name__=='__main__':main()
