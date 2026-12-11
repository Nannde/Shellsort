"""Exact maximum of a SAME-input fee difference on Fix(4,6).

Specializes existing whole-word rank-path method. Word search is NOT
exhaustive unless explicitly enumerated; each returned value is exact.
"""
import json
import numpy as np
from scratch_root_oct24_boolean_word_search import Oracle,literal
from scratch_root_oct27_direct_join_condensation import sharp_bounds


class DifferenceOracle(Oracle):
    def __init__(self,n):
        super().__init__(n)
        allowed=np.ones(len(self.all),dtype=bool)
        for g in (4,6):
            for i in range(n-g):
                allowed &= ((self.all & (1<<(i+g)))==0)|((self.all & (1<<i))!=0)
        self.allowed=allowed
        self.valid_layers=[x[allowed[x]] for x in self.layers]

    def actions(self,word):
        F=self.all.copy();move=np.zeros((self.n,len(F)),dtype=np.int32)
        comp=np.zeros_like(move)
        for g in word:
            image,(left,right)=self.table(g)
            for p,S in enumerate(self.origins):
                T=F[S];r=self.bitindex[F[S|(1<<p)]^T]
                inv=np.bitwise_count(T&right[r]).astype(np.int32)
                move[p,S]+=inv
                comp[p,S]+=inv+(T&left[r]!=0)
            F=image[F]
        return move,comp

    def maximize(self,action,constant):
        dp=np.full(len(self.all),-10**8,dtype=np.int32);dp[0]=0
        for layer in self.valid_layers:
            for p in range(self.n):
                S=layer[(layer&(1<<p))==0];T=S|(1<<p)
                good=self.allowed[T];S=S[good];T=T[good]
                dp[T]=np.maximum(dp[T],dp[S]+action[p,S])
        S=(1<<self.n)-1;rev=[]
        while S:
            p=next(p for p in range(self.n) if S&(1<<p) and self.allowed[S^(1<<p)]
                   and dp[S^(1<<p)]+action[p,S^(1<<p)]==dp[S])
            rev.append(p);S^=1<<p
        x=[0]*self.n
        for r,p in enumerate(reversed(rev)):x[p]=r
        return int(dp[-1])+constant,x

    def evaluate_difference(self,Q):
        assert Q[-1]==1
        aw,ac=self.actions(Q);bw,bc=self.actions([2]+Q)
        w,c=aw-bw,ac-bc
        out={}
        for metric,action,constant in [('moves',w,0),('comparisons',c,0),('total',w+c,-max(0,self.n-2))]:
            value,x=self.maximize(action,constant)
            _,w0,c0,s0=literal(x,Q);_,w1,c1,s1=literal(x,[2]+Q)
            actual=dict(moves=w0-w1,comparisons=c0-c1,total=w0+c0+s0-w1-c1-s1)[metric]
            assert actual==value and all(x[i]<x[i+g] for g in (4,6) for i in range(max(0,self.n-g)))
            out[metric]=dict(maximum=value,input=x)
        return dict(n=self.n,suffix=Q,results=out,direct_bounds=sharp_bounds(self.n),
                    scope='exact SAME-input maximum for this word only')


if __name__=='__main__':
    from random import Random
    rng=Random(271043);results=[]
    for n in (8,12,16,20):
        oracle=DifferenceOracle(n)
        for trial in range(12 if n<20 else 4):
            choices=[2]+list(range(3,n,2));rng.shuffle(choices)
            Q=choices[:rng.randrange(len(choices)+1)]+[1]
            r=oracle.evaluate_difference(Q);results.append(r)
            if any(r['results'][m]['maximum']>b for m,b in zip(('moves','comparisons','total'),r['direct_bounds'])):
                print(json.dumps(dict(counterexample=r)),flush=True)
                break
        print(json.dumps(dict(n=n,words=sum(r['n']==n for r in results))),flush=True)
    with open('scratch-root-oct27-conditional-difference-oracle-lab.json','w',encoding='utf-8') as f:
        json.dump(dict(results=results,word_search_exhaustive=False),f,indent=2)
