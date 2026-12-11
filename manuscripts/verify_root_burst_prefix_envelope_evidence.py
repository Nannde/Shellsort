"""Independent quadratic affine-pass replay of whole prefix-envelope sources.

No import of candidate, search, or fast affine pass modules. Exact integer
pair counting checks four complete periodic orbits; no finite upper claim.
"""
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import hashlib
import json


def direct_step(v,q):
    d=len(v)
    if all(q+v[(a+q) % d]-v[a]>0 for a in range(d)):
        return v[:],0
    g=gcd(d,q)
    length=d//g
    period=length*q
    output=[None]*d
    moves=0
    for root in range(g):
        indices=[(root+j*q) % d for j in range(length)]
        keys=[v[a]+j*q for j,a in enumerate(indices)]
        for i in range(length):
            for j in range(i+1,length):
                moves+=abs((keys[j]-keys[i])//period)
        residues=sorted(a % period for a in keys)
        assert len(set(residues))==length
        total_lifts=(sum(keys)-sum(residues))//period
        assert sum(keys)-sum(residues)==total_lifts*period
        common,rotation=divmod(total_lifts,length)
        sorted_lift=residues[rotation:]+[a+period for a in residues[:rotation]]
        sorted_lift=[a+common*period for a in sorted_lift]
        for j,a in enumerate(indices):
            output[a]=sorted_lift[j]-j*q
        assert sum(output[a] for a in indices)==sum(v[a] for a in indices)
    assert sum(output)==sum(v)==0
    assert len({(a+output[a]) % d for a in range(d)})==d
    assert all(q+output[(a+q) % d]-output[a]>0 for a in range(d))
    return output,moves


def main():
    root=Path(__file__).resolve().parent
    data_path=root/'scratch-root-burst-prefix-envelope-wholeword-search.json'
    configs=json.loads(data_path.read_text())
    rows=[]
    prefix_checks=law_checks=pass_checks=0
    for config in configs:
        H,d,index=config['H'],config['d'],config['targetIndex']
        n=1<<H
        word=list(map(int,config['gaps']))
        assert word==sorted(set(word),reverse=True) and word[-1]==1
        assert all(0<q<n for q in word)
        scans=F(sum(n-q for q in word),n)
        assert scans==F(config['scansPerN'])
        for probe in config['probes']:
            values=list(map(int,probe['sourceF']))
            assert len(values)==d
            total=sum(values)
            v=[d*a-total for a in values]
            assert sum(v)==0 and len({(a+v[a]) % d for a in range(d)})==d
            cap=max(map(abs,v))
            assert cap==int(probe['sourceCap']) and 64*(len(word)+1)*cap<=n
            for q in word[:index]:
                for a in range(d):
                    assert q+v[(a+q) % d]-v[a]>0
                    prefix_checks+=1
            assert len(probe['perPassMoves'])==len(word)
            assert all(int(w)==0 for w in probe['perPassMoves'][:index])
            assert sum(map(int,probe['perPassMoves']))==d*F(probe['periodicMovesPerN'])
            law_checks+=1
        selected=max(config['probes'],key=lambda probe:F(probe['periodicMovesPerN']))
        values=list(map(int,selected['sourceF']))
        total=sum(values)
        v=[d*a-total for a in values]
        actual=0
        nonzero=0
        for q,expected in zip(word,selected['perPassMoves']):
            v,w=direct_step(v,q)
            assert w==int(expected)
            assert max(map(abs,v))<=int(selected['sourceCap'])
            actual+=w
            nonzero+=bool(w)
            pass_checks+=1
        assert v==[0]*d
        density=F(actual,d)
        assert density==F(selected['periodicMovesPerN'])
        row=dict(H=H,d=d,exponent=config['exponent'],name=selected['name'],
                 completePasses=len(word),nonzeroPasses=nonzero,
                 periodicMovesPerN=str(density),scansPerN=str(scans),
                 exactMoveScanRatio=str(density/scans),protectedFiniteMargin=True)
        rows.append(row)
        print(json.dumps({k:v for k,v in row.items() if k not in ['scansPerN','exactMoveScanRatio']}),flush=True)
    audit=dict(scope='Specific exact periodic sources plus protected finite lower margin; no all-input or finite upper.',
               sourceLawChecks=law_checks,prefixInequalityCoordinates=prefix_checks,
               completeIndependentlyReplayedPasses=pass_checks,rows=rows,
               dataSHA256=hashlib.sha256(data_path.read_bytes()).hexdigest())
    (root/'scratch-root-burst-prefix-envelope-evidence-audit.json').write_text(
        json.dumps(audit,indent=2),encoding='utf-8')
    print(json.dumps({k:v for k,v in audit.items() if k!='rows'}))


if __name__=='__main__':main()
