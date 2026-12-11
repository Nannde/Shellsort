"""The §345 one-input ramp under a new order of the IDENTICAL fixed gap set."""
from pathlib import Path
from fractions import Fraction as F
import importlib.util
import json
from scratch_root_fast_affine_pass import step

ROOT=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('preanchor_readonly',ROOT/'scratch-root-preanchor-burst-candidate.py')
preanchor=importlib.util.module_from_spec(spec);spec.loader.exec_module(preanchor)


def main():
    old_data=json.loads((ROOT/'scratch-root-burst-coherent-sawtooth-probe.json').read_text())
    rows=[]
    for c in old_data:
        n=int(c['n']);word,params=preanchor.candidate(n);oldword=list(map(int,c['word']))
        assert set(word)==set(oldword) and len(word)==len(oldword)
        scan=sum(n-q for q in word);assert scan==sum(n-q for q in oldword)
        d=c['d'];A=int(c['initialSlope']);v=[A*(2*a-(d-1))//2 for a in range(d)]
        fees=[];spans=[]
        for q in word:
            v,w,s=step(v,q);fees.append(w);spans.append(s)
        assert v==[0]*d
        density=F(sum(fees),d)
        row=dict(H=c['H'],n=c['n'],d=d,word=list(map(str,word)),parameters=params,
                 initialSlope=c['initialSlope'],oldMovesPerN=c['periodicMovesPerN'],
                 reorderedMovesPerN=str(density),exactMoveScanRatio=str(density/F(scan,n)),
                 reorderedToDescendingMoves=str(density/F(c['periodicMovesPerN'])),
                 perPassMoves=list(map(str,fees)),perPassRankSpans=list(map(str,spans)),
                 scope='Same specific source and same gap set/scans under another fixed order, not an all-input upper.')
        rows.append(row)
        (ROOT/'scratch-root-preanchor-burst-coherent-probe.json').write_text(json.dumps(rows,indent=2),encoding='utf-8')
        print(json.dumps({k:v for k,v in row.items() if k not in ['word','parameters','initialSlope','perPassMoves','perPassRankSpans','n']}),flush=True)


if __name__=='__main__':main()
