"""Exact family admission profiles for the still-unexcluded fixed-seed word.

Candidate and registered affine kernel imported READ-ONLY. Every saved
source later requires independent word/admission/fee verification.
"""
from pathlib import Path
from fractions import Fraction as F
from math import gcd
import importlib.util
import json
from scratch_root_fast_affine_pass import step

ROOT=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('balanced_readonly',ROOT/'scratch-root-balanced-burst-candidate.py')
balanced=importlib.util.module_from_spec(spec);spec.loader.exec_module(balanced)


def main():
    rows=[]
    for H in [32,64,128,256]:
        n=1<<H;word,params=balanced.candidate(n);best=[];checked=admitted=0
        for index,q in enumerate(word):
            if q%2==0:continue
            for e in range(1,13):
                d=1<<e
                if 8*(q//d+1)*d*d>n:continue
                t=(-pow(q,-1,d))%d;a=q//d+1;limit=None;blocking=None
                for g in word[:index]:
                    s=(t*g)%d;c=(g-1)//d
                    if s and c<a*(d-s):
                        price=c//s
                        if limit is None or price<limit:limit=price;blocking=g
                checked+=1
                if limit==0:continue
                b=limit if limit is not None else a
                admitted+=1
                L=b*d//(a+b)
                lower=F(n*L*(L+1),4*d)
                scans=sum(n-g for g in word)
                best.append(dict(index=index,q=str(q),d=d,t=t,a=str(a),b=str(b),
                                 cappedUnboundedB=limit is None,blockingOldGap=None if blocking is None else str(blocking),
                                 L=L,guaranteedMoveLower=str(lower),lowerToScans=str(lower/scans)))
        selected=sorted(best,key=lambda z:F(z['lowerToScans']),reverse=True)[:4]
        for row in selected:
            d=row['d'];t=row['t'];a=int(row['a']);b=int(row['b']);q=int(row['q']);index=row['index']
            f=[min(a*((t*r)%d),b*(d-(t*r)%d)) for r in range(d)]
            v=[d*x-sum(f) for x in f];initial=v[:];fees=[]
            assert max(map(abs,v))<=a*d*d<=n//8
            assert all(g+v[(r+g)%d]-v[r]>0 for g in word[:index] for r in range(d))
            for g in word:
                v,w,_=step(v,g);fees.append(w)
            assert v==[0]*d and all(x==0 for x in fees[:index])
            row.update(sourceOffsets=list(map(str,initial)),periodicFees=list(map(str,fees)),
                       wholePeriodicMoveDensity=str(F(sum(fees),d)))
        output=dict(H=H,parameters=params,word=list(map(str,word)),checkedFamilyCoordinates=checked,
                    admittedCoordinates=admitted,selected=selected,
                    scope='Exact tent-family admission profile and specified original periodic histories; not a family asymptotic bound or an all-input upper.')
        rows.append(output)
        (ROOT/'scratch-root-balanced-twisted-tent-prefix-probe.json').write_text(json.dumps(rows,indent=2),encoding='utf-8')
        print(json.dumps(dict(H=H,checked=checked,admitted=admitted,
                             selectedLowerToScans=[r['lowerToScans'] for r in selected])),flush=True)


if __name__=='__main__':main()
