"""Exact all-input suffix reserve certificates at actual candidate prefixes.

Uses the registered half-genus bound, not any periodic source maximum.
No bound on prefix cost or final matching complexity is inferred.
"""
from fractions import Fraction as F
from pathlib import Path
import heapq
import importlib.util
import json

ROOT=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('candidate_readonly',ROOT/'scratch-root-burst-gap-candidate-experiment.py')
candidate=importlib.util.module_from_spec(spec)
spec.loader.exec_module(candidate)


def apery(modulus,gaps):
    assert modulus in gaps and modulus+1 in gaps
    ceiling=modulus*modulus-1
    edges={}
    for q in gaps:
        residue=q % modulus
        if residue and q<=ceiling:
            edges[residue]=min(q,edges.get(residue,q))
    distance=[None]*modulus
    parents=[None]*modulus
    distance[0]=0
    todo=[(0,0)]
    while todo:
        length,r=heapq.heappop(todo)
        if length!=distance[r]:
            continue
        for s,cost in edges.items():
            target=(r+s) % modulus
            bound=length+cost
            if distance[target] is None or bound<distance[target]:
                distance[target]=bound
                parents[target]=(r,cost)
                heapq.heappush(todo,(bound,target))
    assert None not in distance
    assert all(value % modulus==r for r,value in enumerate(distance))
    numerator=sum(distance)-modulus*(modulus-1)//2
    assert numerator % modulus==0
    genus=numerator//modulus
    assert genus>=0
    return genus,distance,parents,edges


def main():
    output=[]
    for H in [32,64,128,256,512]:
        n=1<<H
        word,params=candidate.candidate(n)
        scans=F(sum(n-q for q in word),n)
        probes=[]
        for exponent in range(2,15):
            m=1<<exponent
            if m>8*scans or m>=n:
                continue
            k=m-1
            index=word.index(k)+1
            old=word[:index]
            genus,values,parents,edges=apery(k,old)
            tail=word[index:]
            residual_upper=n*genus//2
            tail_scans=sum(n-q for q in tail)
            record=dict(m=m,k=k,prefixLength=index,remainingPasses=len(tail),
                        genus=genus,residualMovesUniformUpper=str(residual_upper),
                        tailComparisonsUniformUpper=str(residual_upper+tail_scans),
                        reserveToWholeScans=str(F(residual_upper,sum(n-q for q in word))),
                        aperyValues=list(map(str,values)),
                        shortestParents=[None if z is None else [z[0],str(z[1])] for z in parents],
                        retainedEffectiveResidueEdges=[[s,str(q)] for s,q in edges.items()])
            probes.append(record)
        affordable=[r for r in probes if F(r['reserveToWholeScans'])<=1]
        selected=max(affordable,key=lambda r:r['m']) if affordable else min(probes,key=lambda r:r['genus'])
        result=dict(H=H,n=str(n),parameters=params,word=list(map(str,word)),
                    scansPerN=str(scans),selectedAnchor=selected['m'],
                    selectedGenus=selected['genus'],selectedReserveToScans=selected['reserveToWholeScans'],
                    probes=probes,
                    scope='Certified all-input tail reserves for these fixed schedules only; prefix costs unproved.')
        output.append(result)
        (ROOT/'scratch-root-burst-allinput-terminal-genus-probe.json').write_text(
            json.dumps(output,indent=2),encoding='utf-8')
        print(json.dumps({key:value for key,value in result.items() if key not in
                          ['parameters','word','probes','scansPerN']}),flush=True)


if __name__=='__main__':main()
