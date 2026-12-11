"""Independent direct replay and joint-period floor-sum audit.

No fast kernel, driver, candidate or registered verifier imported. Large
unreplayed sources are structural metadata checks only, explicitly marked.
"""
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import hashlib
import json
import random


def direct(v,q):
    d=len(v)
    if all(q+v[(r+q)%d]-v[r]>0 for r in range(d)):
        return v[:],0
    length=d//gcd(d,q);period=length*q
    out=[None]*d;W=0
    for root in range(gcd(d,q)):
        phases=[(root+j*q)%d for j in range(length)]
        keys=[v[r]+j*q for j,r in enumerate(phases)]
        for i in range(length):
            for j in range(i+1,length):
                W+=abs((keys[j]-keys[i])//period)
        residues=sorted(z%period for z in keys)
        mass=sum(keys)-sum(residues)
        assert mass%period==0 and len(set(residues))==length
        common,rotation=divmod(mass//period,length)
        ordered=residues[rotation:]+[z+period for z in residues[:rotation]]
        for j,r in enumerate(phases):out[r]=ordered[j]+common*period-j*q
    assert sum(out)==sum(v)==0
    assert all(q+out[(r+q)%d]-out[r]>0 for r in range(d))
    return out,W


def inverse(v):
    d=len(v);u=[None]*d
    for r,x in enumerate(v):
        a=(r+x)%d
        assert u[a] is None
        u[a]=-x
    assert None not in u
    return u


def main():
    root=Path(__file__).resolve().parent
    path=root/'scratch-root-burst-actual-band-occupation-probe.json'
    data=json.loads(path.read_text())
    rng=random.Random(34420261014)
    floors=coordinates=complete=passes=band_checks=0
    # Brute whole joint periods, not the closed formula used by the driver.
    for _ in range(2000):
        m=rng.randrange(2,65);d=rng.randrange(2,38);g=gcd(m,d)
        u=rng.randrange(-1000,1001);v=rng.randrange(-1000,1001)
        observed=sum(abs((u+d*t)//m-(v+d*t)//m) for t in range(m//g))
        assert observed==abs(u//g-v//g)
        floors+=1
    for _ in range(300):
        m=rng.randrange(2,41);d=rng.randrange(2,21);L=m*d//gcd(m,d)
        coeffs=[[rng.randrange(-12,13) for r in range(d)] for j in range(4)]
        windows=[[d*z-sum(c) for z in c] for c in coeffs]
        offsets=[inverse(v) for v in windows]
        U=[0]*L;D=[0]*L
        for j in range(3):
            for a in range(L):
                previous=(a+offsets[j][a%d])//m
                following=(a+offsets[j+1][a%d])//m
                U[a]+=max(0,following-previous)
                D[a]+=max(0,previous-following)
                coordinates+=1
        actual=sum(min(u,dn) for u,dn in zip(U,D))
        g=gcd(m,d)
        compressed=[[ (a+x)//g for a,x in enumerate(u)] for u in offsets]
        variation=sum(abs(after-before) for old,new in zip(compressed,compressed[1:])
                      for before,after in zip(old,new))
        net=sum(abs(after-before) for before,after in zip(compressed[0],compressed[-1]))
        assert F(actual,L)==F(variation-net,2*L)
        floors+=1
    summaries=[]
    for c in data:
        word=list(map(int,c['word']));d=c['d'];H=c['H']
        assert word==sorted(set(word),reverse=True) and word[-1]==1
        assert all(0<q<1<<H for q in word)
        for row in c['bands']:
            m=int(row['m']);r=row['passes']
            assert int(row['periodOfJointRanks'])==m*d//gcd(m,d)
            tv=F(row['rowTVDensity']);net=F(row['netRowTVDensity'])
            O=F(row['returnOccupationPerN'])
            assert tv==net+4*O and O>=0
            assert F(row['returnToPassCount'])==O/r
            assert sum(int(s['moves']) for s in row['stages'])==row['periodMoves']
            assert sum(F(s['rowTVDensity']) for s in row['stages'])==tv
            assert F(row['periodMoves'],d)==F(row['movesPerN'])
            assert F(net+4*O-2*r,4)<=F(row['movesPerN'])<=r+net+4*O
            band_checks+=1
        assert sum(F(r['returnOccupationPerN']) for r in c['bands'])==F(c['summedReturnOccupationPerN'])
        selected=max(c['bands'],key=lambda r:F(r['returnToPassCount']))
        assert selected['returnToPassCount']==c['largestReturnToPassCount']
        chosen=(c['kind'],H) in [('hierarchical',32),('odd-anchor',64),('odd-anchor',128)]
        if chosen:
            v=list(map(int,c['initialWindow']));total=0
            for row in c['bands']:
                m=int(row['m']);g=gcd(m,d);L=m*d//g
                assert all(m+v[(r+m)%d]-v[r]>0 for r in range(d))
                old=inverse(v)
                start=old[:]
                variation=0
                for stage in row['stages']:
                    v,w=direct(v,int(stage['q']))
                    assert w==int(stage['moves'])
                    new=inverse(v)
                    delta=sum(abs((a+new[a])//g-(a+old[a])//g) for a in range(d))
                    assert F(2*delta,L)==F(stage['rowTVDensity'])
                    variation+=delta
                    old=new;total+=w;passes+=1
                net=sum(abs((a+old[a])//g-(a+start[a])//g) for a in range(d))
                assert F(2*net,L)==F(row['netRowTVDensity'])
                assert F(variation-net,2*L)==F(row['returnOccupationPerN'])
            assert v==[0]*d and F(total,d)==F(c['periodicMovesPerN'])
            complete+=1
        summary=dict(kind=c['kind'],H=H,d=d,completeIndependentReplay=chosen,
                     largestReturnToPassCount=c['largestReturnToPassCount'],selectedBand=c['selectedBand'])
        summaries.append(summary)
        print(json.dumps(summary),flush=True)
    audit=dict(scope='Specific periodic candidate occupation; no all-input or uniform-allN complexity claim.',
               bruteJointPeriodIdentities=floors,bruteOriginalLabelRowCoordinates=coordinates,
               completeIndependentHistories=complete,directPeriodicPasses=passes,
               allBandStructuralChecks=band_checks,rows=summaries,
               dataSHA256=hashlib.sha256(path.read_bytes()).hexdigest())
    (root/'scratch-root-burst-actual-band-occupation-audit.json').write_text(
        json.dumps(audit,indent=2),encoding='utf-8')
    print(json.dumps({k:v for k,v in audit.items() if k!='rows'}),flush=True)


if __name__=='__main__':main()
