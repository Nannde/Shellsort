"""Reverse-time fixed-word deletion, all prices on ONE baseline history."""
import json
from random import Random
from scratch_root_oct27_gray_prefix_module import execute,pratt
from scratch_root_oct27_deferred_matching_cleanup import cmp_distance


def certificates(word,ratios=(2,3)):
    keep=[True]*len(word);certs=[]
    for i in range(len(word)-1,-1,-1):
        a=word[i]
        choices=[]
        for t in ratios:
            if a%t:continue
            d=a//t
            if not d:continue
            module=[];join=None
            for j in range(i+1,len(word)):
                if not keep[j]:continue
                g=word[j]
                if g%d:break
                module.append(j)
                if g==d:
                    join=j;break
            if join is not None:
                choices.append((t,d,join,module))
        if choices:
            t,d,join,module=min(choices)
            keep[i]=False
            certs.append(dict(index=i,a=a,d=d,t=t,join=join,module=module))
    return [g for i,g in enumerate(word) if keep[i]],certs


def column_word(n):
    # A true smooth parent-ready order grouped by decreasing 2-adic column.
    values=pratt(n)
    return sorted(values,key=lambda g: (-(g & -g),-g))


def check(source,word):
    n=len(source);reduced,certs=certificates(word)
    x=source[:];states=[];fees=[]
    for a in word:
        assert all(x[i]<x[i+h] for h in (2*a,3*a) for i in range(max(0,n-h)))
        states.append(x[:]);fees.append(execute(x,[a]))
    assert x==sorted(source)
    original={m:sum(f[m] for f in fees) for m in fees[0]}
    current=word[:];current_indices=list(range(len(word)))
    old_cost=original
    sumX=sumR=sumS=0
    for cert in certs:
        i,a,d=cert['index'],cert['a'],cert['d']
        pos=current_indices.index(i)
        assert current_indices[:pos]==list(range(i))
        before=states[i][:];after=before[:];fee=execute(after,[a])
        D=sum(cmp_distance(before[r::d],after[r::d]) for r in range(d))
        X=D-fee['moves'];R=fee['moves']+fee['scans']-fee['comparisons']
        assert 0<=X<=2*(cert['t']-1)*n
        # Concrete shared module endpoints, with later deletions already made.
        module=[word[j] for j in cert['module']]
        assert module[-1]==d and all(g%d==0 for g in module)
        execute(before,module);execute(after,module);assert before==after
        current.pop(pos);current_indices.pop(pos)
        trial=source[:];new_cost=execute(trial,current);assert trial==sorted(source)
        assert new_cost['moves']-old_cost['moves']<=X
        assert new_cost['comparisons']-old_cost['comparisons']<=X-fee['scans']+R
        sumX+=X;sumR+=R;sumS+=fee['scans'];old_cost=new_cost
    assert current==reduced
    assert old_cost['moves']<=original['moves']+sumX
    assert old_cost['comparisons']<=original['comparisons']+sumX-sumS+sumR
    assert old_cost['scans']==original['scans']-sumS
    assert sum(old_cost.values())<=sum(original.values())+2*sumX-2*sumS+sumR
    return dict(n=n,original_passes=len(word),retained_passes=len(reduced),
                deletions=len(certs),original=original,reduced=old_cost,
                same_history_cross_price=sumX,removed_scans=sumS,original_records=sumR)


if __name__=='__main__':
    rng=Random(271038);results=[]
    for n in (8,16,31,64,127,256):
        for mode in ('numeric','column'):
            w=pratt(n) if mode=='numeric' else column_word(n)
            for trial in range(8):
                x=list(range(n));rng.shuffle(x)
                results.append(dict(mode=mode,**check(x,w)))
    with open('scratch-root-oct27-reverse-cleanup-deletion-audit.json','w',encoding='utf-8') as f:
        json.dump(dict(results=results,scope='fixed reverse deletions with coherent original-history prices; no new asymptotic order'),f,indent=2)
    print(json.dumps(dict(histories=len(results),deletion_checks=sum(r['deletions'] for r in results),
                         examples=[r for r in results if r['n']==256][:2]+[r for r in results if r['n']==256 and r['mode']=='column'][:2])))
