"""Exact §346 inventory for original and balanced actual fixed words.

Inventory is a necessary lower-bound diagnostic, never an actual cost upper.
"""
from bisect import bisect_left
from fractions import Fraction as F
from pathlib import Path
import importlib.util
import json

ROOT=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('balanced_readonly',ROOT/'scratch-root-balanced-burst-candidate.py')
balanced=importlib.util.module_from_spec(spec);spec.loader.exec_module(balanced)


def base(n):
    out={1};a=1
    while (1<<a)-1<n:
        for q in [1<<a,(1<<a)-1]:
            if 0<q<n:out.add(q)
        a+=1
    return out


def main():
    old=json.loads((ROOT/'scratch-root-burst-coherent-sawtooth-probe.json').read_text())
    results=[]
    for c in old:
        n=int(c['n']);H=c['H']
        newword,params=balanced.candidate(n)
        for name,word in [('rejected-descending',list(map(int,c['word']))),('balanced',newword)]:
            extras=sorted(set(word)-base(n));profiles=[]
            a=1
            while 8*(1<<a)**2<=n:
                d=1<<a;clean=[];b=a
                while 8*d*(1<<b)<=n:
                    m=1<<b;index=bisect_left(extras,m)
                    closest=extras[index] if index<len(extras) else None
                    if closest is None or closest>=2*d*m:clean.append(b)
                    b+=1
                profiles.append(dict(d=str(d),a=a,cleanAnchorExponents=clean,count=len(clean),
                                     weightedInventory=str(d*len(clean))))
                a+=1
            chosen=max(profiles,key=lambda p:int(p['weightedInventory']))
            scan=sum(n-q for q in word);lower=n*int(chosen['weightedInventory'])//8
            row=dict(H=H,n=str(n),name=name,word=list(map(str,word)),passes=len(word),scans=str(scan),
                     profiles=profiles,selectedD=chosen['d'],selectedCount=chosen['count'],
                     selectedInventory=chosen['weightedInventory'],sameInputMoveLower=str(lower),
                     lowerToScans=str(F(lower,scan)),inventoryToPasses=str(F(int(chosen['weightedInventory']),len(word))),
                     scope='Exact clean-anchor inventory gives a same-source lower only; meeting it does not prove an upper.')
            results.append(row)
            (ROOT/'scratch-root-clean-anchor-inventory-profile.json').write_text(json.dumps(results,indent=2),encoding='utf-8')
            print(json.dumps({k:v for k,v in row.items() if k not in ['word','profiles','n']}),flush=True)


if __name__=='__main__':main()
