"""Independent numeric dynamic-cover dissipation audit.

Imports only the NEW exact-certified LP oracle under test. References:
direct numeric matching and locally ranked pairs, exact post-certificate
inequalities, complete actual global color words and known star/dual costs.
"""
from pathlib import Path
from fractions import Fraction as F
from itertools import permutations
from functools import lru_cache
import json
from scratch_root_exact_dynamic_block_cover import solve_cover


def phi(x,U,V):
    L=sorted((x[i] for i in U),reverse=True);R=sorted(x[j] for j in V)
    return sum((F(1,max(p,j)) for p,a in enumerate(L,1)
                for j,b in enumerate(R,1) if a>b),F(0))


def run_color(x,col):
    y=list(x);fee=0
    for i,j in col:
        if x[i]>x[j]:y[i],y[j]=y[j],y[i];fee+=1
    return tuple(y),fee


def main():
    solverstates=certchecks=transitions=prefixchecks=histories=0
    positiveO=positiveB=positiveX=positiveS=0
    @lru_cache(None)
    def certified(P,x,edges):
        nonlocal solverstates,certchecks
        r=solve_cover(x,P,edges)
        assert r['status']=='exact',r
        E=[e for e in edges if x[e[0]]>x[e[1]]]
        assert r['inverse']==sorted(E)
        assert r['value']==sum((b['weight']*phi(x,b['U'],b['V']) for b in r['blocks']),F(0))
        for e in E:
            assert sum((b['weight'] for b in r['blocks'] if e[0] in b['U'] and e[1] in b['V']),F(0))>=1
        # Check oracle's dual against ALL possible admissible blocks again,
        # using independently generated index tuples and direct referencePhi.
        dual=dict(zip(r['inverse'],r['dual']))
        for um in range(1,1<<P):
            U=tuple(i for i in range(P) if um>>i&1)
            for vm in range(1,1<<(len(x)-P)):
                V=tuple(P+j for j in range(len(x)-P) if vm>>j&1)
                if any(x[i]>x[j] and (i,j) not in edges for i in U for j in V):continue
                price=sum((v for (i,j),v in dual.items() if i in U and j in V),F(0))
                assert price<=phi(x,U,V);certchecks+=1
        assert sum(r['dual'],F(0))==r['value']
        solverstates+=1
        return r

    def transition(P,x,edges,col):
        nonlocal transitions,positiveO,positiveB,positiveX,positiveS
        pre=certified(P,x,edges);y,fee=run_color(x,col);post=certified(P,y,edges)
        weightedfee=B=X=oldpost=F(0)
        for b in pre['blocks']:
            U,V,w=b['U'],b['V'],b['weight']
            internal=[(i,j) for i,j in col if i in U and j in V]
            z,f=run_color(x,internal)
            singles=F(0)
            for i,j in internal:
                if x[i]>x[j]:
                    one=list(x);one[i],one[j]=one[j],one[i]
                    singles+=phi(x,U,V)-phi(one,U,V)
            rebate=phi(x,U,V)-phi(z,U,V)-singles
            external=phi(z,U,V)-phi(y,U,V)
            assert rebate>=0 and external>=0
            weightedfee+=w*f;B+=w*rebate;X+=w*external;oldpost+=w*phi(y,U,V)
        O=weightedfee-fee;S=oldpost-post['value']
        assert O>=0 and S>=0 and post['value']<=pre['value']
        positiveO+=O>0;positiveB+=B>0;positiveX+=X>0;positiveS+=S>0
        transitions+=1
        return y,fee,O+B+X+S

    inputstates=0
    for H in range(1,4):
        P=H;colors=tuple(tuple((i,H+i+d) for i in range(H-d)) for d in range(H))
        edges=tuple(sorted(e for c in colors for e in c))
        for x in permutations(range(2*H)):
            r=certified(P,x,edges)['value'];lhs=F(0)
            for col in colors:
                y,f,z=transition(P,x,edges,col);lhs+=f+certified(P,y,edges)['value']+z
            assert lhs==H*r;inputstates+=1
            cost=loss=F(0)
            for word in permutations(range(H)):
                current=x;fee=0;Z=F(0);remaining=list(range(H))
                for d in word:
                    # Same exposed prefix/remaining GLOBAL list, not a law
                    # which samples a separate favorable color for each block.
                    rr=certified(P,current,edges)['value'];avg=F(0)
                    for c in remaining:
                        yy,ff,zz=transition(P,current,edges,colors[c])
                        avg+=ff+certified(P,yy,edges)['value']+zz
                    assert avg==len(remaining)*rr;prefixchecks+=1
                    current,f,z=transition(P,current,edges,colors[d]);fee+=f;Z+=z;remaining.remove(d)
                assert certified(P,current,edges)['value']==0
                cost+=fee;loss+=Z;histories+=1
            n=1
            for k in range(1,H+1):n*=k
            assert (cost+loss)/n==r
    # Half rotation: exact LP certificate compared to explicit dual/star
    # formula; full dissipation law additionally replayed through H4.
    halfreports=[]
    for H in range(1,6):
        x=tuple(list(range(H,2*H))+list(range(H)))
        colors=tuple(tuple((i,H+i+d) for i in range(H-d)) for d in range(H))
        edges=tuple(sorted(e for c in colors for e in c));r=certified(H,x,edges)['value']
        hh=sum((F(1,k) for k in range(1,H+1)),F(0))
        assert r==(H+1)*hh-H
        row=dict(H=H,exactInitialCover=str(r))
        if H<=4:
            W=Z=F(0);count=0
            for word in permutations(range(H)):
                y=x;fee=0;loss=F(0)
                for d in word:y,f,z=transition(H,y,edges,colors[d]);fee+=f;loss+=z
                W+=fee;Z+=loss;count+=1
            assert (W+Z)/count==r
            row.update(actualWordMean=str(W/count),exactDissipationMean=str(Z/count))
        halfreports.append(row)
    unknown=solve_cover((2,3,0,1),2,((0,2),(0,3),(1,3)),max_blocks=0)
    assert unknown['status']=='unknown' and 'value' not in unknown
    audit=dict(scope='Optimal predictable complete local-block covers: exact conditional dissipation, no linear initial price',
               leanVerified=False,completeSmallMacroInputStates=inputstates,
               exactPrimalDualStateCertificates=solverstates,
               independentAdmissibleBlockDualChecks=certchecks,
               actualCoverUpdateTransitions=transitions,
               exposedGlobalPrefixDissipationChecks=prefixchecks,
               completeSmallWordTelescopes=histories,
               positiveOvercoverageTerms=positiveO,positiveInternalRebateTerms=positiveB,
               positiveExternalDropTerms=positiveX,positiveReoptimizationSavings=positiveS,
               forcedBlockLimitUnknownWithoutValue=True,halfRotationReports=halfreports,
               allSizeIdentity='E W=R_initial-E sum(overcoverage+internal rebate+external drop+reoptimization saving)',
               methodBoundary='Initial full-coverage price remains (H+1)h_H-H on half rotation; cumulative dissipation lower still OPEN')
    Path('scratch-root-dynamic-complete-cover-dissipation-audit.json').write_text(
        json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(audit,ensure_ascii=False))


if __name__=='__main__':main()
