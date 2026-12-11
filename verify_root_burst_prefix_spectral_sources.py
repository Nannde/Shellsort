"""Independent integer source legality and direct quadratic whole orbit replay.

Saved integer patterns are source data, not mathematical sine approximations.
No candidate, driver, affine kernel, or registered verifier imported.
"""
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import hashlib
import json


def direct(v,q):
    d=len(v)
    if all(q+v[(a+q)%d]-v[a]>0 for a in range(d)):
        return v[:],0
    length=d//gcd(d,q);P=length*q
    out=[None]*d;fee=0
    for root in range(gcd(d,q)):
        indices=[(root+j*q)%d for j in range(length)]
        keys=[v[r]+j*q for j,r in enumerate(indices)]
        for i in range(length):
            for j in range(i+1,length):
                fee+=abs((keys[j]-keys[i])//P)
        residues=sorted(x%P for x in keys)
        mass=sum(keys)-sum(residues)
        assert mass%P==0 and len(set(residues))==length
        a,b=divmod(mass//P,length)
        ordered=residues[b:]+[x+P for x in residues[:b]]
        for j,r in enumerate(indices):out[r]=ordered[j]+a*P-j*q
    assert sum(v)==sum(out)==0
    assert len({(r+out[r])%d for r in range(d)})==d
    assert all(q+out[(r+q)%d]-out[r]>0 for r in range(d))
    return out,fee


def main():
    root=Path(__file__).resolve().parent
    path=root/'scratch-root-burst-prefix-spectral-source-probe.json'
    data=json.loads(path.read_text())
    legal=law=passes=0;results=[]
    for c in data:
        d=c['d'];n=1<<c['H'];word=list(map(int,c['word']));cut=c['prefixLength']
        assert word==sorted(set(word),reverse=True) and word[-1]==1
        assert word[cut-1]==(1<<c['b'])-1
        assert all(0<q<n for q in word)
        for row in c['rows']:
            p=row['integerPattern'];A=int(row['scale'])
            assert len(p)==d and A>0
            v=[d*A*a-A*sum(p) for a in p]
            assert sum(v)==0 and len({(r+v[r])%d for r in range(d)})==d
            assert max(map(abs,v))==int(row['sourceCap'])
            assert 64*(len(word)+1)*max(map(abs,v))<=n
            for q in word[:cut]:
                for r in range(d):
                    assert q+v[(r+q)%d]-v[r]>0
                    legal+=1
            fees=list(map(int,row['perPassMoves']))
            assert len(fees)==len(word) and all(w==0 for w in fees[:cut])
            assert F(sum(fees),d)==F(row['periodicMovesPerN'])
            assert row['activePasses']==sum(bool(w) for w in fees)
            law+=1
        selected=max(c['rows'],key=lambda r:F(r['periodicMovesPerN']))
        p=selected['integerPattern'];A=int(selected['scale'])
        v=[d*A*a-A*sum(p) for a in p]
        for q,expected in zip(word,selected['perPassMoves']):
            v,w=direct(v,q)
            assert w==int(expected) and max(map(abs,v))<=int(selected['sourceCap'])
            passes+=1
        assert v==[0]*d
        result=dict(H=c['H'],d=d,frequency=selected['frequency'],
                    completePasses=len(word),periodicMovesPerN=selected['periodicMovesPerN'],
                    exactMoveScanRatio=str(F(selected['periodicMovesPerN'])/F(sum(n-q for q in word),n)))
        results.append(result)
        print(json.dumps(result),flush=True)
    audit=dict(scope='Specific integer spectral seeds with complete earlier prefix; no all-input upper or candidate counterexample.',
               sourceLaws=law,exactPrefixCoordinates=legal,directCompletePeriodicPasses=passes,
               independentCompleteHistories=len(results),rows=results,
               dataSHA256=hashlib.sha256(path.read_bytes()).hexdigest())
    (root/'scratch-root-burst-prefix-spectral-source-audit.json').write_text(
        json.dumps(audit,indent=2),encoding='utf-8')
    print(json.dumps({k:v for k,v in audit.items() if k!='rows'}),flush=True)


if __name__=='__main__':main()
