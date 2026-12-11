"""Same-word actual near-half trajectory obstructing naive mobile potentials."""
from collections import Counter
import json
import math
from pathlib import Path
import random
import subprocess

from verify_agent_budget_guarded_extraction_61 import sortpass


def inversion(x):
    tree=[0]*(len(x)+1);total=0
    for seen,a in enumerate(x):
        k=a+1;leq=0
        while k:leq+=tree[k];k-=k&-k
        total+=seen-leq;k=a+1
        while k<len(tree):tree[k]+=1;k+=k&-k
    return total
def footrule(x):return sum(abs(a-i) for i,a in enumerate(x))
def entropy(x):return math.fsum(math.log1p(abs(a-i)) for i,a in enumerate(x))


def source(n,D):
    x=list(range(n));x[0],x[D]=x[D],x[0];return x


def predicted(n,D,paid):
    x=list(range(n));last=D
    for q in paid:
        x[q]=last;x[D-q]=D-last;last=q
    x[0]=last;x[D]=D-last
    return x


def trace(n,D,paid,totals,check_inversions=True):
    assert n>D and paid==sorted(set(paid),reverse=True)
    assert paid and D>paid[0] and 2*paid[-1]>D
    x=source(n,D);last=D;deltas=[];rows=[]
    for i,q in enumerate(paid):
        old=x[:];x,_,w,_=sortpass(x,q)
        delta=last-q;deltas.append(delta)
        assert x==predicted(n,D,paid[:i+1]) and w==2
        assert footrule(old)==footrule(x)==2*D
        expected=2*math.log(q+1)+2*math.fsum(math.log(d+1) for d in deltas)
        assert abs(entropy(x)-expected)<1e-8
        drop=2*math.log((last+1)/((q+1)*(delta+1)))
        assert drop<0 and abs(entropy(old)-entropy(x)-drop)<1e-8
        if check_inversions:
            assert inversion(old)-inversion(x)==2
            assert inversion(x)==2*D-1-2*(i+1)
        rows.append(dict(q=q,delta=delta,moves=w,footrule_drop=0,log_inventory_drop=drop))
        last=q;totals['actual_near_half_paid_passes']+=1
    totals['actual_parametric_trajectories']+=1
    return rows


def main():
    totals=Counter();rng=random.Random(61923)
    for D in range(3,81):
        available=list(range(D//2+1,D))
        # Complete near-half sequence and three arbitrary sparse subsets.
        for k in range(4):
            selected=(available if k==0 else rng.sample(available,rng.randint(1,len(available))))
            trace(D+1,D,sorted(selected,reverse=True),totals)
    saved=json.loads(Path('scratch-agent-atom-two-paid-step-matching-net-audit-61.json').read_text())
    actual=[]
    for n in (1024,4096,16384):
        word=saved['words'][f'{n}_jitter'];lookup=set(word)
        k=next(i for i,q in enumerate(word) if q+1<n and q+1 not in lookup)
        first=word[k];D=first+1;prefix=word[:k]
        paid=[q for q in word[k:] if 2*q>D]
        x=source(n,D)
        for gap in prefix:
            old=x[:];x,_,w,_=sortpass(x,gap)
            assert w==0 and x==old
            totals['actual_same_Q_inert_prefix_passes']+=1
        rows=trace(n,D,paid,totals,check_inversions=n<=4096)
        x=source(n,D);cost=0
        for gap in word:x,_,w,_=sortpass(x,gap);cost+=w
        assert x==list(range(n))
        payload=f'{n} {len(word)} 1\n'+' '.join(map(str,word))+'\n'
        payload+='mobile_transposition '+' '.join(map(str,source(n,D)))+'\n'
        runner=Path('scratch_agent_all_local_actual_source_runner_61.exe').resolve()
        output=subprocess.run([str(runner)],input=payload,text=True,capture_output=True,check=True).stdout
        assert int(output.split()[1])==cost
        totals['independent_Cpp_same_Q_complete_orbits']+=1
        totals['actual_same_Q_complete_orbits']+=1
        actual.append(dict(N=n,D=D,prefix=prefix,paid_rows=rows,
                           near_half_moves=2*len(paid),total_moves=cost,
                           initial_footrule=2*D,initial_log_inventory=2*math.log(D+1),
                           final_near_half_log_inventory=2*math.log(paid[-1]+1)
                           +2*sum(math.log((([D]+paid)[i]-q)+1) for i,q in enumerate(paid))))
    result=dict(all_checks_passed=True,summary=dict(totals),same_Q_cases=actual,
                scope='obstruction to local displacement/ordinary-inversion payment only; no worst-input lower')
    Path('scratch-agent-quasiuniform-mobile-displacement-obstruction-audit-61.json').write_text(json.dumps(result,indent=2))
    print(json.dumps(dict(totals),sort_keys=True))
    print(json.dumps([{k:v for k,v in row.items() if k not in ('paid_rows','prefix')} for row in actual],indent=2))


if __name__=='__main__':main()
