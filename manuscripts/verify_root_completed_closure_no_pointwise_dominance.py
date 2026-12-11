"""Independent explicit both-sign full-sort witnesses and physical lifts.

No registered verifier imports; no optimizer values used as proof.
Writes only the new audit before registration.
"""
from bisect import bisect_left,insort
from collections import Counter
from pathlib import Path
import json

ROOT=Path(__file__).resolve().parent
MINUS=(15,11,7,3,14,10,6,2,13,9,5,1,12,8,4,0)
PLUS=(14,15,11,7,13,9,10,4,12,5,6,3,8,0,1,2)
A=(4,9,10,11,1);B=(4,5,11,1)

def chain_rank_step(x,g):
    a=list(x);W=C=0
    for r in range(g):
        prefix=[]
        for key in x[r::g]:
            k=bisect_left(prefix,key)
            W+=len(prefix)-k;C+=len(prefix)-k+int(k>0)
            insort(prefix,key)
        a[r::g]=prefix
    return tuple(a),W,C

def swap_step(x,g):
    a=list(x);W=C=0
    for i in range(g,len(a)):
        j=i
        while j>=g:
            C+=1
            if a[j-g]<a[j]:break
            a[j-g],a[j]=a[j],a[j-g];W+=1;j-=g
    return tuple(a),W,C

def run(x,word,kernel):
    W=C=0;trace=[]
    for g in word:
        x,w,c=kernel(x,g);W+=w;C+=c
        trace.append(dict(gap=g,W=w,C=c))
    return x,W,C,trace

def main():
    counts=Counter();traces=[]
    expected=((72,90,62,82),(48,77,58,86))
    for z,E in zip((MINUS,PLUS),expected):
        outA,wa,ca,ta=run(z,A,swap_step)
        outB,wb,cb,tb=run(z,B,swap_step)
        assert outA==outB==tuple(range(16))
        assert (wa,ca,wb,cb)==E
        assert run(z,A,chain_rank_step)==(outA,wa,ca,ta)
        assert run(z,B,chain_rank_step)==(outB,wb,cb,tb)
        assert ta[0]==tb[0]==dict(gap=4,W=24,C=24)
        counts['independentBaseFullWordChecks']+=4
        traces.append(dict(input=list(z),A=ta,B=tb,Wdiff=wb-wa,Cdiff=cb-ca))
        for d in (1,2,3,4,5,8,13,21,32,48):
            N=16*d
            Z=tuple(16*(i%d)+z[i//d] for i in range(N))
            assert sorted(Z)==list(range(N))
            AD=tuple(d*g for g in A)
            BD=tuple(d*g for g in B)
            ya,wad,cad,tad=run(Z,AD,swap_step)
            yb,wbd,cbd,tbd=run(Z,BD,swap_step)
            checkpoint=tuple(16*(i%d)+i//d for i in range(N))
            assert ya==yb==checkpoint
            assert (wad,cad,wbd,cbd)==tuple(d*v for v in E)
            for (local,scaled) in ((ta,tad),(tb,tbd)):
                for one,many in zip(local,scaled):
                    assert many==dict(gap=d*one['gap'],W=d*one['W'],C=d*one['C'])
                    counts['exactPhysicalPassScalings']+=1
            endA,WA,CA,_=run(Z,AD+(1,),swap_step)
            endB,WB,CB,_=run(Z,BD+(1,),swap_step)
            assert endA==endB==tuple(range(N))
            assert WB-WA==d*(wb-wa) and CB-CA==d*(cb-ca)
            # Independently check EVERY chain-sort history at each lift.
            assert run(Z,AD+(1,),chain_rank_step)==run(Z,AD+(1,),swap_step)
            assert run(Z,BD+(1,),chain_rank_step)==run(Z,BD+(1,),swap_step)
            counts['bothSignLiftedFullSorts']+=2
            counts['identicalPaidSuffixCheckpoints']+=1
    result=dict(scope='Same fixed full-word pair has both actual cost signs on ordinary inputs at every N=16d',
                leanVerified=False,**dict(counts),baseTraces=traces)
    (ROOT/'scratch-root-completed-closure-no-pointwise-dominance-audit.json').write_text(
        json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(result,ensure_ascii=False))

if __name__=='__main__':main()
