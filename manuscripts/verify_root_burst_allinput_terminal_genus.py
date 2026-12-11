"""Independent exact shortest-path certificates for all-input tail reserves.

No Dijkstra, candidate constructor, source search, or old verifier imported.
Primal parent paths + dual path inequalities certify every Apéry value.
The half-genus/actual-inversion theorem is already registered; this audits
its concrete applications, not a new allN candidate prefix bound.
"""
from fractions import Fraction as F
from pathlib import Path
import hashlib
import json
import random


def reconstructed_word(n,H,K,R):
    rng=random.Random(332061+n*1000003)
    gaps={1}
    for band in range(H):
        m=1<<(H-band)
        for q in [m,m-1]:
            if 0<q<n:
                gaps.add(q)
        if band % K:
            continue
        low,high=m//2,m
        cells=min(R,high-low)
        for t in range(cells):
            left=low+t*(high-low)//cells
            right=low+(t+1)*(high-low)//cells
            q=rng.randrange(left,right)
            if 0<q<n:
                gaps.add(q)
    return sorted(gaps,reverse=True)


def main():
    root=Path(__file__).resolve().parent
    data_path=root/'scratch-root-burst-allinput-terminal-genus-probe.json'
    data=json.loads(data_path.read_text())
    parent_edges=dual_edges=discarded_edges=states=certificates=0
    selected=[]
    for config in data:
        H,n=config['H'],int(config['n'])
        assert n==1<<H
        K=(H+1).bit_length()
        R=(H+K-1)//K
        assert config['parameters']['H']==H and config['parameters']['K']==K and config['parameters']['R']==R
        word=list(map(int,config['word']))
        assert word==reconstructed_word(n,H,K,R)
        assert word==sorted(set(word),reverse=True) and word[-1]==1
        assert all(0<q<n for q in word)
        scans=sum(n-q for q in word)
        assert F(scans,n)==F(config['scansPerN'])
        affordable=[]
        for record in config['probes']:
            m,k,index=record['m'],record['k'],record['prefixLength']
            assert m==k+1 and m&(m-1)==0 and k>=3
            old=word[:index]
            assert word[index-1]==k and k in old and k+1 in old
            values=list(map(int,record['aperyValues']))
            parents=record['shortestParents']
            assert len(values)==len(parents)==k and values[0]==0 and parents[0] is None
            assert all(value>=0 and value % k==r for r,value in enumerate(values))
            # Known path of r steps(k+1) gives this exact safe ceiling.
            ceiling=k*k-1
            assert all(value<=(k+1)*r<=ceiling for r,value in enumerate(values))
            old_set=set(old)
            for r in range(1,k):
                parent,raw_cost=parents[r]
                cost=int(raw_cost)
                assert 0<=parent<k and cost in old_set
                assert (parent+cost) % k==r
                assert values[parent]+cost==values[r] and values[parent]<values[r]
                parent_edges+=1
            # Parent distance decreases strictly, so every stored primal path
            # ends at0 and realizes its value as a sum of actual old gaps.
            compressed={}
            for q in old:
                residue=q % k
                if residue and q<=ceiling:
                    compressed[residue]=min(q,compressed.get(residue,q))
                elif q>ceiling:
                    # Every discarded original edge satisfies the dual inequality
                    # automatically: target<=ceiling<q<=source+q.
                    assert q>max(values)
                    discarded_edges+=1
            assert sorted(compressed.items())==sorted((s,int(q)) for s,q in record['retainedEffectiveResidueEdges'])
            for residue,cost in compressed.items():
                for r,value in enumerate(values):
                    assert values[(r+residue) % k]<=value+cost
                    dual_edges+=1
            # Zero-residue edges are tautological. Larger same-residue costs
            # inherit the inequality of their minimum. These cover ALL old gaps.
            genus=sum((value-r)//k for r,value in enumerate(values))
            assert genus==record['genus']
            assert max(values)-k+1<n  # All numerical-semigroup holes are belowN.
            reserve=n*genus//2
            tail=word[index:]
            tail_scans=sum(n-q for q in tail)
            assert record['remainingPasses']==len(tail)
            assert int(record['residualMovesUniformUpper'])==reserve
            assert int(record['tailComparisonsUniformUpper'])==reserve+tail_scans
            assert F(record['reserveToWholeScans'])==F(reserve,scans)
            if reserve<=scans:
                affordable.append(record)
            states+=k
            certificates+=1
        chosen=max(affordable,key=lambda r:r['m'])
        assert chosen['m']==config['selectedAnchor'] and chosen['genus']==config['selectedGenus']
        assert chosen['reserveToWholeScans']==config['selectedReserveToScans']
        selected.append(dict(H=H,n=str(n),selectedDyadicAnchor=chosen['m'],
                             actualPrefixLength=chosen['prefixLength'],
                             remainingPasses=chosen['remainingPasses'],genus=chosen['genus'],
                             tailMovesPerNUpper=str(F(chosen['genus'],2)),
                             tailComparisonsPerNUpper=str(F(int(chosen['tailComparisonsUniformUpper']),n)),
                             reserveToWholeScans=chosen['reserveToWholeScans'],
                             guarantee='All original inputs to this fixed saved candidate; prefix cost still unbounded.'))
    audit=dict(scope='Exact all-input suffix reserve certificates at five specificN; no uniform-allN prefix-cost proof.',
               fixedSchedules=len(data),aperyCertificates=certificates,
               residueStates=states,primalParentEdges=parent_edges,dualResidueEdges=dual_edges,
               exactDiscardedGapChecks=discarded_edges,selected=selected,
               dataSHA256=hashlib.sha256(data_path.read_bytes()).hexdigest())
    (root/'scratch-root-burst-allinput-terminal-genus-audit.json').write_text(
        json.dumps(audit,indent=2),encoding='utf-8')
    print(json.dumps(audit))


if __name__=='__main__':main()
