"""Fresh literal finite sources for the exact H8 complete-word certificate."""
from pathlib import Path
from random import Random
from fractions import Fraction
import json


def run(x,word):
    a=list(x);w=c=s=0
    for g in word:
        s+=max(0,len(a)-g)
        for i in range(g,len(a)):
            j=i
            while j>=g:
                c+=1
                if a[j-g]<a[j]:break
                a[j-g],a[j]=a[j],a[j-g];w+=1;j-=g
    return a,(w,c,s)


def main():
    cert=json.loads(Path('scratch-root-oct27-odd-parent-rank-certificate.json').read_text())
    flow={edge['u']:edge for edge in cert['flow']}
    first=min(flow);node=first;residues=[];cyclefee=0
    while True:
        edge=flow[node];residues.append(edge['rank_residue']);cyclefee+=edge['fee'];node=edge['v']
        if node==first:break
        assert len(residues)<=len(flow)
    assert len(residues)==16 and cyclefee==22
    state=cert['potentials'][first]['state'];rows=[]
    for copies in (1,2,4,8,16,32,64):
        counts=state[:]
        positions=sorted(r+8*i for r,n in enumerate(counts) for i in range(n))
        seen=set(positions)
        for r in residues*copies:
            p=r+8*counts[r]
            assert p not in seen
            assert all(p-g<0 or p-g in seen for g in (8,9))
            positions.append(p);seen.add(p);counts[r]+=1
        n=8*max(counts)
        positions.extend(p for p in range(n) if p not in seen)
        x=[0]*n
        for rank,p in enumerate(positions):x[p]=rank
        assert all(x[i]<x[i+g] for g in (8,9) for i in range(n-g))
        out,fee=run(x,cert['word']);out2,fee2=run(x,[12,14,11,10])
        assert out==out2 and fee[0]==fee2[0]
        assert 22*copies<=fee[0] and 8*fee[0]<=11*n
        rows.append({'copies':copies,'n':n,'moves':fee[0],'comparisons':fee[1],
                     'scans':fee[2],'cycle_lower':22*copies,'fraction':str(Fraction(fee[0],n))})
    rng=Random(271037);tested=0
    for n in (9,17,33,65,129,257):
        for _ in range(20):
            degree=[int(i>=8)+int(i>=9) for i in range(n)]
            available=[i for i in range(n) if not degree[i]];x=[0]*n
            for rank in range(n):
                p=available.pop(rng.randrange(len(available)));x[p]=rank
                for g in (8,9):
                    if p+g<n:
                        degree[p+g]-=1
                        if not degree[p+g]:available.append(p+g)
            out,fee=run(x,cert['word']);out2,fee2=run(x,[12,14,11,10])
            assert out==out2 and fee[0]==fee2[0] and 8*fee[0]<=11*n
            tested+=1
    out={'cycle_length':16,'cycle_fee':22,'cycle_sources':rows,'random_linear_extensions':tested,
         'scope':'Independent finite ordinary replay and asymptotic witness for fixed H8, not growing-H complexity.'}
    Path(__file__).with_name('scratch-root-oct27-odd-parent-rank-literal-audit.json').write_text(json.dumps(out,indent=2),encoding='utf8')
    print(json.dumps(out),flush=True)


if __name__=='__main__':main()
