"""Independent parent/dual certification of exact negative-anchor quotient genus.

No Dijkstra, candidate, discovery driver or registered verifier imported.
The certificates establish one-pass all-input bounds at saved checkpoints.
"""
from fractions import Fraction as F
from pathlib import Path
import hashlib
import json
import random


def construct(n):
    H=(n-1).bit_length();K=H.bit_length()-1
    while K*(1<<K)>H:K-=1
    if K<1:K=1
    R=(H+K-1)//K;rng=random.Random(345061+n*1000003);word={1}
    for j in range(H):
        m=1<<(H-j)
        for q in [m,m-1]:
            if 0<q<n:word.add(q)
        if j%K:continue
        width=m//2;count=min(R,width)
        for t in range(count):
            q=rng.randrange(width+t*width//count,width+(t+1)*width//count)
            if q<n:word.add(q)
    return sorted(word,reverse=True),H,K,R


def main():
    root=Path(__file__).resolve().parent
    path=root/'scratch-root-balanced-negative-anchor-apery-probe.json'
    data=json.loads(path.read_text())
    nodes=primal=dual=discard=membership=basis=0;rows=[]
    for c in data:
        n=int(c['n']);word,H,K,R=construct(n);m=c['m'];q=m-1
        cut=word.index(q);old=word[:cut];oldset=set(old)
        assert (H,K,R,cut)==(c['H'],c['K'],c['R'],c['actualPrefixLength'])
        assert old==list(map(int,c['oldWord'])) and m in oldset and 2*m-1 in oldset
        assert (H-c['b'])%K==0
        values=list(map(int,c['aperyValues']));parents=c['parents'];ceiling=(m-1)*(2*m-1)
        assert len(values)==len(parents)==m and values[0]==0 and parents[0] is None
        assert all(v%m==r for r,v in enumerate(values)) and max(values)<=ceiling
        edges={}
        for gap in old:
            residue=gap%m
            if residue and gap<=ceiling:
                edges[residue]=min(gap,edges.get(residue,gap))
            elif gap>ceiling:
                assert max(values)<=ceiling<gap
                discard+=1
        assert edges=={r:int(g) for r,g in c['effectiveEdges']}
        for r in range(1,m):
            p,g=parents[r];g=int(g)
            assert g in oldset and (p+g)%m==r
            assert 0<=p<m and values[p]+g==values[r] and values[p]<values[r]
            primal+=1
        # Strictly descending parent distances with only root having no parent
        # proves every primal value is an actual old-generator sum.
        for residue,gap in edges.items():
            for r in range(m):
                assert values[(r+residue)%m]<=values[r]+gap
                dual+=1
        # Dual inequalities against min per residue cover every larger same-
        # residue old gap; residue0 is tautological, discarded huge gaps automatic.
        holes=[]
        for ell in range(1,m):
            if ell*q<values[(ell*q)%m]:holes.append(ell)
            membership+=1
        assert holes==c['quotientHoles'] and len(holes)==c['quotientGenus']
        for u in range(m):
            assert (m+u)*q==u*(2*m-1)+(m-1-u)*m
            assert 0<=u and 0<=m-1-u
            basis+=1
        G=len(holes)
        assert int(c['allInputStageMovesUpper'])==n*G//2
        assert F(G,2)==F(c['upperMovesPerN'])
        assert F(G,R)==F(c['genusToSampleCount'])
        scans=sum(n-g for g in word)
        assert scans==int(c['wholeScans'])
        assert F(n*G//2,scans)==F(c['upperToWholeScans'])
        nodes+=m
        row={key:c[key] for key in ['H','b','m','q','K','R','quotientGenus','upperMovesPerN','genusToSampleCount']}
        rows.append(row);print(json.dumps(row),flush=True)
    audit=dict(scope='Eight exact old-gap quotient-genus certificates and all-input one-pass upper bounds only.',
               checkpoints=len(rows),aperyResidueStates=nodes,primalParentEdges=primal,
               dualEffectiveGeneratorEdges=dual,safelyDiscardedOldGaps=discard,
               exactQuotientMemberships=membership,oldBasisIntervalRepresentations=basis,rows=rows,
               dataSHA256=hashlib.sha256(path.read_bytes()).hexdigest())
    (root/'scratch-root-balanced-negative-anchor-apery-audit.json').write_text(json.dumps(audit,indent=2),encoding='utf-8')
    print(json.dumps({k:v for k,v in audit.items() if k!='rows'}),flush=True)


if __name__=='__main__':main()
