"""One recursive sawtooth source, full original candidate orbit.

All current sampled connectors execute. Discovery data is unregistered.
Finite transfer requires the separate central-key trace proof.
"""
from fractions import Fraction as F
from pathlib import Path
import importlib.util
import json
from scratch_root_fast_affine_pass import step

ROOT=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('candidate_readonly',ROOT/'scratch-root-burst-gap-candidate-experiment.py')
candidate=importlib.util.module_from_spec(spec)
spec.loader.exec_module(candidate)


def main():
    output=[]
    for H in [64,128,256,512,1024]:
        n=1<<H;word,params=candidate.candidate(n);K=params['K']
        d=1<<(K-3);selected=[(1<<(H-j))-1 for j in range(K,H//2+1,K)]
        slopes={};A=0
        for q in reversed(selected):
            A=2*q-A;slopes[q]=A
            assert q<A<=2*q and A%2==0
        initial=[A*(2*a-(d-1))//2 for a in range(d)]
        v=initial[:];fees=[];checks=[];cursor=0
        for q in word:
            old=v[:]
            v,w,_=step(v,q)
            if q in slopes:
                assert old==[slopes[q]*(2*a-(d-1))//2 for a in range(d)]
                nextA=2*q-slopes[q]
                assert v==[nextA*(2*a-(d-1))//2 for a in range(d)]
                assert w==d*(d-1)//2
                checks.append(dict(q=str(q),inputSlope=str(slopes[q]),outputSlope=str(nextA),fee=w))
                cursor+=1
            else:
                assert w==0 and v==old,(H,q,w)
            fees.append(w)
        assert cursor==len(selected) and v==[0]*d
        scans=F(sum(n-q for q in word),n)
        density=F(sum(fees),d)
        row=dict(H=H,n=str(n),K=K,d=d,word=list(map(str,word)),selected=list(map(str,selected)),
                 initialSlope=str(A),initialCap=str(max(map(abs,initial))),periodicMovesPerN=str(density),
                 expectedMovesPerN=str(F(len(selected)*(d-1),2)),periodicMovesToScans=str(density/scans),
                 stages=checks,perPassMoves=list(map(str,fees)),
                 scope='One actual periodic whole-word source; finite all-time core transfer needs independent proof.')
        output.append(row)
        (ROOT/'scratch-root-burst-coherent-sawtooth-probe.json').write_text(json.dumps(output,indent=2),encoding='utf-8')
        print(json.dumps({k:v for k,v in row.items() if k not in ['word','selected','stages','perPassMoves']}),flush=True)


if __name__=='__main__':main()
