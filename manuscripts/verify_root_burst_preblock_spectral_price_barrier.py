"""Independent pre-burst residue/physical separation and rational price audit.

No candidate constructor, discovery driver, numerical eigensolver or old
verifier imported. Universal weights are handled analytically in the note.
"""
from fractions import Fraction as F
from pathlib import Path
import json
import random


def construct(n,seed=332061):
    H=(n-1).bit_length();K=1
    while (1<<K)<H+2:K+=1
    R=(H+K-1)//K
    rng=random.Random(seed+n*1000003)
    gaps={1};samples=[];anchors={1}
    for level in range(H):
        m=1<<(H-level)
        for q in [m,m-1]:
            if 0<q<n:gaps.add(q);anchors.add(q)
        if level%K:continue
        width=m//2;count=min(R,width)
        for cell in range(count):
            lo=width+cell*width//count;hi=width+(cell+1)*width//count
            q=rng.randrange(lo,hi)
            if q<n:gaps.add(q);samples.append((q,level))
    return sorted(gaps,reverse=True),anchors,samples,H,K,R


def main():
    root=Path(__file__).resolve().parent
    checkpoints=old_coordinates=sample_coordinates=arithmetic=0
    rows=[]
    # Exact integer regime checks, including every H over a broad interval.
    for H in list(range(64,20001))+[10**6,10**12,1<<100]:
        K=(H+1).bit_length();R=(H+K-1)//K;J=H//(2*K)
        assert (1<<K)>=H+2 and (1<<(K-1))<H+2
        assert H>=K*K and H>=4*K and J*4*K>=H
        assert 2*H+R*R+1<=6*F(H*H,K*K)
        for C0 in [F(1),F(3,2),F(2),F(10)]:
            A=20+4*C0
            price_perN=F(J*(1<<K),A)
            scan_perN_upper=6*F(H*H,K*K)
            assert price_perN/scan_perN_upper>=F(K,24*A)
            arithmetic+=1
    for H in [64,65,127,128,129,255,256,257,511,512,1024]:
        for n in [1<<H,(1<<(H-1))+1]:
            word,anchors,samples,computed,K,R=construct(n)
            assert computed==H and word==sorted(set(word),reverse=True) and word[-1]==1
            selected=[]
            for j in range(K,H//2+1,K):
                m=1<<(H-j);q=m-1;cut=word.index(q)
                old=word[:cut]
                assert m in old and q not in old
                threshold=(1<<(K-1))*m
                assert m*m>=1<<K
                for gap in old:
                    if gap<threshold:
                        assert gap in anchors and gap%m in [0,m-1]
                    if gap in anchors:
                        assert gap%m in [0,m-1]
                    else:
                        assert gap>=threshold
                    old_coordinates+=1
                for gap,level in samples:
                    if gap>q:
                        # Anchor/sample duplicates remain genuine old passes,
                        # and their source band must still be an earlier burst.
                        assert level<=j-K and gap>=threshold
                        sample_coordinates+=1
                J=H//(2*K)
                assert J>=F(H,4*K)
                selected.append(dict(j=j,m=str(m),gap=str(q),oldPasses=cut,
                                     nearestPossibleNonanchorGap=str(threshold),
                                     lambdaUpperForC0One=str(F(20,m*m)+F(4,1<<K))))
                checkpoints+=1
            assert len(selected)==H//(2*K)
            scan=sum(n-gap for gap in word)
            Pbound=2*H+R*R+1
            assert len(word)<=Pbound and scan<=n*Pbound
            assert Pbound<=6*F(H*H,K*K)
            for C0 in [F(1),F(2),F(10)]:
                A=20+4*C0
                price_perN=F(len(selected)*(1<<K),A)
                assert price_perN/F(scan,n)>=F(K,24*A)
            rows.append(dict(H=H,n=str(n),K=K,R=R,actualPasses=len(word),
                             selectedPasses=len(selected),scansPerN=str(F(scan,n)),
                             conditionalPriceToScansLowerForC0One=str(F(len(selected)*(1<<K),24)/F(scan,n)),
                             checkpoints=selected))
    # Symbolic doubling induction used in the proof: f(k)>=k² at k>=7.
    assert (1<<6)-1>=7*7
    for k in range(7,1025):
        assert (1<<(k-1))-1>=k*k
        assert 2*k*k+1>=(k+1)*(k+1)
        arithmetic+=1
    audit=dict(scope='Uniform conditional independent spectral price obstruction; not an actual Shellsort cost lower.',
               exactCandidateSchedules=len(rows),exactPreburstCheckpoints=checkpoints,
               allOldGapCoordinates=old_coordinates,oldSampleBandCoordinates=sample_coordinates,
               rationalArithmeticChecks=arithmetic,rows=rows,
               universalLambdaUpper='20/m^2+4*C0/2^K',
               priceToScanLower='c_*K/[24*(20+4*C0)]',
               proof='Character u=1, collapsed backbone residues, uniform geometric weight tail and all-H integer counts.')
    (root/'scratch-root-burst-preblock-spectral-price-barrier-audit.json').write_text(
        json.dumps(audit,indent=2),encoding='utf-8')
    print(json.dumps({k:v for k,v in audit.items() if k!='rows'}),flush=True)


if __name__=='__main__':main()
