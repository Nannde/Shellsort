"""NEW460 verifier writes NEW lab/audit; freeze after registration.

Large global maxima remain solver-reported; numeric replay independently
certifies their actual attaining lower values, not a second global upper.
"""
from pathlib import Path
from fractions import Fraction as F
from functools import lru_cache
from itertools import permutations
from math import factorial
from random import Random
from collections import Counter
import subprocess,json,time

ROOT=Path(__file__).resolve().parent
exe=str(ROOT/'scratch-root-held-pair-ideal-rankpath-optimizer.exe')
counts=Counter()
def invoke(*args):
    r=subprocess.run([exe,*map(str,args)],capture_output=True,text=True,timeout=60)
    assert r.returncode==0,(args,r.stderr)
    return list(map(json.loads,r.stdout.splitlines()))
reports=invoke(1,14,45)
assert len(reports)==14 and [r['H']for r in reports]==list(range(1,15))
for row in reports:
    H=row['H'];x=tuple(row['input'])
    assert row['status']=='exact' and sorted(x)==list(range(2*H))
    assert all(x[i]<x[H+i]for i in range(H))
    assert row['sharedIdealStates']==2*H*3**(H-1)
    counts['exactSolverReports']+=1
    counts['reportedSharedIdealStates']+=row['sharedIdealStates']
    counts['reportedActiveColorTransitions']+=row['activeTransitions']

def numeric_pass(x,g):
    a=list(x);W=C=0;alpha=[0]*len(a)
    for i in range(g,len(a)):
        key=a[i];j=i
        while j>=g:
            C+=1
            if a[j-g]<=key:break
            alpha[a[j-g]]+=1;a[j]=a[j-g];j-=g;W+=1
        a[j]=key
    return tuple(a),W,C,alpha

def numeric_word(x,offsets):
    H=len(x)//2;a=x;W=C=0;alpha=[0]*(2*H)
    for d in offsets:
        a,w,c,fees=numeric_pass(a,H+d);W+=w;C+=c
        alpha=[v+u for v,u in zip(alpha,fees)]
    return a,W,C,alpha

# Independent whole numeric state DAG, no ideals, markers or global input DP.
def actual_orbit_mean(x):
    H=len(x)//2;scale=factorial(H);start=time.monotonic();local=Counter()
    @lru_cache(None)
    def exact(a):
        local['states']+=1
        if local['states']>500000 or time.monotonic()-start>40:raise RuntimeError('UNKNOWN actual orbit resource limit')
        total=active=0
        for d in range(H):
            nxt,w,c,_=numeric_pass(a,H+d);assert c==H-d
            assert all(nxt[i]<nxt[H+i]for i in range(H))
            if w:
                total+=w*scale+exact(nxt);active+=1;local['transitions']+=1
        assert not active or total%active==0
        return total//active if active else 0
    answer=F(exact(x),scale)
    counts['independentNumericOrbitStates']+=local['states']
    counts['independentNumericOrbitTransitions']+=local['transitions']
    return answer

for row in reports:
    assert actual_orbit_mean(tuple(row['input']))==F(row['numerator'],row['denominator'])
    counts['independentAttainingWholeNumericOrbits']+=1

# Second GLOBAL maximum verification only H<=4, literal ordinary enumeration.
for row in reports[:4]:
    H=row['H'];maximum=F(0)
    for x in permutations(range(2*H)):
        if not all(x[i]<x[H+i]for i in range(H)):continue
        total=0
        for word in permutations(range(H)):
            _,w,c,_=numeric_word(x,word);assert c==H*(H+1)//2;total+=w
            counts['independentGlobalTinyFullWords']+=1
        maximum=max(maximum,F(total,factorial(H)))
        counts['independentGlobalTinyOrdinaryInputs']+=1
    assert maximum==F(row['numerator'],row['denominator'])

# Sample genuinely feasible ideal rank edges; literal numeric marginal replay.
rng=Random(460)
for H in range(1,8):
    for case in range(8):
        t=[rng.randrange(3)for _ in range(H)];i=rng.randrange(H);t[i]=rng.randrange(2)
        low=sum((1<<j if d>=1 else 0)|(1<<(H+j)if d==2 else 0)for j,d in enumerate(t))
        z=i+(H if t[i]else 0)
        # Topological order within LOW, then marker, then HIGH.
        path=[j for j in range(2*H)if low>>j&1]+[z]+[j for j in range(2*H)if not(low>>j&1)and j!=z]
        x=[0]*(2*H)
        for rank,j in enumerate(path):x[j]=rank
        x=tuple(x);assert all(x[j]<x[H+j]for j in range(H))
        got=invoke(H,'--fee',low,z)[0];assert got['status']=='exact_fee'
        total=0
        for word in permutations(range(H)):
            _,_,_,alpha=numeric_word(x,word);total+=alpha[x[z]]
            counts['independentMarkedFullWords']+=1
        assert F(total,factorial(H))==F(got['scaledFee'],got['scale'])
        counts['independentIdealMarkedFeeCells']+=1

# H7 actual counter and a paid actual H-prefix preimage; exact whole schedules.
r=reports[6];H=7;y=tuple(r['input']);assert F(r['numerator'],r['denominator'])==F(272,45)>H-1
assert y==(12,10,8,4,5,2,0,13,11,9,6,7,3,1)
fullsum=0
for word in permutations(range(H)):
    _,w,c,_=numeric_word(y,word);assert c==28;fullsum+=w
    counts['counterexampleAllFullWords']+=1
assert fullsum==30464 and F(fullsum,factorial(H))==F(272,45)
x=y[H:]+y[:H];post,w,c,_=numeric_pass(x,H);assert post==y and w==c==H
total=0
for word in permutations(range(1,H)):
    _,tail,cmp,_=numeric_word(post,word);assert c+cmp==28
    total+=w+tail;counts['paidPreimageWholeScheduleWords']+=1
assert F(total,factorial(H-1))==F(587,45)>2*H-1

for args in ((7,7,1e-10),(15,15,45)):
    r=invoke(*args)[0];assert r['status']=='UNKNOWN'
    assert not any(k in r for k in ('numerator','input','denominator','scaledFee'))
    counts['resourceUnknownNoValueChecks']+=1
bad=subprocess.run([exe,'3','--fee','8','0'],capture_output=True,text=True)
assert bad.returncode!=0 and not bad.stdout;counts['invalidIdealPremiseRejections']+=1

lab=dict(section=460,reports=reports,scope='Solver-reported finite GLOBAL held-H input max WORD means; independent global upper only H<=4; all14 attaining fixed inputs independently exact numeric replay')
Path('scratch-root-held-pair-ideal-rankpath-optimizer-lab.json').write_text(json.dumps(lab,indent=2),encoding='utf-8')
audit=dict(section=460,counts=dict(counts),actualH7Counter='272/45 > 6',paidFirstHMacroCounter='587/45 > 13',
           allHLinearGate='OPEN',notLeanVerified=True,
           scope='Exponential exact finite nonlinear ideal primitive, not all-H O(H), not a final optimal deterministic schedule or uniform original INPUT law')
Path('scratch-root-held-pair-ideal-rankpath-optimizer-audit.json').write_text(json.dumps(audit,indent=2),encoding='utf-8')
print(json.dumps(audit))
