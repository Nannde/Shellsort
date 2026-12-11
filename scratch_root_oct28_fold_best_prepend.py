"""Exact best ONE prepend for a fixed suffix and arbitrary integer budget.

No claim that iterating this local optimizer yields a globally optimal word.
"""


def action(e,word):
    total=0
    for q in word:
        d=(e+(q-1)//2)//q;total+=abs(d)
        e=(-1 if d%2 else 1)*(e-q*d)
    return total


def first_hit(word,K):
    if len(word)==1:return K+1
    q=word[0];r=(q-1)//2
    H=-1;last=0
    for e in range(r+1):
        value=action(e,word[1:])
        if value>=H:H=value;last=e
    if H>K:return first_hit(word[1:],K)
    return (K-H+1)*q-last


def best_prepend(word,K):
    assert K>=0 and word[-1]==1
    assert all(g>0 and g%2 for g in word)
    assert all(a>b for a,b in zip(word,word[1:]))
    p=word[0]
    values=[action(e,word) for e in range(p)]
    P=[];Z=[];peak=-1;last=0
    for e,value in enumerate(values):
        if value>=peak:peak=value;last=e
        P.append(peak);Z.append(last)
    V=P[-1];zfull=Z[-1]
    baseline=first_hit(word,K)
    best=(baseline,0);evaluated=0
    def accept(score,q):
        nonlocal best,evaluated
        evaluated+=1
        if score>best[0] or (score==best[0] and 0<q<best[1]):best=(score,q)
    for s in range(p):
        ell=2*s+1
        # First incomplete period, a=0, must still have q>p.
        if ell>p and P[s]<=K:
            accept((K-P[s]+1)*ell-Z[s],ell)
        # a>=1: previous complete period and current partial period compete.
        c=max(P[s],V-1)
        z=Z[s] if P[s]>=V-1 else zfull-p
        upper=K-c
        if upper<1:continue
        k=K-c+1
        linear=2*p*k-ell-p
        vertex=linear//(4*p)
        for a in {max(1,min(upper,vertex)),max(1,min(upper,vertex+1))}:
            score=-2*p*a*a+linear*a+k*ell-z
            accept(score,2*a*p+ell)
    q=best[1]
    return dict(budget=K,suffix=word,best_first_bad=best[0],
                best_radius=best[0]-1,prepend=q or None,
                word=([q]+word if q else word.copy()),candidates_evaluated=evaluated)


def greedy(K,steps=30):
    w=[1];trace=[]
    for _ in range(steps):
        result=best_prepend(w,K);trace.append(result)
        if result['prepend'] is None:return dict(status='LOCAL_OPTIMUM',word=w,trace=trace)
        w=result['word']
    return dict(status='STEP_LIMIT',word=w,trace=trace)
