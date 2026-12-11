"""Exact finite check for LD1--LD3 with small cutoffs."""
import itertools, json, math, random


def oddset(h): return list(range(h+(h&1==0),2*h,2))


def greedy(h,D,epsilon=.25):
    O=oddset(h); ds=list(range(3,D+1,2)); k=min(len(O),max(1,8*D*math.ceil(math.log(2*D))))
    target={d:(1+epsilon)*sum(g%d==0 for g in O)/len(O) for d in ds}
    # Find a deterministic lex-first set satisfying UPPER weights.  The
    # small checker uses exhaustive combinations where feasible; larger
    # cases use a seeded deterministic shuffle followed by lexicographic
    # tie-breaking.  The theorem itself uses finite exhaustive search.
    import itertools, random
    if k<=18 and len(O)<=50:
        for C in itertools.combinations(O,k):
            if all(sum(g%d==0 for g in C)/k<=target[d]+1e-15 for d in ds):
                return list(C),{d:sum(g%d==0 for g in C) for d in ds}
    for seed in range(10000):
        rng=random.Random((h<<20)^(D<<8)^seed)
        C=sorted(rng.sample(O,k))
        if all(sum(g%d==0 for g in C)/k<=target[d]+1e-15 for d in ds):
            return C,{d:sum(g%d==0 for g in C) for d in ds}
    # All of O is always exact if k=|O|; otherwise report diagnostic fail.
    if k==len(O): return O,{d:sum(g%d==0 for g in O) for d in ds}
    raise RuntimeError((h,D,k,len(O)))


def main():
    rows=[]
    for D in (3,5,7,11,15):
        for h in range(max(2*D*D+1,16),max(2*D*D+1,16)+100):
            G,c=greedy(h,D);O=oddset(h)
            assert len(G)==min(len(O),max(1,8*D*math.ceil(math.log(2*D))))
            for d in range(3,D+1,2):
                w=sum(g%d==0 for g in O)/len(O)
                assert c[d]/len(G)<=(1.25)*w+1e-15
            rows.append((D,h,len(G)))
    out={'cases':len(rows),'rows':rows[:10],'status':'all checks passed'}
    with open('scratch-agent-oct27b-global-low-denominator-hit-audit.json','w') as f:json.dump(out,f,indent=2)
    print(json.dumps(out,indent=2))


if __name__=='__main__':main()
