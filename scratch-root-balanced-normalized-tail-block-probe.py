"""Finite exact block ledger for Phi_m=T/m. No uniform gate asserted."""
from pathlib import Path
from fractions import Fraction
import json


def main():
    rows=[]
    for history in json.loads(Path('scratch-root-balanced-macro-tail-ledger.json').read_text()):
        n=history['n'];m=n;startT=history['stages'][0]['tailBefore'];initialT=startT
        block=[];blocks=[];total=Fraction(0)
        for stage in history['stages']:
            block.append(stage)
            if stage['gap']!=m//2:continue
            endT=stage['tailAfter'];W=sum(r['moves'] for r in block)
            C=sum(r['comparisons'] for r in block);P=len(block)
            drift=Fraction(W)+Fraction(endT,m//2)-Fraction(startT,m)
            total+=drift
            blocks.append(dict(m=m,endGap=m//2,passes=P,moves=W,comparisons=C,
                               tailBefore=startT,tailAfter=endT,
                               normalizedCostNumerator=drift.numerator,
                               normalizedCostDenominator=drift.denominator,
                               allowanceRatio=float(drift/(n*P))))
            m//=2;startT=endT;block=[]
        assert m==1 and not block and startT==0
        wholeW=sum(s['moves'] for s in history['stages'])
        assert total==Fraction(wholeW)-Fraction(initialT,n)
        row=dict(H=history['H'],n=n,blocks=blocks,
                 maxAllowanceRatio=max(b['allowanceRatio'] for b in blocks),
                 telescopingExact=True)
        rows.append(row)
        print(json.dumps({key:row[key] for key in ['H','n','maxAllowanceRatio','telescopingExact']}))
    Path('scratch-root-balanced-normalized-tail-block-probe.json').write_text(json.dumps(rows,indent=2),encoding='utf-8')


if __name__=='__main__':main()
