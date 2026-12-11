"""One actual rank stream through many H-preserving matching gap passes.

No threshold sources reset. Root fees use original physical positions.
"""
import json
from collections import Counter
from itertools import permutations
from pathlib import Path
from random import Random
from scratch_root_oct27_mixed_span_successors import requests
from scratch_root_oct27_blocker_triple_payment import run_pass


class Stage:
    def __init__(self,n,H,g):
        self.n,self.H,self.g=n,H,g
        self.q,self.r=divmod(g,H)
        self.count=[0]*H
        self.flux=[0]*H
        self.moves=self.roots=0

    def value(self,u):
        v=(u+self.r)%self.H
        return max(0,self.count[v]-self.count[u]-self.q-(u+self.r)//self.H)

    def feed(self,k):
        # k names the residue of the incoming rank in this stage's actual entry.
        i=k+self.H*self.count[k]
        assert i<self.n
        pred=(k-self.r)%self.H
        affected={k,pred}
        old={u:self.flux[u] for u in affected}
        self.count[k]+=1
        difference=Counter({k:1})
        positive=negative=0
        for u in affected:
            new=self.value(u);change=new-old[u]
            self.flux[u]=new
            if change:
                assert abs(change)==1
                difference[u]+=change
                difference[(u+self.r)%self.H]-=change
                positive+=change==1;negative+=change==-1
        assert positive+negative<=1 # actual ordinary matching premise
        diff={u:v for u,v in difference.items() if v}
        assert len(diff)==1 and next(iter(diff.values()))==1
        target=next(iter(diff))
        self.moves+=negative
        self.roots+=negative and i<self.g
        output_count=self.count[target]+self.flux[target]-self.flux[(target-self.r)%self.H]
        output_position=target+self.H*(output_count-1)
        assert 0<=output_position<self.n
        return target,output_position,int(negative),int(negative and i<self.g)


def pipeline(source,H,gaps):
    n=len(source)
    assert all(source[i]<source[i+H] for i in range(n-H))
    pos=[0]*n
    for i,v in enumerate(source):pos[v]=i
    stages=[Stage(n,H,g) for g in gaps]
    endpoints=[[None]*n for _ in gaps]
    for rank in range(n):
        k=pos[rank]%H
        for j,stage in enumerate(stages):
            k,i,w,root=stage.feed(k)
            endpoints[j][i]=rank
    fees=[]
    for s in stages:
        assert all(v==0 for v in s.flux)
        scan=max(0,n-s.g)
        fees.append((s.moves,s.moves+scan-s.roots,scan))
    return endpoints,fees


def check(source,H,gaps):
    predicted,fees=pipeline(source,H,gaps)
    actual=list(source)
    for j,g in enumerate(gaps):
        ev,c=run_pass(actual,g,0)
        assert actual==predicted[j]
        assert fees[j]==(len(ev),c,max(0,len(source)-g))
        assert all(actual[i]<actual[i+H] for i in range(len(source)-H))
    return dict(n=len(source),H=H,passes=len(gaps),moves=sum(f[0] for f in fees),
                comparisons=sum(f[1] for f in fees),scans=sum(f[2] for f in fees),
                rank_stage_updates=len(source)*len(gaps))


def main():
    counts=Counter();rows=[]
    # Exhaustive all ordinary entry states; retain precisely those with true
    # H-order and matching histories. Rejection is outside the theorem domain.
    for n in range(2,8):
        for source in permutations(range(n)):
            for H in range(2,n+1):
                if not all(source[i]<source[i+H] for i in range(n-H)):continue
                gaps=list(range((n+1)//2,n))[::-1]
                if not gaps:continue
                result=check(source,H,gaps)
                counts['small_histories']+=1
                counts['small_rank_updates']+=result['rank_stage_updates']
    rng=Random(271067)
    for n in (17,33,64,65,128,129,256):
        for bits in (2,3,4,5):
            source=list(range(n));rng.shuffle(source)
            actual=source[:];desc=list(requests(n,bits));offset=0
            while offset<len(desc):
                H=desc[offset][0];end=offset
                while end<len(desc) and desc[end][0]==H:end+=1
                # Pay every zero-residue prefix, including its helper requests.
                j=offset
                while j<end and desc[j][2]%H==0:
                    ev,c=run_pass(actual,desc[j][3],0)
                    counts['paid_prefix_moves']+=len(ev);counts['paid_prefix_C']+=c
                    counts['paid_prefix_scans']+=n-desc[j][3];j+=1
                if j<end:
                    assert all(actual[i]<actual[i+H] for i in range(n-H))
                    suffix=[desc[k][3] for k in range(j,end)]
                    rows.append(check(actual,H,suffix))
                    for g in suffix:run_pass(actual,g,0)
                offset=end
            assert actual==list(range(n))
    for row in rows:
        for k,v in row.items():
            if k not in ('n','H'):counts[k]+=v
    counts['actual_mixed_residue_bands']=len(rows)
    out=dict(counts=dict(counts),rows=rows,scope='Exact same-source multiresidue rank-stream representation with actual moves/root-comparisons. No low bound on total variation or final asymptotic complexity.')
    Path(__file__).with_name('scratch-root-oct27-matching-height-pipeline-audit.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
    print(json.dumps(counts),flush=True)


if __name__=='__main__':main()
