"""Independent exact-integer checks for UC1--UC9, no old drivers.

Recomputes shortest paths for each completed semigroup rather than
trusting the theorem's one-step Apéry update. Finite checks supplement,
and do not replace, the all-parameter simultaneous induction.
"""
from heapq import heappop, heappush


def gray(q):
    j=q.bit_length()-1
    out=[]
    for i in range(q):
        a=i^(i>>1)
        r=0
        for _ in range(j):
            r=2*r+(a&1)
            a//=2
        out.append(r)
    return out


def apery(q,gens):
    w=[None]*q
    w[0]=0
    queue=[(0,0)]
    while queue:
        a,r=heappop(queue)
        if a!=w[r]:
            continue
        for g in gens:
            b=a+g
            s=(r+g)%q
            if w[s] is None or b<w[s]:
                w[s]=b
                heappush(queue,(b,s))
    return w


def check(q,b):
    R=b*q+1
    gens=[q,R]
    w=apery(q,gens)
    passes=0
    for r in gray(q):
        if r==0:
            continue
        low=max((w[2*r%q]+1)//2,(w[3*r%q]+2)//3,r)
        g=r+q*max(0,(low-r+q-1)//q)
        if g<w[r]:
            assert 2*g>=w[2*g%q] and 3*g>=w[3*g%q]
            gens.append(g)
            w=apery(q,gens)
            passes+=1
        if q>=8 and r%8==3:
            assert 9*w[r]<=7*R+36*q
        if q>=8 and r==pow(3,-1,q):
            assert 6*w[r]<=2*R+15*q
    z=pow(3,-1,q)
    for r in range(q):
        assert 9*w[r]<=7*R+54*q
        if r%2==0:
            assert 3*w[r]<=2*R+18*q
        if r%2 and (r%8!=3 or r==z or q<=4):
            assert 3*w[r]<=R+9*q
    c=max(w)-q+1
    assert 9*c<=7*R+45*q+9
    assert c<=6*R
    return passes


if __name__=='__main__':
    cases=passes=0
    for q in (2,4,8,16,32,64,128,256):
        for b in (1,2,3,5,8,13,31,1000):
            passes+=check(q,b)
            cases+=1
    print(dict(exact_shortest_path_sweeps=cases,
               literal_fundamental_acquisitions=passes,
               scope='UC simultaneous arithmetic bounds, not moves'))
