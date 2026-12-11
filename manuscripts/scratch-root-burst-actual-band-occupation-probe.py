"""Actual whole-word band return occupation, retaining original integer labels.

Specific periodic diagnostics only. Closed period averaging avoids iterating
an astronomical lcm(m,d). Frozen affine kernel imported read-only.
"""
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import json
from scratch_root_fast_affine_pass import step

ROOT=Path(__file__).resolve().parent


def inverse_offsets(v):
    d=len(v)
    u=[None]*d
    for r,a in enumerate(v):
        label=(r+a)%d
        assert u[label] is None
        u[label]=-a
    assert None not in u
    return u


def cases():
    out=[]
    for c in json.loads((ROOT/'scratch-root-burst-hierarchical-paid-source-probe.json').read_text()):
        row=max(c['rows'],key=lambda r:F(r['periodicMovesPerN']))
        values=list(map(int,row['sourceF']))
        v=[c['d']*a-sum(values) for a in values]
        out.append(dict(kind='hierarchical',name=row['name'],H=c['H'],d=c['d'],
                        word=list(map(int,c['word'])),v=v,expected=row['periodicMovesPerN']))
    for c in json.loads((ROOT/'scratch-root-burst-odd-anchor-guard-probe.json').read_text()):
        if (c['H'],c['m']) not in [(64,512),(128,2048),(256,2048)]:
            continue
        row=max(c['rows'],key=lambda r:F(r['periodicMovesPerN']))
        values=list(map(int,row['sourceF']))
        v=[c['d']*a-sum(values) for a in values]
        out.append(dict(kind='odd-anchor',name=row['name'],H=c['H'],d=c['d'],
                        word=list(map(int,c['gaps'])),v=v,expected=row['periodicMovesPerN']))
    return out


def main():
    output=[]
    for c in cases():
        d=c['d'];v=c['v'][:];word=c['word'];bands=[];total=0
        cursor=0
        while cursor<len(word):
            m=1<<word[cursor].bit_length()
            g=gcd(m,d);L=m*d//g
            assert all(m+v[(r+m)%d]-v[r]>0 for r in range(d))
            initial=inverse_offsets(v)
            before=[(a+initial[a])//g for a in range(d)]
            origins=before[:]
            variation=[0]*d
            fees=[];stages=[];tv=F(0)
            start=cursor
            while cursor<len(word) and 1<<word[cursor].bit_length()==m:
                q=word[cursor]
                v,w,span=step(v,q)
                total+=w
                now_offsets=inverse_offsets(v)
                now=[(a+now_offsets[a])//g for a in range(d)]
                delta=[abs(b-a) for a,b in zip(before,now)]
                for a,x in enumerate(delta):variation[a]+=x
                stage_tv=F(2*sum(delta),L)
                assert F(w,d)<=1+stage_tv
                assert stage_tv<=F(4*q*w,m*d)+2
                tv+=stage_tv
                fees.append(w)
                stages.append(dict(index=cursor,q=str(q),moves=str(w),rankSpan=str(span),
                                   rowTVDensity=str(stage_tv)))
                before=now;cursor+=1
            net=sum(abs(b-a) for a,b in zip(origins,before))
            tvnet=F(2*net,L)
            occupation=F(sum(variation)-net,2*L)
            assert occupation>=0 and tv==tvnet+4*occupation
            density=F(sum(fees),d)
            r=len(fees)
            assert F(tvnet+4*occupation-2*r,4)<=density<=r+tvnet+4*occupation
            row=dict(m=str(m),startIndex=start,passes=r,periodMoves=sum(fees),movesPerN=str(density),
                     periodOfJointRanks=str(L),rowTVDensity=str(tv),netRowTVDensity=str(tvnet),
                     returnOccupationPerN=str(occupation),returnToPassCount=str(occupation/r),
                     timeCancellationFraction=str((tv-tvnet)/tv if tv else F(0)),stages=stages)
            bands.append(row)
        assert v==[0]*d and F(total,d)==F(c['expected'])
        selected=max(bands,key=lambda row:F(row['returnToPassCount']))
        result=dict(kind=c['kind'],name=c['name'],H=c['H'],d=d,word=list(map(str,word)),
                    initialWindow=list(map(str,c['v'])),periodicMovesPerN=str(F(total,d)),
                    summedReturnOccupationPerN=str(sum(F(row['returnOccupationPerN']) for row in bands)),
                    largestReturnToPassCount=selected['returnToPassCount'],selectedBand=selected['m'],bands=bands,
                    scope='One actual periodic whole word; diagnostic occupation, not a uniform cost bound.')
        output.append(result)
        (ROOT/'scratch-root-burst-actual-band-occupation-probe.json').write_text(
            json.dumps(output,indent=2),encoding='utf-8')
        print(json.dumps({k:v for k,v in result.items() if k not in ['word','initialWindow','bands']}),flush=True)


if __name__=='__main__':main()
