"""Exact SAME-input fee-difference oracle on all Fix(4,6) permutations.

O(n^2) threshold states, <=4n^2 states and <=4 outgoing edges each.
Uses existing rank-edge cost identity, NOT independent per-pass maxima.
"""
import json
from collections import defaultdict
from scratch_root_oct24_boolean_word_search import literal
from scratch_root_oct27_direct_join_condensation import sharp_bounds


def chain_masks(positions):
    out=[0];prefix=0
    for count,p in enumerate(positions,1):
        prefix|=1<<p;out.append(prefix)
        if count<len(positions):out.append(prefix^(1<<p)^(1<<positions[count]))
    return out


class SparseOracle:
    def __init__(self,n):
        self.n=n
        ev=chain_masks(list(range(0,n,2)));od=chain_masks(list(range(1,n,2)))
        self.states=sorted({a|b for a in ev for b in od},key=lambda s:(s.bit_count(),s))
        assert len(self.states)==(n*n if n%2==0 else n*n-1)
        self.index={s:i for i,s in enumerate(self.states)}
        self.edges=[];self.out=[[] for s in self.states];self.inc=[[] for s in self.states]
        for i,S in enumerate(self.states):
            for p in range(n):
                if S>>p&1:continue
                j=self.index.get(S|(1<<p))
                if j is None:continue
                eid=len(self.edges);self.edges.append((i,j,p))
                self.out[i].append(eid);self.inc[j].append(eid)
        assert all(len(e)<=4 for e in self.out)
        self.tables={}

    def table(self,g):
        if g not in self.tables:
            chains=[];left=[0]*self.n;right=[0]*self.n
            for r in range(min(g,self.n)):
                ps=list(range(r,self.n,g));prefix=[0]
                for p in ps:prefix.append(prefix[-1]|(1<<p))
                mask=prefix[-1];chains.append((mask,prefix))
                for k,p in enumerate(ps):left[p]=prefix[k];right[p]=mask^prefix[k+1]
            self.tables[g]=(chains,left,right)
        return self.tables[g]

    def actions(self,word):
        images=self.states[:];W=[0]*len(self.edges);C=[0]*len(self.edges)
        for g in word:
            chains,left,right=self.table(g)
            for eid,(i,j,p) in enumerate(self.edges):
                lo,hi=images[i],images[j];diff=lo^hi
                assert diff and diff&(diff-1)==0 and lo&hi==lo
                position=diff.bit_length()-1
                moves=(lo&right[position]).bit_count()
                W[eid]+=moves;C[eid]+=moves+bool(lo&left[position])
            images=[sum(prefix[(S&mask).bit_count()] for mask,prefix in chains) for S in images]
        return W,C

    def coupling_check(self,Q):
        def image(S,g):
            return sum(prefix[(S&mask).bit_count()] for mask,prefix in self.table(g)[0])
        A=self.states[:];B=[image(S,2) for S in A]
        initial=[(x^y).bit_count() for x,y in zip(A,B)]
        assert max(initial)<=4
        checks=0
        for g in Q:
            A=[image(S,g) for S in A];B=[image(S,g) for S in B]
            for i,(x,y) in enumerate(zip(A,B)):
                assert x in self.index and y in self.index
                assert image(y,2)==y
                assert (x^y).bit_count()<=initial[i]
                assert (x^y).bit_count()<=4
                checks+=1
            initial=[(x^y).bit_count() for x,y in zip(A,B)]
        return checks

    def evaluate(self,Q):
        assert Q[-1]==1 and all(1<=g<self.n for g in Q)
        aw,ac=self.actions(Q);bw,bc=self.actions([2]+Q)
        w=[x-y for x,y in zip(aw,bw)];c=[x-y for x,y in zip(ac,bc)]
        result={}
        for name,fees,constant in [('moves',w,0),('comparisons',c,0),
                                  ('total',[x+y for x,y in zip(w,c)],-(self.n-2))]:
            dp=[-10**15]*len(self.states);dp[0]=0;parent=[None]*len(dp)
            for i in range(len(dp)):
                for eid in self.out[i]:
                    _,j,p=self.edges[eid];candidate=dp[i]+fees[eid]
                    if candidate>dp[j]:dp[j]=candidate;parent[j]=eid
            i=len(dp)-1;positions=[]
            while i:
                eid=parent[i];old,_,p=self.edges[eid];positions.append(p);i=old
            x=[0]*self.n
            for rank,p in enumerate(reversed(positions)):x[p]=rank
            _,ww,cc,ss=literal(x,Q);_,wb,cb,sb=literal(x,[2]+Q)
            actual=dict(moves=ww-wb,comparisons=cc-cb,total=ww+cc+ss-wb-cb-sb)[name]
            value=dp[-1]+constant
            assert actual==value
            assert all(x[i]<x[i+h] for h in (4,6) for i in range(max(0,self.n-h)))
            # Local Bellman upper certificate: all feasible rank edges.
            assert all(dp[j]>=dp[i]+fees[eid] for eid,(i,j,p) in enumerate(self.edges))
            result[name]=dict(maximum=value,input=x)
        return dict(n=self.n,states=len(self.states),edges=len(self.edges),suffix=Q,
                    results=result,direct_bounds=sharp_bounds(self.n),
                    scope='exact all-conditioned-input maximum for this fixed suffix; not all suffixes')


if __name__=='__main__':
    from random import Random
    rng=Random(271044);results=[]
    for n in (8,16,32,64,128):
        oracle=SparseOracle(n)
        for trial in range(6):
            choices=[2]+list(range(3,n,2));rng.shuffle(choices)
            Q=choices[:min(len(choices),trial*2)]+[1]
            r=oracle.evaluate(Q);results.append(r)
            r['coupled_mask_checks']=oracle.coupling_check(Q)
            if any(r['results'][metric]['maximum']>bound for metric,bound in
                   zip(('moves','comparisons','total'),r['direct_bounds'])):
                print(json.dumps(dict(counterexample=r)),flush=True)
        print(json.dumps(dict(n=n,states=len(oracle.states),edges=len(oracle.edges),words=6)),flush=True)
    with open('scratch-root-oct27-sparse-condition-oracle-lab.json','w',encoding='utf-8') as f:
        json.dump(dict(results=results,word_search_exhaustive=False),f,indent=2)
