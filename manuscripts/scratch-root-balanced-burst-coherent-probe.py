"""Known coherent ramp through the new whole word, all samples executed."""
from pathlib import Path
from fractions import Fraction as F
import importlib.util
import json
from scratch_root_fast_affine_pass import step

ROOT=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('balanced_readonly',ROOT/'scratch-root-balanced-burst-candidate.py')
balanced=importlib.util.module_from_spec(spec);spec.loader.exec_module(balanced)


def main():
    output=[]
    for H in [64,128,256,512,1024]:
        n=1<<H;word,params=balanced.candidate(n);K=params['K'];d=1<<(K-3)
        selected=[(1<<(H-j))-1 for j in range(K,H//2+1,K)]
        slopes={};A=0
        for q in reversed(selected):A=2*q-A;slopes[q]=A
        v=[A*(2*a-(d-1))//2 for a in range(d)];initial=v[:];fees=[]
        for q in word:
            before=v[:];v,w,_=step(v,q)
            if q in slopes:
                assert before==[slopes[q]*(2*a-(d-1))//2 for a in range(d)]
                assert v==[(2*q-slopes[q])*(2*a-(d-1))//2 for a in range(d)]
                assert w==d*(d-1)//2
            else:assert v==before and w==0
            fees.append(w)
        assert v==[0]*d
        scans=sum(n-q for q in word);density=F(sum(fees),d)
        row=dict(H=H,n=str(n),parameters=params,word=list(map(str,word)),d=d,
                 selectedCount=len(selected),initialSlope=str(A),sourceCap=str(max(map(abs,initial))),
                 periodicMovesPerN=str(density),scansPerN=str(F(scans,n)),
                 exactMoveScanRatio=str(density/F(scans,n)),perPassMoves=list(map(str,fees)),
                 scope='One tested periodic family on new candidate; no finite or all-input cost upper.')
        output.append(row)
        (ROOT/'scratch-root-balanced-burst-coherent-probe.json').write_text(json.dumps(output,indent=2),encoding='utf-8')
        print(json.dumps({k:v for k,v in row.items() if k not in ['parameters','word','perPassMoves','initialSlope','scansPerN','sourceCap']}),flush=True)


if __name__=='__main__':main()
