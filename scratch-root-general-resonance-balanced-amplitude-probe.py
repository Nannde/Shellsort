"""Exact variable-bin certificate amplitude on actual balanced prefixes.

Frozen constructor read-only. No all-word lower inferred from diagnostics.
"""
from pathlib import Path
import json
import importlib.util
from fractions import Fraction as F

spec=importlib.util.spec_from_file_location('balanced','scratch-root-balanced-burst-candidate.py')
balanced=importlib.util.module_from_spec(spec);spec.loader.exec_module(balanced)


def feasible(prefix,d,A):
    product=1;limit=d//16
    for g in set(prefix):
        c=(g-1)//d
        if g%d==0:continue
        assert c>=1
        if c<A//2:
            product*=(A+c-1)//c
            if product>limit:return False
    return True


def main():
    rows=[]
    for K in range(4,11):
        B=1<<K;H=K*B;N=1<<H;m=1<<(H//2);d=m-1;gaps,_=balanced.candidate(N)
        prefix=[g for g in gaps if g>=d];suffix=[g for g in gaps if g<d]
        G=max(suffix)
        if not feasible(prefix,d,32):continue
        lo=32;hi=min(N//d,64)
        while hi<N//d and feasible(prefix,d,hi):
            lo=hi;hi=min(N//d,2*hi)
        while lo<hi:
            A=(lo+hi+1)//2
            if feasible(prefix,d,A):lo=A
            else:hi=A-1
        A=lo;assert feasible(prefix,d,A) and not feasible(prefix,d,A+1)
        lower=F(d*A,8192*(2*G-1));ratio=lower/H
        row=dict(K=K,H=H,B=B,certifiedAmplitude=str(A),
                 amplitudeOverB=str(F(A,B)),amplitudeOverBSqrtB=float(F(A*A,B**3)),
                 suffixMaximum=str(G),wholeMovesPerNLower=str(lower),
                 lowerOverNLogN=str(ratio),prefixPasses=len(prefix))
        rows.append(row);print(json.dumps({key:row[key] for key in ['K','H','B','certifiedAmplitude','amplitudeOverB','amplitudeOverBSqrtB']}),flush=True)
        Path('scratch-root-general-resonance-balanced-amplitude-probe.json').write_text(json.dumps(rows,indent=2),encoding='utf-8')
    Path('scratch-root-general-resonance-balanced-amplitude-probe.json').write_text(json.dumps(rows,indent=2),encoding='utf-8')


if __name__=='__main__':main()
