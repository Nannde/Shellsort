"""Independent exact ramp/root and literal full-word clean-anchor audit.

No candidate, affine kernel, discovery or old-verifier imports. The general
proof uses the registered all-time numerical core transfer analytically.
"""
from fractions import Fraction as F
from pathlib import Path
import json
import random


def backbone(n):
    out={1};a=1
    while (1<<a)-1<n:
        for g in [1<<a,(1<<a)-1]:
            if 0<g<n:out.add(g)
        a+=1
    return out


def clean(n,word,d):
    base=backbone(n);extra=set(word)-base;m=d;out=[]
    while 8*d*m<=n:
        if all(g>=2*d*m for g in extra if g>m-1):out.append(m)
        m*=2
    return sorted(out,reverse=True)


def main():
    root=Path(__file__).resolve().parent;rng=random.Random(34620261014)
    histories=passes=core_coords=protected_pairs=lag_checks=admission=0
    moves=comparisons=0;rows=[]
    for n in [512,513,2048,2049,8192]:
        base=backbone(n);H=(n-1).bit_length()
        sets=[('backbone',base)]
        # Extra positions deliberately irregular, no periodic burst assumption.
        for style in range(3):
            gaps=set(base)
            bands=[[0,3,7],[1,2,6],[0,5,8]][style]
            for j in bands:
                if j>=H:continue
                m=1<<(H-j)
                for _ in range(1+style):
                    q=rng.randrange(m//2,m)
                    if q<n:gaps.add(q)
            sets.append((f'irregular-{style}',gaps))
        for name,gaps in sets:
            word=sorted(gaps,reverse=True);extra=gaps-base
            for d in [2,4,8,16]:
                selected_m=clean(n,word,d)
                if not selected_m:continue
                selected=[m-1 for m in selected_m];slopes={};A=0
                for q in reversed(selected):A=2*q-A;slopes[q]=A
                assert all(q<slopes[q]<=2*q and slopes[q]%2==0 for q in selected)
                Vbar=selected_m[0]*d
                assert 8*Vbar<=n and n>=8*d
                original=[i+A*(2*(i%d)-(d-1))//2 for i in range(n)]
                assert len(set(original))==n
                finite=original[:];current=A;W=C=0;pair_total=0
                for q in word:
                    v=[current*(2*a-(d-1))//2 for a in range(d)]
                    actual_pos={key:i for i,key in enumerate(finite)}
                    physical=[None]*d;inverse=[None]*d
                    for a,x in enumerate(v):physical[(a+x)%d]=a;inverse[(a+x)%d]=-x
                    for key in range(Vbar,n-Vbar):
                        assert actual_pos[key]==key+inverse[key%d];core_coords+=1
                    selected_stage=q in slopes
                    if selected_stage:
                        m=q+1
                        assert all(g>=2*d*m for g in extra if g>q)
                        admission+=len([g for g in extra if g>q])
                        assert current==slopes[q]
                        # Complete independent exact inversion list, including
                        # wrap and larger physical chain lags.
                        for a in range(d):
                            for k in range(1,4*d+1):
                                assert (v[a]-v[(a-k)%d]-k*q>0)==(k<=a)
                                lag_checks+=1
                        protected=0
                        for key in range(2*Vbar,n-Vbar):
                            a=physical[key%d]
                            for k in range(1,a+1):
                                other=key-k*(current-q)
                                assert Vbar<=other<n-Vbar and key>other
                                assert actual_pos[other]==actual_pos[key]+k*q
                                protected+=1;protected_pairs+=1
                        assert protected>=F(n*(d-1),4)>=F(n*d,8)
                        pair_total+=protected
                    else:
                        assert all(q+v[(a+q)%d]-v[a]>0 for a in range(d))
                        protected=0
                    w=comp=0
                    for i in range(q,n):
                        key=finite[i];j=i
                        while j>=q:
                            comp+=1
                            if finite[j-q]<key:break
                            finite[j]=finite[j-q];j-=q;w+=1
                        finite[j]=key
                    assert w>=protected and comp>=w
                    if selected_stage:current=2*q-current
                    W+=w;C+=comp;passes+=1
                assert current==0 and finite==sorted(finite)
                assert W>=pair_total>=F(n*d*len(selected),8)
                histories+=1;moves+=W;comparisons+=C
                row=dict(n=n,sourceStyle=name,d=d,cleanAnchors=selected_m,passes=len(word),
                         originalSlope=A,moves=W,comparisons=C,protectedWholeWordPairs=pair_total,
                         uniformLower=str(F(n*d*len(selected),8)))
                rows.append(row)
    audit=dict(scope='Uniform same-input clean-anchor lower for descending full dyadic/minus-one backbones only.',
               literalWholeHistories=histories,literalPasses=passes,actualInsertionMoves=moves,
               actualKeyComparisons=comparisons,centralOriginalKeyCoordinates=core_coords,
               protectedInversionEndpoints=protected_pairs,completeWrapLagChecks=lag_checks,
               extraOldGapAdmissionChecks=admission,rows=rows,
               uniformLower='N*d*|C_d|/8',inventoryNecessity='d*|C_d|<=8*C*P for scan-order constant C')
    (root/'scratch-root-irregular-clean-anchor-lower-audit.json').write_text(json.dumps(audit,indent=2),encoding='utf-8')
    print(json.dumps({k:v for k,v in audit.items() if k!='rows'}),flush=True)


if __name__=='__main__':main()
