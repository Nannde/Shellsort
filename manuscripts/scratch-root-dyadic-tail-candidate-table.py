"""Candidate-specific exact tail budgets; prefix is always unpaid."""
from fractions import Fraction as F
from pathlib import Path
import importlib.util
import json

ROOT=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('candidate_readonly',ROOT/'scratch-root-burst-gap-candidate-experiment.py')
candidate=importlib.util.module_from_spec(spec)
spec.loader.exec_module(candidate)


def budget(n,m,tail):
    b=m.bit_length()-1
    backbone={q for j in range(1,b) for q in [1<<j,(1<<j)-1]}
    assert backbone <= set(tail)
    total=2*sum(n*((1<<j)-1)//2 for j in range(1,b))
    extra=[]
    for q in tail:
        if q in backbone:
            continue
        s=1<<q.bit_length()
        assert s<=m and s//2<q<s-1
        L=((s-1)*(s-2)-1)//q
        fee=n*L//2
        total+=fee
        extra.append(dict(q=str(q),s=str(s),quotientHoleCap=str(L),moveUpper=str(fee)))
    return total,extra


def main():
    data=[]
    for H in [32,64,128,256,512]:
        n=1<<H
        word,params=candidate.candidate(n)
        scans=sum(n-q for q in word)
        probes=[]
        for b in range(1,H):
            m=1<<b
            index=word.index(m-1)+1
            tail=word[index:]
            upper,extras=budget(n,m,tail)
            K,R=params['K'],params['R']
            delta=(-(H-b))%K
            phase_upper=n*(F(m-b-1)+F(R*m,1<<delta)/(1-F(1,1<<K)))
            assert upper<=phase_upper
            probes.append(dict(m=str(m),b=b,prefixLength=index,remainingPasses=len(tail),
                               moveUpper=str(upper),movesPerN=str(F(upper,n)),
                               comparisonUpper=str(upper+sum(n-q for q in tail)),
                               moveToWholeScans=str(F(upper,scans)),burstDistance=delta,
                               phaseUpperPerN=str(phase_upper/n),extras=extras))
        affordable=[row for row in probes if int(row['moveUpper'])<=scans]
        selected=max(affordable,key=lambda row:int(row['m']))
        config=dict(H=H,n=str(n),word=list(map(str,word)),parameters=params,
                    selected=selected,probes=probes,
                    scope='Uniform input tail upper at fixed saved candidate checkpoints; earlier prefix unpaid.')
        data.append(config)
        print(json.dumps(dict(H=H,**{k:v for k,v in selected.items() if k!='extras'})),flush=True)
    (ROOT/'scratch-root-dyadic-tail-candidate-table.json').write_text(json.dumps(data,indent=2),encoding='utf-8')


if __name__=='__main__':main()
