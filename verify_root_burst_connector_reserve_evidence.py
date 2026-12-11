"""Independent actual-orbit replay for mutable connector evidence.

No candidate/discovery/runner imports. Reads saved literal gap words, verifies
the source from raw keys, and replays their small finite actual histories.
Large snapshots get exact structural checks only, explicitly distinguished.
"""
from fractions import Fraction as F
from pathlib import Path
import hashlib
import json


def inversions(x):
    return sum(a > b for i, a in enumerate(x) for b in x[i+1:])


def source(n, k):
    base=k*(n//k)
    raw=[k*(i//k)-(k-1)*(i % k) for i in range(base)]
    order={a: i for i, a in enumerate(sorted(raw))}
    return [order[a] for a in raw]+list(range(base,n))


def literal(x, q):
    a=list(x)
    w=c=0
    for i in range(q,len(a)):
        key,j=a[i],i
        while j>=q:
            c+=1
            if a[j-q]<key:
                break
            a[j]=a[j-q]
            j-=q
            w+=1
        a[j]=key
    return a,w,c


def main():
    root=Path(__file__).resolve().parent
    data=json.loads((root/'scratch-root-burst-connector-reserve-probe.json').read_text())
    cpp=root/'scratch_root_burst_connector_reserve_runner.cpp'
    assert data['runnerSHA256']==hashlib.sha256(cpp.read_bytes()).hexdigest()
    replayed=coordinate_checks=0
    structural=[]
    for row in data['rows']:
        n,k,word=row['n'],row['k'],row['gaps']
        assert word==sorted(set(word),reverse=True) and word[-1]==1
        assert all(0<q<n for q in word)
        arrays=[row[key] for key in ['passMoves','passComparisons','inversionDrops','remainingInversions']]
        assert all(len(a)==len(word) for a in arrays)
        base=k*(n//k)
        initial=F(base*(k*k-1),6)-F(k*(k*k-1)*(k-2),24)
        assert initial==row['initialInversions']
        before=initial
        for j,q in enumerate(word):
            w,c,drop,remaining=(a[j] for a in arrays)
            assert w<=drop<=(2*q-1)*w
            assert w<=c<=w+n-q and c>=n-q
            assert remaining==before-drop and remaining>=0
            if q//k>=q % k:
                assert w==drop==0
            before=remaining
            coordinate_checks+=1
        assert before==0 and sum(arrays[0])==row['W'] and sum(arrays[1])==row['C']
        assert sum(arrays[2])==initial and row['B']==sum(n-q for q in word)
        if n<=2048:
            x=source(n,k)
            assert inversions(x)==initial
            before=initial
            for j,q in enumerate(word):
                y,w,c=literal(x,q)
                after=inversions(y)
                assert (w,c,before-after,after)==tuple(a[j] for a in arrays)
                assert all(y[i]<y[i+h] for h in [k,k+1] for i in range(n-h))
                x,before=y,after
                replayed+=1
            assert x==list(range(n))
        structural.append(dict(n=n,k=k,sourceMoves=row['W'],sourceComparisons=row['C'],
                               scans=row['B'],firstEffectiveConnector=row['firstEffectiveConnector'],
                               independentLiteralReplay=n<=2048))
    hashes={name:hashlib.sha256((root/name).read_bytes()).hexdigest() for name in
            ['scratch_root_burst_connector_reserve_runner.cpp',
             'scratch-root-burst-connector-reserve-probe.py',
             'scratch-root-burst-connector-reserve-probe.json']}
    audit=dict(scope='Finite evidence only; large rows structurally checked, not independently rerun.',
               rows=structural, independentlyReplayedPasses=replayed,
               exactStructuralCoordinates=coordinate_checks, sourceHashes=hashes)
    (root/'scratch-root-burst-connector-reserve-evidence-audit.json').write_text(
        json.dumps(audit,indent=2),encoding='utf-8')
    print(json.dumps({key:value for key,value in audit.items() if key!='sourceHashes'}))


if __name__=='__main__':main()
