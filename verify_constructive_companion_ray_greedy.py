"""Independent replay of full-ready-set finite companion acquisition words."""
from pathlib import Path
import json
import random


def add(S,g,n):
    for x in range(g,n):
        if x-g in S:S.add(x)


def literal(a,word):
    a=list(a);n=len(a);W=C=B=R=0
    for g in word:
        assert all(a[i]<=a[i+p*g] for p in(2,3) for i in range(n-p*g))
        for i in range(g,n):
            v=a[i];j=i;success=0;B+=1
            while j>=g:
                C+=1
                if a[j-g]<=v:break
                a[j]=a[j-g];j-=g;W+=1;success+=1
            a[j]=v;R+=int(success>0 and j<g)
    assert C==B+W-R and 2*C<=3*B
    return a,dict(W=W,C=C,B=B,R=R)


def main():
    data=json.loads(Path('scratch_constructive_companion_ray_greedy.json').read_text())
    results=[];histories=0;rng=random.Random(616)
    for row in data:
        if row['status']!='VERIFIED_FEASIBLE_PREFIX':continue
        k=row['k'];n=3*4**k+1;g=3**k
        hs=[4**j*3**(k-j)-g for j in range(2,k+1)];target={0}
        for h in hs:add(target,h,n)
        S={0};first=None;mixed=[]
        for index,h in enumerate(row['word'],1):
            assert h in target and h not in S and all(p>=n or p in S for p in(2*h,3*h))
            add(S,h,n)
            if all(h%a for a in hs):mixed.append(h)
            if first is None and hs[0] in S:first=dict(passes=index,scans=sum(n-a for a in row['word'][:index]))
        assert S==target and first==row['first_h2'] and row['scans']==sum(n-a for a in row['word'])
        result=dict(k=k,policy=row['policy'],prefix_passes=len(row['word']),prefix_scans=row['scans'],
                    first_h2=first,mixed_requests=mixed,
                    first_h2_word=row['word'][:first['passes']])
        if row['policy']=='paid_joint':
            prefix=list(row['word']);suffix=[]
            def acquire(h):
                if h>=n or h in S:return
                acquire(2*h);acquire(3*h)
                if h in S:return
                assert all(p>=n or p in S for p in(2*h,3*h))
                suffix.append(h);add(S,h,n)
            for h in(12*g,6*g,4*g,3*g,2*g,g):acquire(h)
            acquire(1);assert S==set(range(n))
            result['completion_word']=suffix;result['whole_scans']=sum(n-h for h in prefix+suffix)
            smooth=set();a=1
            while a<n:
                b=a
                while b<n:smooth.add(b);b*=3
                a*=2
            result['pratt_whole_scans']=sum(n-a for a in smooth)
            h2scaled=sorted([hs[0]*a for a in smooth if hs[0]*a<n],reverse=True)
            result['h2_pratt_acquisition_scans']=sum(n-a for a in h2scaled)
            if k<=5:
                result['actual_costs']=[]
                for x in(list(range(n-1,-1,-1)),rng.sample(range(n),n)):
                    a,cost=literal(x,prefix+suffix);assert a==sorted(x)
                    result['actual_costs'].append(cost);histories+=1
        results.append(result)
    two_step_states=two_step_pairs=two_step_gains=0;examples=[]
    for n in range(4,41):
        for h in range(3,n,2):
            multiples=list(range(h,n,h))
            if len(multiples)>10:continue
            for bits in range(1<<len(multiples)):
                S={0}|{g for i,g in enumerate(multiples) if bits>>i&1}
                if any(a+b<n and a+b not in S for a in S for b in S):continue
                two_step_states+=1
                for a in range(1,n):
                    if a%h==0 or a in S or any(p<n and p not in S for p in(2*a,3*a)):continue
                    assert 2*a>=n
                    T=set(S);add(T,a,n)
                    assert {g for g in T if g%h==0}==S
                    for b in range(1,n):
                        if b in T or any(p<n and p not in T for p in(2*b,3*b)):continue
                        U=set(T);add(U,b,n);two_step_pairs+=1
                        ray={g for g in U if g%h==0}
                        if ray==S:continue
                        if b%h==0:
                            assert all(p>=n or p in S for p in(2*b,3*b))
                            direct=set(S);add(direct,b,n);assert ray==direct
                        else:
                            c=a+b
                            assert c<n and c%h==0 and 4*c>=3*n and h%3==0
                            assert 2*b-a in S and (3*b)%h==0
                            direct=set(S);add(direct,c,n);assert ray==direct
                            assert (n-a)+(n-b)-(n-c)==n
                            assert (n-a)+(n-b)>=5*(n-c)
                            two_step_gains+=1
                            if len(examples)<4:examples.append(dict(n=n,h=h,entry=sorted(S),a=a,b=b,c=c,
                                                                    pair_scans=2*n-c,direct_scans=n-c))
    band_cases=[];band_parent_checks=0
    for path in('scratch_constructive_companion_band_union.json','scratch_constructive_companion_band_union_larger.json'):
        if not Path(path).exists():continue
        for row in json.loads(Path(path).read_text()):
            k=row['k'];n=row['n'];hs=[4**j*3**(k-j)-3**k for j in range(2,k+1)]
            support=set();cores=[]
            for j,h in enumerate(hs,2):
                core=4**j-3**j;assert core%2 and core%3
                cores.append(core);a=h
                while a<n:
                    b=a
                    while b<n:
                        assert b not in support;support.add(b);b*=3
                    a*=2
            assert cores==sorted(set(cores))
            assert set(row['word'])==support and not row['skipped']
            earlier=set()
            for h in row['word']:
                assert all(p>=n or p in earlier for p in(2*h,3*h))
                if earlier:assert 2*min(earlier)>h
                earlier.add(h);band_parent_checks+=1
            assert row['scans']==sum(n-h for h in support)
            result=dict(k=k,n=n,policy=row['policy'],passes=len(support),scans=row['scans'],skipped=0)
            if k==4:
                smooth=set();a=1
                while a<n:
                    b=a
                    while b<n:smooth.add(b);b*=3
                    a*=2
                whole=row['word']+sorted(smooth,reverse=True)
                result['actual_costs']=[]
                for x in(list(range(n-1,-1,-1)),rng.sample(range(n),n)):
                    aa,cost=literal(x,whole);assert aa==sorted(x)
                    result['actual_costs'].append(cost);histories+=1
            band_cases.append(result)
    out=dict(status='PASS',prefix_cases=len(results),actual_complete_histories=histories,rows=results,
             two_step_states=two_step_states,two_step_pairs=two_step_pairs,two_step_gains=two_step_gains,
             two_step_examples=examples,
             band_cases=band_cases,band_parent_checks=band_parent_checks,
             scope='Finite feasible prefixes, MD15 two-step domination, and MD18 empty-entry physical-band-union obstruction; no unrestricted optimum.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(dict(status='PASS',prefix_cases=len(results),actual_complete_histories=histories,
                         selected=[{k:v for k,v in r.items() if k in('k','policy','prefix_passes','prefix_scans','first_h2','whole_scans','pratt_whole_scans','h2_pratt_acquisition_scans','mixed_requests')}
                                   for r in results if r['policy']=='paid_joint'],
                         two_step_states=two_step_states,two_step_pairs=two_step_pairs,
                         two_step_gains=two_step_gains,two_step_examples=examples,
                         band_cases=len(band_cases),band_parent_checks=band_parent_checks)))


if __name__=='__main__':main()
