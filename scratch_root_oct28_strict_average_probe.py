"""Strict descending average-case route: exact reorder audit and diagnostics.

All expectations in exact_audit are over ORIGINAL uniform permutations.
Sampling in probe is exploratory, never an asymptotic certificate.
"""
from itertools import permutations
from fractions import Fraction
from pathlib import Path
import json
import random
import argparse
from collections import Counter


def run(a,word):
    a=list(a);rows=[]
    for g in word:
        w=c=0
        for i in range(g,len(a)):
            key=a[i];j=i
            while j>=g:
                c+=1
                if a[j-g]<=key:break
                a[j]=a[j-g];j-=g;w+=1
            a[j]=key
        rows.append((w,c,len(a)-g,sum((i-v)**2 for i,v in enumerate(a))))
    return a,rows


def exact_audit():
    out=[]
    for n,a,b in [(7,5,6),(8,6,7)]:
        sums=[[0]*4 for _ in range(2)];prefixQ=[0,0];count=0
        fibers=[Counter(),Counter()]
        for x in permutations(range(n)):
            count+=1
            for k,word in enumerate([(a,b,1),(b,a,1)]):
                y,rows=run(x,word)
                assert y==list(range(n))
                prefixQ[k]+=rows[1][3]
                z,_=run(x,word[:2]);fibers[k][tuple(z)]+=1
                for j in range(3):sums[k][j]+=sum(row[j] for row in rows)
        for s in sums:s[3]=sum(s[:3])
        assert set(fibers[0])==set(fibers[1])
        flatQ=Fraction(sum(sum((i-v)**2 for i,v in enumerate(y))
                           for y in fibers[0]),len(fibers[0]))
        out.append(dict(n=n,words=[[a,b,1],[b,a,1]],inputs=count,
                        sums_W_C_B_TOTAL=sums,prefix_energy_sums=prefixQ,
                        mean_TOTAL=[str(Fraction(s[3],count)) for s in sums],
                        common_image_size=len(fibers[0]),
                        fiber_ranges=[[min(f.values()),max(f.values())] for f in fibers],
                        uniform_image_energy=str(flatQ)))
    assert out[0]['prefix_energy_sums']==[131712,134400]
    assert out[1]['sums_W_C_B_TOTAL'][0][3]==1552272
    assert out[1]['sums_W_C_B_TOTAL'][1][3]==1556976
    assert out[1]['common_image_size']==8400
    assert out[1]['fiber_ranges']==[[4,8],[2,8]]
    assert out[1]['uniform_image_energy']=='1092/25'
    return out


def bands(n,k,rng):
    word=[];blocks=[]
    j=(n-1).bit_length()-1
    for e in range(j,0,-1):
        lo=1<<e;hi=min(n,2*lo)
        candidates=list(range(lo|1,hi,2))
        if not candidates:continue
        chosen=sorted(rng.sample(candidates,min(k,len(candidates))),reverse=True)
        word+=chosen;blocks.append((lo,chosen))
    word.append(1)
    assert all(a>b for a,b in zip(word,word[1:])) and word[-1]==1
    return word,blocks


def probe():
    rng=random.Random(20261028)
    results=[]
    for n in [256,512,1024,2048,4096,8192]:
        for k in [1,2,4,8]:
            totals=[];energies=[];scans=[]
            for _ in range(12):
                word,blocks=bands(n,k,rng)  # sampled BEFORE original input
                x=list(range(n));rng.shuffle(x)
                y,rows=run(x,word)
                assert y==list(range(n))
                totals.append(sum(sum(r[:3]) for r in rows))
                scans.append(sum(r[2] for r in rows))
                offset=0;maximum=0
                for h,block in blocks:
                    offset+=len(block)
                    maximum=max(maximum,rows[offset-1][3]/(n*h*h))
                energies.append(maximum)
            results.append(dict(n=n,k=k,trials=12,
                sampled_joint_mean_TOTAL=sum(totals)/12,
                divided_n_log2n=sum(totals)/(12*n*(n.bit_length()-1)),
                sampled_mean_scans=sum(scans)/12,
                max_observed_scaled_block_energy=max(energies)))
            print(json.dumps(results[-1]),flush=True)
    return results


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--probe',action='store_true')
    args=parser.parse_args()
    output=dict(status='PASS',scope='exact finite reordering counter only',exact=exact_audit())
    if args.probe:
        output['diagnostic']=probe()
    Path(__file__).with_suffix('.json').write_text(json.dumps(output,indent=2)+'\n')
    print(json.dumps(output['exact']))
