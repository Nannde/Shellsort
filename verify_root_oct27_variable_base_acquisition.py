"""Fresh literal finite-array checks of the variable-base family."""
from pathlib import Path
from random import Random
from itertools import product
from collections import Counter
import json
from scratch_root_oct27_variable_base_acquisition import construct


def held(a,g):return all(a[i]<a[i+g] for i in range(max(0,len(a)-g)))


def insertion(a,g):
    moves=comparisons=0
    for i in range(g,len(a)):
        j=i
        while j>=g:
            comparisons+=1
            if a[j-g]<a[j]:break
            a[j-g],a[j]=a[j],a[j-g];moves+=1;j-=g
    return moves,comparisons,max(0,len(a)-g)


def main():
    rng=Random(271043);counts=Counter();cases=[]
    for h in range(3,9):
        H=1<<h
        for numerator,denominator in ((1,3),(2,5)):
            pg=construct(h,numerator,denominator)
            coeff=1;sign_places=[];radices=[];prod=1
            for row in pg['rows']:
                coeff=coeff*pow(-row['p'],-1,H)%H
                assert coeff==row['coefficient']
                radices.append(row['p']);sign_places.append(coeff);prod*=row['p']
                # Partial cover adds the original root with its full digit price.
                b0=(H+prod-1)//prod
                if b0*prod<=100000:
                    residues={sum(a*c for a,c in zip(ds,[1]+sign_places))%H
                              for ds in product(range(b0),*(range(b) for b in radices))}
                    assert len(residues)==H;counts['mixed_digit_checkpoints']+=1
            for n in (H+3,3*H+1,H*H+7):
                for mode in ('reverse','random'):
                    x=list(range(n))
                    if mode=='reverse':x.reverse()
                    else:rng.shuffle(x)
                    entry=sum(sum(insertion(x,g)) for g in (H,H+1))
                    counts['entry_total_separate']+=entry;fees=[0,0,0]
                    for row in pg['rows']:
                        for g in row['word']:
                            assert held(x,2*g) and held(x,3*g)
                            counts['true_parent_checks']+=2
                            f=insertion(x,g);assert f[0]<=n//2
                            fees=[a+b for a,b in zip(fees,f)];counts['actual_passes']+=1
                        assert held(x,H) and held(x,H+1)
                        for mod in row['modules']:
                            assert held(x,mod['endpoint']);counts['actual_endpoint_checks']+=1
                        C=max(0,row['cover']-H+1)
                        assert max(abs(i-v) for i,v in enumerate(x))<=max(0,C-1)
                    assert sum(fees)<=3*n*pg['passes']
                    assert max(abs(i-v) for i,v in enumerate(x))<=max(0,pg['conductor']-1)
                    for k,v in zip(('moves','comparisons','scans'),fees):counts[k]+=v
                    counts['ordinary_histories']+=1
            cases.append({'h':h,'delta':[numerator,denominator],'bases':pg['bases'],'passes':pg['passes']})
    out={'counts':dict(counts),'cases':cases,'scope':'Literal all selected pass premises and mixed output covers; finite checks do not prove asymptotic fee saving.'}
    Path(__file__).with_name('scratch-root-oct27-variable-base-acquisition-audit.json').write_text(json.dumps(out,indent=2),encoding='utf8')
    print(json.dumps(out),flush=True)


if __name__=='__main__':main()
