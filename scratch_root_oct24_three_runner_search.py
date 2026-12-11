"""Exact common-word MOVE oracle on all q-sorted inputs of one finite size.

Longest path on ONE rank-count lattice; maxima at different passes are not
added independently. Candidate search is heuristic; each evaluated word's
maximum is exact on the stated finite input class, not an all-N theorem.
"""
from __future__ import annotations

import argparse
import itertools
import json
import random

import numpy as np

from scratch_root_oct24_multichain_fold import fold, edge_fee, literal_path


class Oracle:
    def __init__(self, n: int, q: int = 3):
        self.n, self.q = n, q
        self.caps = tuple(len(range(r, n, q)) for r in range(q))
        self.states = list(itertools.product(*(range(c+1) for c in self.caps)))
        self.state_id = {a:i for i,a in enumerate(self.states)}
        self.edges = [(a,r) for a in self.states for r in range(q) if a[r]<self.caps[r]]
        self.edge_id = {e:i for i,e in enumerate(self.edges)}
        self.layers = []
        for level in range(n):
            ids = [i for i,(a,r) in enumerate(self.edges) if sum(a)==level]
            origins = np.array([self.state_id[self.edges[i][0]] for i in ids],dtype=np.int64)
            targets = []
            for i in ids:
                a,r=self.edges[i]; b=list(a);b[r]+=1
                targets.append(self.state_id[tuple(b)])
            self.layers.append((np.array(ids,dtype=np.int64),origins,np.array(targets,dtype=np.int64)))
        self.tables = {}

    def table(self, g):
        if g in self.tables:
            return self.tables[g]
        state_image = {a:fold(a,g) for a in self.states}
        image, fees = [], []
        for a,r in self.edges:
            b=list(a);b[r]+=1
            ia,ib=state_image[a],state_image[tuple(b)]
            diff=[v-u for u,v in zip(ia,ib)]
            assert diff.count(1)==1 and diff.count(0)==self.q-1
            image.append(self.edge_id[(ia,diff.index(1))])
            fees.append(edge_fee(a,r,g))
        self.tables[g]=(np.array(image,dtype=np.int64),np.array(fees,dtype=np.int64))
        return self.tables[g]

    def evaluate(self, word, witness=False):
        current=np.arange(len(self.edges),dtype=np.int64)
        action=np.zeros(len(self.edges),dtype=np.int64)
        for g in word:
            image,fee=self.table(g)
            action+=fee[current]
            current=image[current]
        dp=np.full(len(self.states),-10**15,dtype=np.int64)
        dp[self.state_id[(0,)*self.q]]=0
        for ids,origins,targets in self.layers:
            np.maximum.at(dp,targets,dp[origins]+action[ids])
        maximum=int(dp[self.state_id[self.caps]])
        if not witness:
            return maximum
        incoming={}
        for i,(a,r) in enumerate(self.edges):
            b=list(a);b[r]+=1;incoming.setdefault(tuple(b),[]).append((a,r,i))
        a=self.caps; rev=[]
        while any(a):
            prev,r,e=next((prev,r,e) for prev,r,e in incoming[a]
                          if dp[self.state_id[prev]]+action[e]==dp[self.state_id[a]])
            rev.append(r);a=prev
        ranks=list(reversed(rev)); x=[None]*self.n;counts=[0]*self.q
        for rank,r in enumerate(ranks):
            x[r+self.q*counts[r]]=rank;counts[r]+=1
        y,w=literal_path(x,word)
        assert w==maximum and y==list(range(self.n))
        return maximum,x


def normalize(word, q):
    old={q}
    out=[]
    # Exact positive closure through the largest requested gap. Removing a
    # held pass preserves the actual full orbit, not merely its endpoint.
    limit=max(word,default=1)+1
    reach=[False]*limit;reach[0]=True
    for i in range(q,limit,q):reach[i]=True
    for g in word:
        if not reach[g]:
            out.append(g)
            for i in range(g,limit):
                reach[i]=reach[i] or reach[i-g]
        if g==1:break
    return tuple(out)


def search(n, rounds, seed=0):
    oracle=Oracle(n)
    word=tuple(2**j for j in range((n-1).bit_length()-1,-1,-1))
    word=normalize(word,3)
    best=oracle.evaluate(word)
    rng=random.Random(seed)
    gaps=[g for g in range(2,n) if g%3]
    current,cur=word,best
    for iteration in range(rounds):
        proposal=list(current[:-1])
        mode=rng.randrange(4)
        if mode==0 and proposal:
            del proposal[rng.randrange(len(proposal))]
        elif mode==1 and proposal:
            i,j=rng.randrange(len(proposal)),rng.randrange(len(proposal))
            proposal[i],proposal[j]=proposal[j],proposal[i]
        elif mode==2 and proposal:
            proposal[rng.randrange(len(proposal))]=rng.choice(gaps)
        else:
            proposal.insert(rng.randrange(len(proposal)+1),rng.choice(gaps))
        candidate=normalize(tuple(proposal)+(1,),3)
        score=oracle.evaluate(candidate)
        if score < best or (score==best and len(candidate)<len(word)):
            word,best=candidate,score
        if score<=cur or rng.random()<0.015:
            current,cur=candidate,score
        if iteration%50==49:
            current,cur=word,best
    value,witness=oracle.evaluate(word,True)
    return {"n":n,"q":3,"exact_finite_worst_moves":value,"word":word,
            "witness":witness,"rank_states":len(oracle.states),
            "candidate_search_exhaustive":False}


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--n",type=int,default=30)
    p.add_argument("--rounds",type=int,default=500);p.add_argument("--seed",type=int,default=0)
    args=p.parse_args()
    print(json.dumps(search(args.n,args.rounds,args.seed)),flush=True)
