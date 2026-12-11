"""Fresh actual insertion check of paid2G/3G fixedrole bank."""
import random

def main():
    rng=random.Random(191921); cases=fee=0
    for n in range(4,70):
        for _ in range(20):
            gaps=set(rng.sample(range(1,n),rng.randrange(1,min(7,n))))
            helpers=sorted({a+b for a in gaps for b in gaps}|{a+b+c for a in gaps for b in gaps for c in gaps},reverse=True)
            x=rng.sample(range(n),n)
            def full(g,record=False):
                edges=[]
                for i in range(g,n):
                    j=i
                    while j>=g and x[j-g]>x[j]:
                        if record: edges.append((j-g,j))
                        x[j],x[j-g]=x[j-g],x[j]; j-=g
                return edges
            for g in helpers: full(g)
            original={(i,i+g) for g in gaps for i in range(n-g) if x[i]>x[i+g]}
            sources={a for a,b in original}; sinks={b for a,b in original}
            assert not sources&sinks
            word=list(gaps)*2; rng.shuffle(word)
            for g in word:
                events=full(g,True)
                assert all(e in original for e in events)
                assert len({i for e in events for i in e})==2*len(events)
                fee+=len(events)
            cases+=1
    print(f'SB actual full insertions: {cases} banks, {fee} successes; terminal 0')

if __name__=='__main__': main()
