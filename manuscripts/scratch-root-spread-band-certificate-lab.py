"""Bounded exact-character source search, not an all-input upper or oracle.

Checks sufficient integer Lipschitz admissions for the entire large support.
No frozen verifier import. Writes its own incremental diagnostic rows.
"""
from pathlib import Path
from math import gcd
import json


def characterize(N,S,d):
    best=0;bestt=None;trials=0
    for t in range(1,d):
        if d//gcd(t,d)<16:continue
        cap=N//d
        for g in S:
            if g<d:continue
            phase=t*g%d
            phase=min(phase,d-phase)
            if phase:
                cap=min(cap,((g-1)//d)*d//phase)
                if cap<=best:break
        trials+=1
        if cap>best:best,bestt=cap,t
    if best>=32:
        for g in S:
            if g>=d:
                phase=bestt*g%d;phase=min(phase,d-phase)
                assert best*phase<=((g-1)//d)*d
    return dict(d=d,amplitude=best,character=bestt,characterTrials=trials,
                actualLowerPerN=dict(numerator=d*best,denominator=8192*(2*d-3))
                if best>=32 else None,
                scope='Maximum of THIS conservative character admission at THIS d only')


def main():
    actual=json.loads(Path('scratch-root-spread-band-actual-lab.json').read_text(encoding='utf-8'))
    rows=[]
    for batch in actual['rows']:
        R,J,N=batch['R'],batch['J'],batch['N']
        if N>65536 or R>16:continue
        S=batch['word'];ds={16,17,31,32,63,64,127,128,255,256,511,512,1023,1024}
        for k in range(1,J-1):
            h=R**k
            for d in [h-1,h,h+1,2*h-1,2*h,2*h+1]:
                if 16<=d<=min(2048,N//32):ds.add(d)
        reports=[characterize(N,S,d) for d in sorted(ds) if d<=N//32]
        rows.append(dict(R=R,J=J,N=N,variant=batch['variant'],reports=reports))
        Path('scratch-root-spread-band-certificate-lab.json').write_text(json.dumps(
            dict(scope='Finite exact-character sufficient source diagnostics; '
                       'no universal safety, worst-cost oracle, or average theorem.',rows=rows),
            indent=2),encoding='utf-8')
        print(json.dumps(dict(R=R,J=J,N=N,variant=batch['variant'],thresholds=len(reports),
                              maxCertifiedAmplitude=max(r['amplitude'] for r in reports))))


if __name__=='__main__':main()
