"""Independent spacing/count arithmetic, fixed words and coherent histories.

No candidate, discovery, affine kernel or frozen verifier imported. This
does not establish an all-input upper for the new candidate.
"""
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import hashlib
import json
import random


def choose(H):
    if H==1:return 1,1
    K=H.bit_length()-1
    while K*(1<<K)>H:K-=1
    assert K>=1 and K*(1<<K)<=H<(K+1)*(1<<(K+1))
    return K,(H+K-1)//K


def construct(n):
    H=(n-1).bit_length();K,R=choose(H)
    rng=random.Random(345061+n*1000003);values={1};dense=set();bands=[]
    for j in range(H):
        m=1<<(H-j)
        for q in [m,m-1]:
            if 0<q<n:values.add(q)
        if j%K:continue
        width=m//2;count=min(R,width);sampled=[]
        for t in range(count):
            gap=rng.randrange(width+t*width//count,width+(t+1)*width//count)
            if gap<n:values.add(gap);dense.add(gap);sampled.append(gap)
        bands.append((j,m,sampled))
    return sorted(values,reverse=True),H,K,R,dense,bands


def direct(v,q):
    d=len(v)
    if all(q+v[(r+q)%d]-v[r]>0 for r in range(d)):return v[:],0
    length=d//gcd(d,q);P=length*q;out=[None]*d;w=0
    for root in range(gcd(d,q)):
        indices=[(root+j*q)%d for j in range(length)]
        keys=[v[a]+j*q for j,a in enumerate(indices)]
        for i in range(length):
            for j in range(i+1,length):w+=abs((keys[j]-keys[i])//P)
        phase=sorted(x%P for x in keys);mass=sum(keys)-sum(phase)
        assert mass%P==0 and len(set(phase))==length
        common,rotation=divmod(mass//P,length)
        order=phase[rotation:]+[x+P for x in phase[:rotation]]
        for j,a in enumerate(indices):out[a]=order[j]+common*P-j*q
    assert sum(v)==sum(out)==0
    return out,w


def literal(a,word):
    b=a[:];W=C=0
    for q in word:
        for i in range(q,len(a)):
            value=b[i];j=i
            while j>=q:
                C+=1
                if b[j-q]<value:break
                b[j]=b[j-q];j-=q;W+=1
            b[j]=value
    assert b==sorted(b)
    return W,C


def main():
    root=Path(__file__).resolve().parent
    path=root/'scratch-root-balanced-burst-coherent-probe.json'
    data=json.loads(path.read_text())
    arithmetic=word_checks=lowerbands=periodpasses=histories=0;rows=[]
    for H in list(range(2,20001))+[10**6,10**12,1<<100]:
        K,R=choose(H)
        assert (1<<K)<=R<=5*(1<<K)
        assert 2*H+((H+K-1)//K)*R+1<=2*H+R*R+1
        if H>=4*K and K>=4:
            J=H//(2*K);d=1<<(K-3)
            assert J>=F(H,4*K) and H//2>=K-3
            # §345's exact parameterized coherent lower vs the upper scan
            # count: a necessary spacing/count condition, not an upper.
            assert 2*H+((H+K-1)//K)*R+1<=3*F(H*(K+R),K)
            arithmetic+=1
        if H>=64:
            a=H.bit_length()-1
            b=(a+1).bit_length()
            assert K>=a-b-2
        arithmetic+=1
    for c in data:
        n=int(c['n']);word,H,K,R,dense,bands=construct(n)
        assert word==list(map(int,c['word']))
        assert (H,K,R)==(c['H'],c['parameters']['K'],c['parameters']['R'])
        assert sorted(dense,reverse=True)==c['parameters']['denseGaps']
        assert word[-1]==1 and word==sorted(set(word),reverse=True)
        assert all(0<q<n for q in word)
        assert len(word)<=2*H+((H+K-1)//K)*R+1
        scan=sum(n-q for q in word)
        assert F(scan,n)==F(c['scansPerN'])
        # Each selected bottom-half sufficiently large band contributes at
        # leastR-2 distinct nonbackbone integer cells. Counts are actual.
        independent_new=set()
        backbone={1}
        for j in range(H):
            for q in [1<<(H-j),(1<<(H-j))-1]:
                if q<n:backbone.add(q)
        for j,m,samples in bands:
            if j>=H//2 and m>=8*R:
                fresh=set(samples)-backbone
                assert len(fresh)>=R-2 and not (fresh&independent_new)
                assert all(q<=n//2 for q in fresh)
                independent_new|=fresh;lowerbands+=1
        assert scan>=len(independent_new)*F(n,2)
        d=c['d'];selected=[(1<<(H-j))-1 for j in range(K,H//2+1,K)]
        slopes={};A=0
        for q in reversed(selected):A=2*q-A;slopes[q]=A
        assert str(A)==c['initialSlope']
        v=[A*(2*a-(d-1))//2 for a in range(d)];total=0
        for q,expected in zip(word,c['perPassMoves']):
            before=v[:];v,w=direct(v,q)
            assert w==int(expected)
            if q in slopes:
                assert before==[slopes[q]*(2*a-(d-1))//2 for a in range(d)]
                assert v==[(2*q-slopes[q])*(2*a-(d-1))//2 for a in range(d)]
                assert w==d*(d-1)//2
            else:assert v==before and w==0
            total+=w;periodpasses+=1
        assert v==[0]*d and F(total,d)==F(c['periodicMovesPerN'])
        rows.append(dict(H=H,K=K,R=R,spacing=1<<K,d=d,passes=len(word),
                         coherentMovesPerN=str(F(total,d)),exactMoveScanRatio=c['exactMoveScanRatio']))
        assert F(total,d)/F(scan,n)==F(c['exactMoveScanRatio'])
        print(json.dumps(rows[-1]),flush=True);word_checks+=1
    # Actual small ordinary finite sources through independently constructed
    # words, arbitrary nonaligned lengths and normal input order types.
    rng=random.Random(345062)
    for n in [2,3,7,8,15,16,31,33,65,129,256]:
        word,H,K,R,dense,bands=construct(n)
        for values in [list(range(n)),list(reversed(range(n))),rng.sample(range(n),n)]:
            W,C=literal(values,word)
            assert C>=W and C<=W+sum(n-q for q in word)
            histories+=1
    audit=dict(scope='New balanced constructor and scan order only; all-input actual cost unproved.',
               exactParameterChecks=arithmetic,independentLargeWords=word_checks,
               distinctLowerBoundBurstBands=lowerbands,directCompletePeriodicPasses=periodpasses,
               literalFiniteInputHistories=histories,rows=rows,
               spacingCountNecessity='2^K=O(K+R) for scan-order all-input cost in this architecture',
               newParameterRelation='2^K<=R<=5*2^K',
               dataSHA256=hashlib.sha256(path.read_bytes()).hexdigest())
    (root/'scratch-root-balanced-burst-candidate-audit.json').write_text(json.dumps(audit,indent=2),encoding='utf-8')
    print(json.dumps({k:v for k,v in audit.items() if k!='rows'}),flush=True)


if __name__=='__main__':main()
