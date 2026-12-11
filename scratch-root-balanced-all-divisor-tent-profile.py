"""Selected global periods/all targets/all gcd atoms, exact certificate slopes.

Does not prove asymptotic safety or all-input upper. Frozen constructor and
kernel are used READ-ONLY; saved whole original histories need audit.
"""
from pathlib import Path
from math import gcd
from fractions import Fraction as F
import importlib.util
import json
from scratch_root_fast_affine_pass import step

ROOT=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('balanced_readonly',ROOT/'scratch-root-balanced-burst-candidate.py')
balanced=importlib.util.module_from_spec(spec);spec.loader.exec_module(balanced)


def main():
    output=[]
    # Finite GLOBAL-period inventory, not only quotient periods or odd targets.
    periods=sorted({u*(1<<e) for u in [1,3,5,7] for e in range(0,13)
                    if 2<=u*(1<<e)<=4096})
    for H in [32,64,128]:
        n=1<<H;word,params=balanced.candidate(n);scans=sum(n-q for q in word)
        choices=[];checked=admitted=zeroatom=0
        for index,q in enumerate(word):
            for d in periods:
                k=gcd(q,d);D=d//k
                if D==1:zeroatom+=1;continue
                Q0=q//k;t=(-pow(Q0,-1,D))%D;a=Q0//D+1
                if 8*k*a*D*D>n:continue
                cap=None;block=None
                for g in word[:index]:
                    z,e=divmod(g,k);ss={(t*z)%D}
                    if e:ss.add((t*(z+1))%D)
                    c=(g-1)//d
                    for s in ss:
                        if s and c<a*(D-s):
                            price=c//s
                            if cap is None or price<cap:cap=price;block=(g,s)
                    if cap==0:break
                checked+=1
                if cap==0:continue
                admitted+=1;b=a*(D-1) if cap is None else min(cap,a*(D-1))
                L=b*D//(a+b);lower=F(n*L*(L+1),4*D)
                choices.append(dict(index=index,q=str(q),d=d,k=k,D=D,t=t,a=str(a),b=str(b),
                    prefixCap=None if cap is None else str(cap),block=block,L=L,
                    certificateLower=str(lower),certificateToScans=str(lower/scans)))
        # Retain separate coprime/noncoprime best actual original sources.
        selected=[]
        for noncoprime in [False,True]:
            group=[r for r in choices if (r['k']>1)==noncoprime]
            selected+=sorted(group,key=lambda r:F(r['certificateToScans']),reverse=True)[:2]
        for row in selected:
            k,D,t=row['k'],row['D'],row['t'];d=row['d'];a=int(row['a']);b=int(row['b'])
            f=[min(a*((t*u)%D),b*(D-(t*u)%D)) for u in range(D)];S=sum(f)
            v=[k*(D*f[r//k]-S) for r in range(d)];original=v[:];fees=[]
            assert max(map(abs,v))<=k*a*D*D<=n//8
            assert all(g+v[(r+g)%d]-v[r]>0 for g in word[:row['index']] for r in range(d))
            for g in word:v,w,_=step(v,g);fees.append(w)
            assert v==[0]*d and all(x==0 for x in fees[:row['index']])
            row.update(sourceOffsets=list(map(str,original)),periodicFees=list(map(str,fees)),
                       wholePeriodMoveDensity=str(F(sum(fees),d)))
        result=dict(H=H,word=list(map(str,word)),periods=periods,parameters=params,
                    checkedCoordinates=checked,admittedCoordinates=admitted,
                    zeroQuotientCoordinates=zeroatom,selected=selected,
                    scope='Finite specified global periods/all targets/all gcd source profiles; NOT all-N or all-input bound.')
        output.append(result)
        (ROOT/'scratch-root-balanced-all-divisor-tent-profile.json').write_text(json.dumps(output,indent=2),encoding='utf-8')
        print(json.dumps(dict(H=H,checked=checked,admitted=admitted,
            selected=[{key:r[key] for key in ['index','d','k','D','L','certificateToScans']} for r in selected])),flush=True)


if __name__=='__main__':main()
