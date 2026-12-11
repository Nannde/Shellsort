"""Independent literal and exact-budget audit for XR23 residue batches."""
from pathlib import Path
from itertools import permutations
import json
import random
from scratch_constructive_residue_batch_budget import family,budget,admissible


def run(x,word):
    a=list(x);n=len(a);W=C=B=R=0
    for g in word:
        for i in range(g,n):
            key=a[i];j=i;z=0;B+=1
            while j>=g:
                C+=1
                if a[j-g]<=key:break
                a[j]=a[j-g];j-=g;W+=1;z+=1
            a[j]=key;R+=int(z>0 and j<g)
    assert a==sorted(x) and C==B+W-R
    return dict(W=W,C=C,B=B,R=R)


def check_closure(n,row):
    S={0}
    for g in row['word']:
        assert g not in S and all(p>=n or p in S for p in(2*g,3*g))
        for i in range(g,n):
            if i-g in S:S.add(i)
    expected={0}
    for g in [row['q']]+row['G']:
        for i in range(g,n):
            if i-g in expected:expected.add(i)
    assert S==expected==set(row['closure']) and 1 not in S


def main():
    rows=[];histories=0;rng=random.Random(619)
    for L,q,res in((2,3,[1]),(4,5,[1,3]),(8,7,[1,2,5]),(32,11,[1,4]),(128,7,[1,2,4])):
        row=family(L,q,res);n=row['n'];check_closure(n,row)
        G=row['G'];B=row['original_scans'];Q=row['actual_scans']
        assert all(2*g>=n for g in G)
        assert 8*B>=3*n*L*len(res)
        if row['simple_sufficient_half_budget']:assert 2*Q<=B
        row['actual_costs']=[]
        if n<=2816:
            for x in(list(range(n-1,-1,-1)),rng.sample(range(n),n)):
                old=run(x,G+[1]);new=run(x,row['word']+[1])
                row['actual_costs'].append(dict(old=old,new=new));histories+=2
        rows.append(row)
    # Exhaust minimax relation at truly small lengths using arbitrary G;
    # compare exact worst C, never assert same-input monotonicity.
    minimax=[]
    for n,G,q in((6,[4,5],2),(7,[5,6],2),(8,[5,6,7],3)):
        from scratch_constructive_residue_batch_budget import compile_batch
        row=compile_batch(n,G,q);Mold=Mnew=0
        for x in permutations(range(n)):
            Mold=max(Mold,run(x,G+[1])['C']);Mnew=max(Mnew,run(x,row['word']+[1])['C'])
            histories+=2
        assert Mnew<=Mold-row['original_scans']+2*row['actual_scans']
        minimax.append(dict(n=n,G=G,q=q,old_max_C=Mold,new_max_C=Mnew,compiler=row))
    ranges=[]
    for row in rows[:3]:
        choices=admissible(row['n'],row['G'],2,1)
        for item in choices:assert item['certified_scan_upper']<=2*item['original_scans']
        ranges.append(dict(n=row['n'],G=row['G'],K=2,accepted_q=[r['q'] for r in choices]))
    result=dict(status='PASS',family_cases=rows,exact_minimax_cases=minimax,
                exact_q_ranges=ranges,actual_histories=histories,
                scope='One batch exact residue compression; arbitrary suffix transfer is worst-comparison XR22, not pointwise.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(dict(status='PASS',family_cases=len(rows),exact_minimax_cases=len(minimax),
                         actual_histories=histories,strict_family=[dict(L=r['L'],q=r['q'],J=r['residue_count'],
                         BG=r['original_scans'],BQ=r['actual_scans'],decrease=r['exact_worst_comparison_decrease']) for r in rows])))


if __name__=='__main__':main()
