"""New525 all-parameter cubic dual: independent small graph and huge queues.

Writes only the new audit. No registered mutating verifier is run.
"""
from pathlib import Path
from fractions import Fraction as F
from itertools import permutations
from random import Random
from math import gcd
import json
from scratch_root_coprime_pair_cubic_energy import (
    pair_energy_price,cubic_potential,queue_state,pair_edge_certificate,
    critical_pair_cycle,affine_pair_source,actual_pair_energy,
    multigenerator_defect_price,
    extra_order_energy_credit,
)
from scratch_root_rank_block_cycle_envelope import graph_at_modulus
from scratch_root_deterministic_rank_state_cooling import moment
from scratch_root_deterministic_rank_state_cooling import held_profile
from scratch_root_uniform_annealed_word_constructor import ordinary_word


def compositions(total,parts):
    if parts==1:
        yield (total,);return
    for first in range(total+1):
        for rest in compositions(total-first,parts-1):yield (first,)+rest


def independent_moment(z):
    q=len(z);r=sum(z)
    # Polarization of the circular Green kernel, not the prefix formula.
    defect=sum(z[h]*z[k]*(k-h)*(q-k+h) for h in range(q) for k in range(h+1,q))
    return F((q*q-1)*(r*r-1),24)-F(defect,2)


def main():
    rng=Random(525);audit=dict(status='passed',scope='finite checks; all-size algebra in note525')
    graphs=state_checks=edges=dualchecks=critical=0;rows=[];zero_paths=defectfloors=0
    for q in range(2,7):
        for r in range(q+1,2*q+2):
            if gcd(q,r)!=1:continue
            graph=graph_at_modulus((q,r),objective='energy',max_states=12000,max_work=40000000)
            assert graph['status']=='exact'
            expected=set();potentials=[]
            for z in compositions(r,q):
                a=queue_state(z,q,r);expected.add(a)
                assert moment(a)==independent_moment(z);state_checks+=1
            assert expected==set(graph['states'])
            for a in graph['states']:potentials.append(cubic_potential(a,r))
            price=pair_energy_price(q,r)['rank_moment_cycle_price']
            # Verify the symbolic rational dual independently of Karp or any
            # finite graph cycle optimizer.
            H=[value for value in potentials]
            zeroedges=[]
            for u,v,residue,weight in graph['edges']:
                cert=pair_edge_certificate(graph['states'][u],residue,r)
                assert cert['next_state']==graph['states'][v] and cert['weight']==weight
                assert cert['slack']==price+H[v]-H[u]-weight>=0
                if cert['slack']==0:zeroedges.append((u,v))
                else:
                    assert cert['slack']>=F((q-1)*(r-q),2*(r-2));defectfloors+=1
                edges+=1
            holes=[g for g in range(1,(q-1)*(r-1)) if g<r*((g*pow(r,-1,q))%q)]
            for g in holes:
                credit=extra_order_energy_credit(q,r,g)
                assert credit['status']=='PROVED_SHARED_EXTRA_ORDER_CREDIT'
                allowed={u for u,a in enumerate(graph['states']) if held_profile(a,(g,))}
                adj={u:[] for u in allowed};indeg={u:0 for u in allowed}
                for u,v in zeroedges:
                    if u in allowed and v in allowed:adj[u].append(v);indeg[v]+=1
                pending=[u for u in allowed if indeg[u]==0];longest={u:0 for u in allowed};seen=0
                for u in pending:
                    seen+=1
                    for v in adj[u]:
                        longest[v]=max(longest[v],longest[u]+1);indeg[v]-=1
                        if indeg[v]==0:pending.append(v)
                assert seen==len(allowed) and max(longest.values(),default=0)<=q-2
                zero_paths+=1
            cycle=critical_pair_cycle(q,r)
            assert cycle['status']=='EXACT_TIGHT_PAIR_CYCLE' and cycle['mean']==price
            index={a:u for u,a in enumerate(graph['states'])}
            edge_set={(u,residue,v,weight) for u,v,residue,weight in graph['edges']}
            for a,residue,b,weight in cycle['cycle']:
                assert (index[a],residue,index[b],weight) in edge_set
                assert weight==price+cubic_potential(b,r)-cubic_potential(a,r)
                critical+=1
            graphs+=1;dualchecks+=1
            rows.append(dict(q=q,r=r,states=len(graph['states']),rho=str(price),
                             intrinsicQDensity=str(2*price),tightCycleLength=cycle['length']))
    audit.update(completePairGraphs=graphs,independentQueueCompositionStates=state_checks,
                 exactNonnegativeCubicEdges=edges,exactAnalyticAllEdgeDuals=dualchecks,
                 literalTightCycleGraphEdges=critical,priceRows=rows)
    audit.update(independentExtraHoleZeroPathBounds=zero_paths,
                 positiveEdgeDefectFloorChecks=defectfloors)

    huge=translations=convex_checks=0
    for _ in range(500):
        q=rng.randrange(2,51);r=q*rng.randrange(1<<70,1<<100)+1
        points=sorted([0,r]+[rng.randrange(r+1) for _ in range(q-1)])
        z=tuple(points[i+1]-points[i] for i in range(q));a=queue_state(z,q,r)
        assert moment(a)==independent_moment(z)
        active=rng.choice([j for j,v in enumerate(z) if v]);residue=active*r%q
        cert=pair_edge_certificate(a,residue,r)
        assert cert['slack']>=0
        shift=rng.randrange(1<<100,1<<120)
        moved=pair_edge_certificate(tuple(v+shift for v in a),residue,r)
        for field in ('price','slack','potential_before','potential_after','weight','queues','next_state'):
            assert moved[field]==cert[field]
        translations+=1;huge+=1
        # The continuous quadratic Hessian bound on sum(c)=0 is independently
        # checked on random exact rational vectors, including large q.
        c=[F(rng.randrange(-100,101),rng.randrange(1,15)) for _ in range(q-1)]
        c.append(-sum(c));j=rng.randrange(q)
        assert F(r-1,q)*sum(v*v for v in c)-c[j]*c[j]>=0
        convex_checks+=1
    audit.update(hugeHeightQueueCertificates=huge,hugeCommonLOWPrefixTranslations=translations,
                 exactContinuousConvexityChecks=convex_checks)

    ordinary=coarea=paid=0;actual_extra=0
    for q,r in ((2,3),(2,5),(3,4),(3,5),(3,7),(4,5),(4,7),(5,6),(5,7)):
        for n in range(1,9):
            for x in permutations(range(n)):
                if not all(x[i]<x[i+g] for g in (q,r) for i in range(n-g)):continue
                result=actual_pair_energy(x,q,r)
                assert result['Q']<=result['upper']
                for g in range(1,(q-1)*(r-1)):
                    if g>=r*((g*pow(r,-1,q))%q):continue
                    if all(x[i]<x[i+g] for i in range(n-g)):
                        credit=extra_order_energy_credit(q,r,g)
                        assert result['Q']<=n*credit['upper'];actual_extra+=1
                if ordinary%31==0:
                    total=0
                    for tau in range(1,n):
                        counts=tuple(sum(v<tau for v in x[s::q]) for s in range(q))
                        total+=moment(counts)
                    assert result['Q']==2*total;coarea+=1
                ordinary+=1
        for n in (5,8,13,32,65):
            raw=tuple(rng.sample(range(n),n));P=tuple(g for g in (r,q) if g<n)
            x,PW,PC,PB=ordinary_word(raw,P);result=actual_pair_energy(x,q,r)
            suffix=tuple(g for g in (4,3,2,1) if g<n)
            out,W,C,B=ordinary_word(x,suffix)
            together=ordinary_word(raw,P+suffix)
            assert together==(out,PW+W,PC+C,PB+B)
            assert out==tuple(range(n));paid+=1
    audit.update(exhaustiveOrdinaryPairEnergyInputs=ordinary,independentPhysicalRankCoareaChecks=coarea,
                 actualPaidPrefixSuffixCompositions=paid,actualExtraOrderSharedEnergyBounds=actual_extra)

    sources=bulk=0
    for q in range(2,13):
        for r in (q+1,2*q+1,4*q+1):
            for n in (1,2*q+1,8*q*r+17,10*q*r+q-1):
                source=affine_pair_source(n,q,r)
                assert source['status']=='EXACT_ORDINARY_PAIR_SOURCE'
                assert source['lower']<=source['Q']<=source['upper']
                x=source['input'];B=source['bulk_guard'];inv=pow(r,-1,q)
                for i in range(2*B,n-2*B):
                    expected=(r-1)*(((i*inv)%q)-F(q-1,2))
                    assert i-x[i]==expected;bulk+=1
                sources+=1
    audit.update(actualAllParameterAffineSources=sources,independentBulkDisplacements=bulk)

    huge_scalar=0
    for exponent in (10,100,1000,10000):
        q=1<<exponent;r=3*q+1;price=pair_energy_price(q,r)
        assert price['energy_density']==F((q*q-1)*(r-1)**2,12)
        assert 'states' not in price;huge_scalar+=1
    audit['unboundedParameterScalarPricesWithoutGraph']=huge_scalar
    from scratch_root_rank_block_cycle_envelope import intrinsic_cycle_certificate
    jointrows=[]
    for gens,r in [((3,4,5),4),((3,5,7),5),((4,5,7),5),((4,6,9),9),((5,6,7),6),((5,7,9),7)]:
        graph=graph_at_modulus(gens,objective='energy',max_states=12000,max_work=40000000)
        assert graph['status']=='exact'
        joint=multigenerator_defect_price(graph,r,max_cycle_work=15000000,max_cells=2000000)
        energy=intrinsic_cycle_certificate(graph,max_cycle_work=15000000,max_cells=2000000)
        assert joint['status']=='EXACT_MULTIGENERATOR_DEFECT_PRICE' and energy['status']=='exact'
        assert joint['price']==2*F(energy['mean'])
        assert joint['minimum_defect_mean']>0
        jointrows.append(dict(generators=gens,pair=(min(gens),r),pairPrice=str(joint['pair_price']),
                              jointPrice=str(joint['price']),minimumDefectMean=str(joint['minimum_defect_mean'])))
    audit['exactJointMultigeneratorDefectPrices']=jointrows
    unknown=0
    for result in (pair_edge_certificate((0,1,2),0,4,max_cells=0),
                   critical_pair_cycle(100,101,max_work=1),affine_pair_source(100,3,4,max_size=1),
                   multigenerator_defect_price(graph_at_modulus((3,4,5),objective='energy'),4,max_cycle_work=1)):
        assert result['status']=='UNKNOWN';unknown+=1
    rejected=0
    for args in ((4,6),(0,3),(-1,5)):
        try:pair_energy_price(*args)
        except ValueError:rejected+=1
        else:raise AssertionError('invalid pair accepted')
    try:actual_pair_energy((2,1,0),2,3)
    except ValueError:rejected+=1
    else:raise AssertionError('nonheld ordinary entry accepted')
    audit.update(actualUnknownBudgetBranches=unknown,actualInvalidPairOrEntryRejections=rejected)
    Path('scratch-root-coprime-pair-cubic-energy-audit.json').write_text(
        json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf8')
    print(json.dumps(audit,ensure_ascii=False))


if __name__=='__main__':main()
