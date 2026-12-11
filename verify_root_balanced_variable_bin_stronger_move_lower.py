"""Independent integer-prefix audit; finite source theorem §370 reused.

No constructor/kernel/lab/old-verifier imports. Writes its own audit.
"""
from pathlib import Path
from fractions import Fraction as F
import random
import json


def actual_word(K):
    B=1<<K;H=K*B;N=1<<H;R=B;gaps={1};rng=random.Random(345061+N*1000003)
    for j in range(H):
        m=1<<(H-j)
        for g in [m,m-1]:
            if g<N:gaps.add(g)
        if j%K:continue
        width=m//2;count=min(R,width)
        for t in range(count):
            g=rng.randrange(width+t*width//count,width+(t+1)*width//count)
            if g<N:gaps.add(g)
    return sorted(gaps,reverse=True)


def main():
    parameters=0
    for K in range(12,4097):
        B=1<<K;l=K//2;a=K+l-6
        assert K*K<=B and 2*a*a+5<=5*B
        assert B*(l-5)+2*a*a<=K*B//2-5
        assert a>=5 and a<K*B//2
        assert (K+1)*2**(K+1)>K*B
        assert F(1<<(K+l-6),16384)==F(B*(1<<l),1048576)
        assert (2*(1<<l))**2>=B
        parameters+=1
    headAllowanceChecks=0
    for K in range(14,19):
        B=1<<K;l=K//2;A=1<<(K+l-6)
        for c in range(B//2,B):
            b=1 if c>=A//2 else (A+c-1)//c
            assert b<=1<<(l-5)
            headAllowanceChecks+=1
    rows=[];prefixGaps=activeHeads=activeAnchors=0
    # The exact actual-word reconstruction need not use astronomical K>=12
    # to test its finite grouping. Prefix algebra is also checked on smaller
    # K with the SAME formulas, though the final all-K claim is K>=12.
    for K in range(6,10):
        B=1<<K;H=K*B;N=1<<H;m=1<<(H//2);d=m-1;l=K//2;a=K+l-6;A=1<<a
        word=actual_word(K);prefix=[g for g in word if g>=d];suffix=[g for g in word if g<d]
        assert d in prefix and max(suffix)<d and d*A<=N
        product=1;heads=anchors=0
        anchor={z for s in range(H//2+1) for z in [(1<<s)*m,(1<<s)*m-1] if z<N}
        for g in prefix:
            c=(g-1)//d;prefixGaps+=1
            if g%d==0:continue
            assert c>=1
            if c>=A//2:continue
            b=(A+c-1)//c;product*=b
            if g in anchor:anchors+=1
            else:
                assert B*m//2<=g<B*m and c>=B//2
                heads+=1
        assert anchors<=2*a and heads<=B
        # Small K may have l<5 and no active head; use the guaranteed general
        # product inequality only where the claimed exponent is nonnegative.
        if l>=5:assert product<=1<<(B*(l-5)+2*a*a)
        assert 16*product<=d
        lower=F(d*A,8192*(2*max(suffix)-1))
        assert lower>F(A,16384)
        activeHeads+=heads;activeAnchors+=anchors
        rows.append(dict(K=K,H=H,actualPrefixGaps=len(prefix),amplitude=A,
                         activeHeadGaps=heads,activeAnchorGaps=anchors,
                         binProduct=str(product),wholeMovesPerNLower=str(lower)))
    audit=dict(scope='Analytic balanced all-K>=12 stronger actual-move lower via §370; integer parameter and actual prefix-group audits only, not materialized giant-input replay.',
               leanVerified=False,sourceTheorem='Frozen §370 finite-source/full-word theorem',
               parameterCases=parameters,actualPrefixCases=len(rows),actualPrefixGapChecks=prefixGaps,
               headAllowanceChecks=headAllowanceChecks,
               activeHeadGapChecks=activeHeads,activeAnchorGapChecks=activeAnchors,rows=rows)
    Path('scratch-root-balanced-variable-bin-stronger-move-lower-audit.json').write_text(
        json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps({key:audit[key] for key in audit if key!='rows'},ensure_ascii=False))


if __name__=='__main__':main()
