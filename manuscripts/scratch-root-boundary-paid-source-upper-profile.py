"""Apply section348 to saved full original periodic histories.

Exact arithmetic only. Does not replay finite arrays or alter prior evidence.
The previously independent audit fully replays seven histories; two H96
histories retain their earlier partial-replay scope.
"""
from fractions import Fraction as F
from pathlib import Path
import hashlib
import json


def main():
    root=Path(__file__).resolve().parent
    source=root/'scratch-root-balanced-burst-paid-block-probe.json'
    data=json.loads(source.read_text())
    rows=[]
    for c in data:
        n=1<<c['H'];d=c['d'];V=max(abs(int(v)) for v in c['initialWindow'])
        scans=sum(n-int(q) for q in c['word'])
        period=F(c['periodicMovesPerN'])*d
        assert period.denominator==1
        M=max(n-2*V,0)
        copies=(M+d-1)//d
        boundary=4*V*V
        upper=copies*period+boundary
        rows.append(dict(H=c['H'],d=d,name=c['name'],N=str(n),V=str(V),
                         exactVtoN=str(F(V,n)),protectedNumericCount=str(M),
                         wholePeriodMoves=str(period),wholeScans=str(scans),
                         conservativeBoundaryUpper=str(boundary),
                         finiteWholeMoveUpper=str(upper),
                         exactUpperToScans=str(upper/scans),
                         finiteWholeComparisonUpper=str(upper+scans),
                         scope=('Existing seven-history independent full periodic replay plus analytic section348 source-specific finite upper.'
                                if c['H']!=96 else
                                'Arithmetic application to saved periodic total; previous independent replay covered ONLY initial inert prefix and first active pass.')))
    out=dict(theorem='Section348: ceil((N-2V)_+/d)*actual whole-period fee + 4V^2; source-specific only.',
             sourceFile=source.name,sourceSha256=hashlib.sha256(source.read_bytes()).hexdigest(),rows=rows)
    (root/'scratch-root-boundary-paid-source-upper-profile.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
    for c in rows:
        if c['H']==32:
            print(json.dumps({k:c[k] for k in ['H','d','name','N','V','finiteWholeMoveUpper','exactUpperToScans']}),flush=True)


if __name__=='__main__':main()
