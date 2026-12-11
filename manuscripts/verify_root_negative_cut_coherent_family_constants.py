"""Exact arithmetic diagnostics of the analytic coherent-family gate.

Not a full-input or finite-boundary theorem. No frozen verifier imported.
"""
from pathlib import Path
from fractions import Fraction as F
import json


def main():
    cases=levels=0;maximum=F(0)
    for H in range(64,8193):
        K=1
        while (K+1)*2**(K+1)<=H:K+=1
        B=1<<K;d=B//8;R=(H+K-1)//K;J=H//(2*K)
        assert K>=4 and R>=B==8*d and R>=16 and J>=1
        # The narrowest active block's preceding sampled-band width.
        minimumExponent=H-(J-1)*K-1
        assert 1<<minimumExponent>R
        price=F(d-1,2)+F(3*(d-1),B)
        assert price/R<=F(11,128)<F(1,8)
        maximum=max(maximum,price/R)
        cases+=1;levels+=J
    result=dict(scope='Exact parameter checks for the analytic periodic coherent-family negative-cut gate only; not a finite-array or all-input upper.',
                Hmin=64,Hmax=8192,parameterCases=cases,coveredActiveLevels=levels,
                largestAnalyticPriceRatio=str(maximum))
    Path('scratch-root-negative-cut-coherent-family-constants-audit.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(result))


if __name__=='__main__':main()
