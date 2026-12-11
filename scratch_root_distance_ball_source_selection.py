"""Exact Bernoulli-set inventory and deterministic conditional-expectation source.

Source class only, no approximation to ALL subsets asserted. Integer/Fraction
counts; no old kernel or optimizer imports. Uses ANY directed distances.
"""
from fractions import Fraction


def distance_matrix(d,edges):
    D=[[0 if r==s else None for s in range(d)] for r in range(d)]
    for s,c in edges:
        assert 0<=s<d and c>=0
        for r in range(d):
            v=(r+s)%d
            if D[r][v] is None or D[r][v]>c:D[r][v]=c
    for k in range(d):
        for r in range(d):
            if D[r][k] is None:continue
            for s in range(d):
                if D[k][s] is None:continue
                v=D[r][k]+D[k][s]
                if D[r][s] is None or v<D[r][s]:D[r][s]=v
    return D


def source(D,A,q,reverse=False):
    d=len(D);F=[]
    for r in range(d):
        values=[D[a][r] if reverse else D[r][a] for a in A]
        value=min([q]+[v for v in values if v is not None])
        F.append(-value if reverse else value)
    return F


def finite_inventory(F,N):
    d=len(F);q,b=divmod(N,d);n=[q+int(r<b) for r in range(d)];total=0
    for r in range(d):
        for s in range(r+1,d):
            delta=F[r]-F[s]
            if delta>0:
                t=min(delta,n[s]);total+=n[s]*t-t*(t-1)//2
            elif delta<0:
                t=min(-delta,max(n[r]-1,0));total+=n[r]*t-t*(t+1)//2
    return total


def expected_gini(D,q,p,included=frozenset(),excluded=frozenset(),reverse=False):
    """Exact level-set formula. q iteration for this simple version; finite
    inventory expectation below instead compresses distance breakpoints."""
    d=len(D);a=1-p;decided=included|excluded
    def avoid(B):
        if B&included:return Fraction(0)
        return a**len(B-decided)
    total=Fraction(0)
    for h in range(1,q+1):
        balls=[frozenset(v for v in range(d) if
                        (D[v][r] if reverse else D[r][v]) is not None and
                        (D[v][r] if reverse else D[r][v])<h) for r in range(d)]
        for r in range(d):
            for s in range(r+1,d):
                total+=avoid(balls[r])+avoid(balls[s])-2*avoid(balls[r]|balls[s])
    return total


def expected_inventory(D,N,p,included=frozenset(),excluded=frozenset(),reverse=False):
    """Exact joint distance tails at <=d+1 distinct levels per residue.
    Handles empty seed set, infinity, huge q, and partial periods."""
    d=len(D);q=N//d;assert q>=1 and 0<=p<=1 and not included&excluded
    m,b=divmod(N,d);n=[m+int(r<b) for r in range(d)]
    a=1-p;decided=included|excluded
    levels=[];balls=[]
    for r in range(d):
        distances=[D[v][r] if reverse else D[r][v] for v in range(d)]
        height=sorted({0,q}|{v for v in distances if v is not None and v<q})
        levels.append(height)
        balls.append({h:frozenset(v for v,t in enumerate(distances) if t is not None and t<h)
                      for h in height})
    cache={}
    def avoid(B):
        if B in cache:return cache[B]
        value=Fraction(0) if B&included else a**len(B-decided)
        cache[B]=value;return value
    total=Fraction(0)
    for r in range(d):
        for s in range(r+1,d):
            def tail(x,y):
                if x is None or y is None:return Fraction(0)
                return avoid(balls[r][x]|balls[s][y])
            for i,x in enumerate(levels[r]):
                nxtx=levels[r][i+1] if i+1<len(levels[r]) else None
                for j,y in enumerate(levels[s]):
                    nxty=levels[s][j+1] if j+1<len(levels[s]) else None
                    mass=tail(x,y)-tail(nxtx,y)-tail(x,nxty)+tail(nxtx,nxty)
                    assert mass>=0
                    delta=(x-y)*(-1 if reverse else 1)
                    if delta>0:
                        t=min(delta,n[s]);fee=n[s]*t-t*(t-1)//2
                    else:
                        t=min(-delta,max(n[r]-1,0));fee=n[r]*t-t*(t+1)//2
                    total+=mass*fee
    return total


def select_source(D,N,p,reverse=False):
    d=len(D);included=frozenset();excluded=frozenset()
    initial=expected_inventory(D,N,p,reverse=reverse);current=initial;trace=[]
    for r in range(d):
        yes=expected_inventory(D,N,p,included|{r},excluded,reverse)
        no=expected_inventory(D,N,p,included,excluded|{r},reverse)
        assert current==p*yes+(1-p)*no
        if yes>=no:
            included=included|{r};nxt=yes;choice=True
        else:
            excluded=excluded|{r};nxt=no;choice=False
        assert nxt>=current
        trace.append(dict(residue=r,include=choice,conditionalExpectation=str(nxt)))
        current=nxt
    F=source(D,included,N//d,reverse);value=finite_inventory(F,N)
    assert value==current and value>=initial
    return dict(seedSet=sorted(included),source=F,inventory=value,initialExpectation=str(initial),
                includeProbability=str(p),reverse=reverse,trace=trace)
