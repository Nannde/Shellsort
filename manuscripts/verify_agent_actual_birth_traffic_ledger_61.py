"""Exact complete-pass home-transport birth ledger on one actual jitter word."""
from collections import Counter
from fractions import Fraction
import json
from pathlib import Path
import random
import subprocess

from verify_agent_budget_guarded_extraction_61 import sortpass


def positions(x):
    p=[0]*len(x)
    for i,a in enumerate(x):p[a]=i
    return p


def ledger(name,x,word,totals):
    n=len(x);depletion=Fraction(0);births=Fraction(0);near_total=Fraction(0);far_total=Fraction(0);turning=0;cost=0;rows=[]
    for q in word:
        before=positions(x);F=sum(abs(p-a) for a,p in enumerate(before))
        x,_,w,_=sortpass(x,q);after=positions(x)
        G=sum(abs(p-a) for a,p in enumerate(after))
        net=sum(abs(v-u) for u,v in zip(before,after))
        assert all((v-u)%q==0 for u,v in zip(before,after))
        birth=sum((abs(v-a)+abs(v-u)-abs(u-a))//2 for a,(u,v) in enumerate(zip(before,after)))
        near=0
        for a,(u,v) in enumerate(zip(before,after)):
            if v<u:local=max(0,min(u,a)-max(v,a-q))
            elif v>u:local=max(0,min(v,a+q)-max(u,a))
            else:local=0
            assert 0<=local<=q
            near+=local
        far=birth-near
        moved=sum(u!=v for u,v in zip(before,after))
        assert moved<=min(n,2*(n-q))
        assert 0<=near<=moved*q<=min(n,2*(n-q))*q and far>=0 and birth<=q*w
        assert all((abs(v-a)+abs(v-u)-abs(u-a))%2==0 for a,(u,v) in enumerate(zip(before,after)))
        assert F>=G and net==F-G+2*birth and net%q==0
        credit=net//q-w
        assert 0<=credit<=w
        assert Fraction(F-G,q)+Fraction(2*birth,q)-credit==w
        depletion+=Fraction(F-G,q);births+=Fraction(birth,q);near_total+=Fraction(near,q);far_total+=Fraction(far,q);turning+=credit;cost+=w
        totals['exact_actual_pass_ledgers']+=1
        if name=='mobile_transposition' and 2*q>1019:assert far==0
        if w:rows.append(dict(q=q,moves=w,Fdrop=F-G,birth_length=birth,near_birth=near,far_birth=far,turning_credit=credit))
    assert x==list(range(n)) and depletion+2*births-turning==cost
    assert near_total+far_total==births and near_total<=2*sum(n-q for q in word)
    return dict(name=name,moves=cost,normalized_depletion=str(depletion),
                normalized_births=str(births),turning_credit=turning,
                depletion_float=float(depletion),birth_float=float(births),near_birth_float=float(near_total),far_birth_float=float(far_total),
                paid_passes=rows)


def independent_large_gap_cases(totals):
    rng=random.Random(61937)
    for n in range(3,81):
        for q in range(max(1,n-10),n):
            x=list(range(n));rng.shuffle(x);before=positions(x)
            y,_,w,_=sortpass(x,q);after=positions(y);near=0
            for a,(u,v) in enumerate(zip(before,after)):
                # Enumerate actual unit cuts independently of the closed formula.
                if v<u:
                    near+=sum(c<=a and a-(c-1)<=q for c in range(v+1,u+1))
                elif v>u:
                    near+=sum(c>a and c-a<=q for c in range(u+1,v+1))
            active_positions={i for i in range(n) if i>=q or i+q<n}
            assert len(active_positions)<=2*(n-q)
            assert all(before[a] in active_positions for a in range(n) if before[a]!=after[a])
            assert near<=len(active_positions)*q<=2*(n-q)*q
            totals['independent_large_gap_near_cut_checks']+=1
    far_examples=[]
    for n in (16,32,64):
        high=list(range(n//2,n));low=list(range(n//2));x=[]
        for a,b in zip(reversed(high),low):x.extend((a,b))
        row=ledger(f'arbitrary_parity_{n}',x,[2,1],totals)
        assert row['far_birth_float']>0
        far_examples.append({k:v for k,v in row.items() if k!='paid_passes'})
    return far_examples


def main():
    totals=Counter();far_examples=independent_large_gap_cases(totals);n=1024;rng=random.Random(61931)
    saved=json.loads(Path('scratch-agent-atom-two-paid-step-matching-net-audit-61.json').read_text())
    word=saved['words'][f'{n}_jitter'];sources={}
    sources['identity']=list(range(n));sources['reverse']=list(range(n-1,-1,-1))
    sources['half_rotation']=list(range(n//2,n))+list(range(n//2))
    sources['mobile_transposition']=list(range(n))
    sources['mobile_transposition'][0],sources['mobile_transposition'][1019]=1019,0
    for k in range(3):
        x=list(range(n));rng.shuffle(x);sources[f'random_{k}']=x
    rows=[ledger(name,x,word,totals) for name,x in sources.items()]
    payload=f'{n} {len(word)} {len(sources)}\n'+' '.join(map(str,word))+'\n'
    payload+='\n'.join(name+' '+' '.join(map(str,x)) for name,x in sources.items())+'\n'
    exe=Path('scratch_agent_all_local_actual_source_runner_61.exe').resolve()
    output=subprocess.run([str(exe)],input=payload,text=True,capture_output=True,check=True).stdout
    actual={line.split()[0]:int(line.split()[1]) for line in output.splitlines()}
    assert all(actual[row['name']]==row['moves'] for row in rows)
    totals['independent_Cpp_whole_orbits']=len(rows)
    result=dict(all_checks_passed=True,N=n,budget=sum(n-q for q in word),summary=dict(totals),rows=rows,arbitrary_word_far_examples=far_examples,
                scope='exact ledger and conditional upper interface; normalized birth bound remains unproved')
    Path('scratch-agent-actual-birth-traffic-ledger-audit-61.json').write_text(json.dumps(result,indent=2))
    print(json.dumps(dict(totals),sort_keys=True))
    print(json.dumps([{k:v for k,v in row.items() if k!='paid_passes' and k not in ('normalized_births','normalized_depletion')} for row in rows],indent=2))


if __name__=='__main__':main()
