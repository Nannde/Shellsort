"""Independent exact old-gap/slack-arc and whole-cycle guard checks.

No candidate/discovery/fast affine import. The coordinate equivalence is
analytic for allk; finite checks include infeasible guards and legal cycles.
Saved candidate cases only get exact source/prefix/data consistency checks.
"""
from fractions import Fraction as F
from pathlib import Path
import json


def compositions(total,length):
    if length==1:
        yield (total,)
        return
    for first in range(total+1):
        for tail in compositions(total-first,length-1):
            yield (first,)+tail


def counts_from_slack(sigma):
    k=len(sigma)
    counts=[0]
    for r in range(k-1):
        counts.append(counts[-1]+1-sigma[r])
    assert 2+counts[-1]-counts[0]==sigma[-1]
    low=min(counts)
    return tuple(z-low for z in counts)


def prefix_sums(sigma):
    sums=[0]
    for z in sigma+sigma:
        sums.append(sums[-1]+z)
    return sums


def coordinate_guard(a,q):
    k=len(a)
    return all(a[(r+q) % k]<=a[r]+(r+q)//k for r in range(k))


def main():
    root=Path(__file__).resolve().parent
    identities=cycle_checks=states=0
    for k in range(2,7):
        for sigma in compositions(k+1,k):
            states+=1
            a=counts_from_slack(sigma)
            sums=prefix_sums(sigma)
            for q in range(1,k*k+k+1):
                quotient,length=divmod(q,k)
                for r in range(k):
                    lhs=a[(r+length) % k]-a[r]
                    mass=sums[r+length]-sums[r]
                    assert lhs==length+(r+length)//k-mass
                    assert (lhs<=quotient+(r+length)//k)==(mass>=length-quotient)
                    identities+=1
                if sigma[-1]<1:
                    continue
                phase_states=[tuple(z+int(i<phase) for i,z in enumerate(a)) for phase in range(k)]
                all_phases=all(coordinate_guard(b,q) for b in phase_states)
                tight=all(sums[r+length]-sums[r]>=length+(r+length)//k-quotient
                          for r in range(k)) if length else True
                v=[sum(a)-k*z for z in a]
                affine_sorted=all(q+v[(r+q) % k]-v[r]>0 for r in range(k))
                assert all_phases==tight==affine_sorted
                cycle_checks+=1
    saved=json.loads((root/'scratch-root-burst-odd-anchor-guard-probe.json').read_text())
    prefix_coords=arc_coords=source_checks=0
    rows=[]
    for config in saved:
        k=config['d']
        n=1<<config['H']
        word=list(map(int,config['gaps']))
        old=word[:config['prefixLength']]
        assert k+1 in old and k in old and word==sorted(set(word),reverse=True)
        scans=F(sum(n-q for q in word),n)
        assert scans==F(config['scansPerN'])
        for record in config['rows']:
            values=list(map(int,record['sourceF']))
            a=list(map(int,record['normalizedCounts']))
            sigma=list(map(int,record['slack']))
            assert a==[max(values)-z for z in values]
            assert sigma==[1+int(r==k-1)+a[r]-a[(r+1) % k] for r in range(k)]
            assert min(sigma)>=0 and sum(sigma)==k+1
            sums=prefix_sums(sigma)
            v=[k*z-sum(values) for z in values]
            cap=max(map(abs,v))
            assert cap==int(record['sourceCap']) and 64*(len(word)+1)*cap<=n
            assert sum(v)==0 and len({(r+v[r]) % k for r in range(k)})==k
            for q in old:
                quotient,length=divmod(q,k)
                for r in range(k):
                    mass=sums[r+length]-sums[r]
                    assert mass>=length-quotient
                    if length:
                        assert mass>=length+(r+length)//k-quotient
                    assert q+v[(r+q) % k]-v[r]>0
                    prefix_coords+=1
                    arc_coords+=2
            fees=list(map(int,record['perPassMoves']))
            assert len(fees)==len(word) and all(w==0 for w in fees[:len(old)])
            assert F(sum(fees),k)==F(record['periodicMovesPerN'])
            source_checks+=1
        rows.append(dict(H=config['H'],m=config['m'],k=k,
                         sourceCount=len(config['rows']),oldGaps=len(old),
                         activeGuardCount=sum(q % k>q//k for q in old),
                         scope='Full-prefix source constraints exactly checked; no independent full orbit replay here.'))
    result=dict(scope='Exact cyclic source guards, no asymptotic cost upper or candidate rejection.',
                smallStates=states,integerCoordinateIdentities=identities,
                wholeCycleEquivalences=cycle_checks,sourceChecks=source_checks,
                actualOldPrefixCoordinates=prefix_coords,arcCoordinates=arc_coords,
                candidateRows=rows)
    (root/'scratch-root-cyclic-slack-prefix-guards-audit.json').write_text(
        json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(result))


if __name__=='__main__':main()
