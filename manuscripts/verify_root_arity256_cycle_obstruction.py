"""Independent direct affine pair counting plus literal finite rank cycles.

No optimizer, old map, fast affine runner, or search script imported.
General finite family comes from a proved legal cycle and common translation.
"""
from fractions import Fraction as F
from math import gcd
from math import comb
from pathlib import Path
import json


def direct_period_pass(v,q):
    k=len(v)
    if all(q+v[(a+q) % k]-v[a]>0 for a in range(k)):
        return v[:],0
    g=gcd(k,q)
    length=k//g
    period=length*q
    output=[None]*k
    total=0
    for root in range(g):
        colors=[(root+j*q) % k for j in range(length)]
        lifts=[v[color]+j*q for j,color in enumerate(colors)]
        total+=sum(abs((lifts[j]-lifts[i])//period)
                   for i in range(length) for j in range(i+1,length))
        residues=sorted(z % period for z in lifts)
        assert len(set(residues))==length
        mass=sum(lifts)-sum(residues)
        assert mass % period==0
        offset,rotation=divmod(mass//period,length)
        keys=residues[rotation:]+[z+period for z in residues[:rotation]]
        keys=[z+offset*period for z in keys]
        for j,color in enumerate(colors):
            output[color]=keys[j]-j*q
        assert sum(output[color] for color in colors)==sum(v[color] for color in colors)
    assert sum(output)==sum(v)==0
    assert len({(a+output[a]) % k for a in range(k)})==k
    assert all(q+output[(a+q) % k]-output[a]>0 for a in range(k))
    return output,total


def admissible(a,p):
    k=len(a)
    return all(a[(r+p) % k]<=a[r]+(r+p)//k for r in range(k))


def source(a,repetitions):
    k=len(a)
    low=sorted(r+k*j for r,count in enumerate(a) for j in range(count))
    colors=[r for _ in range(repetitions) for r in range(k)]
    counts=list(a)
    assigned={site:rank for rank,site in enumerate(low)}
    rank=len(low)
    for color in colors:
        site=color+k*counts[color]
        assert site not in assigned
        assigned[site]=rank
        rank+=1
        counts[color]+=1
        assert admissible(counts,k+1)
    n=max(assigned)+1
    for site in range(n):
        if site not in assigned:
            assigned[site]=rank
            rank+=1
    assert rank==n
    x=[assigned[i] for i in range(n)]
    assert sorted(x)==list(range(n))
    assert all(x[i]<x[i+q] for q in [k,k+1] for i in range(n-q))
    return x,len(low)


def literal(x,word,prefix_rank,k):
    a=x[:]
    moves=cost=0
    stage_cycles=[]
    rank_credits=[0]*k
    for q in word:
        w=c=cycle=0
        for i in range(q,len(a)):
            key,j=a[i],i
            while j>=q:
                c+=1
                if a[j-q]<key:
                    break
                old=a[j-q]
                if prefix_rank<=old<prefix_rank+k:
                    rank_credits[old-prefix_rank]+=1
                    cycle+=1
                a[j]=old
                j-=q
                w+=1
            a[j]=key
        assert all(a[i]<a[i+g] for g in [k,k+1] for i in range(len(a)-g))
        moves+=w
        cost+=c
        stage_cycles.append(cycle)
    assert a==list(range(len(a)))
    return moves,cost,stage_cycles,rank_credits


def main():
    root=Path(__file__).resolve().parent
    witness=json.loads((root/'scratch-root-arity256-cycle-witness.json').read_text())
    k,p=witness['k'],witness['p']
    assert (k,p)==(256,257)
    word=list(range(255,0,-1))
    assert witness['word']==word and witness['cycleColors']==list(range(k))
    a=tuple(witness['originalRankState'])
    assert len(a)==k and min(a)==0 and admissible(a,p)
    slack=[(r+p)//k+a[r]-a[(r+p) % k] for r in range(k)]
    assert sum(slack)==p and min(slack)>=0 and slack[-1]>=1
    counts=list(a)
    for color in range(k):
        counts[color]+=1
        assert admissible(counts,p)
    assert tuple(z-1 for z in counts)==a
    v=[sum(a)-k*z for z in a]
    assert v==witness['initialAffineWindow'] and sum(v)==0
    assert max(map(abs,v))==witness['sourceCap']==4942
    assert all(g+v[(r+g) % k]-v[r]>0 for g in [k,p] for r in range(k))
    period_moves=[]
    for q,expected in zip(word,witness['stagePeriodMoves']):
        v,w=direct_period_pass(v,q)
        assert w==expected
        period_moves.append(w)
    assert v==[0]*k
    total=sum(period_moves)
    assert total==witness['cycleMoves']==74576>k*k
    assert F(total,k)==F(4661,16)
    examples=[]
    base_n=base_w=None
    targets=[1,2,4]
    for repetitions in targets:
        x,start=source(a,repetitions)
        w,c,stages,rank_credits=literal(x,word,start,k)
        assert rank_credits==witness['rankCycleFees']
        assert stages==period_moves
        if base_n is None:
            base_n=len(x)-k*repetitions
            base_w=w-total*repetitions
        assert len(x)==base_n+k*repetitions and w==base_w+total*repetitions
        examples.append(dict(repetitions=repetitions,n=len(x),moves=w,comparisons=c,
                             moveDensity=str(F(w,len(x))),excessAboveKPerElement=w-k*len(x)))
    threshold=max(1,(k*base_n-base_w)//(total-k*k)+1)
    x,start=source(a,threshold)
    w,c,stages,rank_credits=literal(x,word,start,k)
    assert w==base_w+total*threshold and len(x)==base_n+k*threshold
    assert w>k*len(x)
    assert stages==period_moves and rank_credits==witness['rankCycleFees']
    examples.append(dict(repetitions=threshold,n=len(x),moves=w,comparisons=c,
                         moveDensity=str(F(w,len(x))),excessAboveKPerElement=w-k*len(x)))
    # Independent finite audit of the all-parameter slack bijection.
    def compositions(total,parts):
        if parts==1:
            yield (total,)
            return
        for first in range(total+1):
            for tail in compositions(total-first,parts-1):
                yield (first,)+tail
    geometry_states=geometry_edges=0
    pairs=[]
    for dimension in range(2,7):
        for retained in range(1,9):
            if gcd(dimension,retained)!=1:
                continue
            normalized=set()
            edges=0
            for sigma in compositions(retained,dimension):
                counts=[None]*dimension
                counts[0]=0
                r=0
                for _ in range(dimension):
                    s=(r+retained) % dimension
                    value=counts[r]+(r+retained)//dimension-sigma[r]
                    if s==0:
                        assert value==0
                    else:
                        assert counts[s] is None
                        counts[s]=value
                    r=s
                low=min(counts)
                counts=tuple(z-low for z in counts)
                assert min(counts)==0
                assert tuple((r+retained)//dimension+counts[r]-counts[(r+retained) % dimension]
                             for r in range(dimension))==sigma
                assert counts not in normalized
                normalized.add(counts)
                outgoing=incoming=0
                for color in range(dimension):
                    donor=(color-retained) % dimension
                    legal=sigma[donor]>0
                    after=list(counts)
                    after[color]+=1
                    feasible=all(after[(r+retained) % dimension]<=after[r]+(r+retained)//dimension
                                 for r in range(dimension))
                    assert legal==feasible
                    if legal:
                        new=tuple((r+retained)//dimension+after[r]-after[(r+retained) % dimension]
                                  for r in range(dimension))
                        expected=list(sigma)
                        expected[donor]-=1
                        expected[color]+=1
                        assert new==tuple(expected)
                        outgoing+=1
                        edges+=1
                    incoming+=sigma[color]>0
                assert incoming==outgoing
            expected_states=comb(retained+dimension-1,dimension-1)
            expected_edges=dimension*comb(retained+dimension-2,dimension-1)
            assert len(normalized)==expected_states and edges==expected_edges
            geometry_states+=len(normalized)
            geometry_edges+=edges
            pairs.append(dict(k=dimension,p=retained,states=len(normalized),edges=edges))
    result=dict(scope='Specific conditional suffix and explicit real cycle; no all-word optimum lower.',
                k=k,p=p,passes=len(word),directPeriodPassChecks=len(period_moves),
                legalCycleEdges=k,cycleMoves=total,cycleMean=str(F(total,k)),
                proposedRate=k,priceRatio=str(F(total,k*k)),
                rejectsAnyNormalizedStatePotentialAtRateK=True,
                rejectsAnyNormalizedStatePotentialAtParticleRate=True,
                finiteFamilyLength=f'{k}*t+{base_n}',finiteFamilyMoves=f'{total}*t+{base_w}',
                finitePrefixSize=sum(a),literalWholeHistories=len(examples),
                literalCycleRankCredits=len(examples)*k,
                literalWholePasses=len(examples)*len(word),examples=examples,
                slackGeometryPairs=len(pairs),slackGeometryStates=geometry_states,
                slackGeometryEdges=geometry_edges,geometry=pairs,
                statement='Finite family exact for every t>=1 by prefix padding and legal rank-cycle repetition.')
    (root/'scratch-root-arity256-cycle-obstruction-audit.json').write_text(
        json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(result))


if __name__=='__main__':main()
