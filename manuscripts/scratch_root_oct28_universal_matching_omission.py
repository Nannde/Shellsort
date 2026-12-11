"""Construct a complete universal-matching word omitting one optional gap.

No better asymptotic sorting bound claimed. Every gap choice is made before
input. Small direct semigroup membership search is not needed: the state
is an exact truncated bitset, so this reference implementation uses O(N)
bits. It is intended for certificates, not huge integer array lengths.
"""

MANDATORY=frozenset((1,2,3,4,6))


def split(h):
    if h in MANDATORY or h<1:
        raise ValueError('gap is mandatory or invalid')
    if h%2:
        a=(h-1)//2
    elif h%4==0:
        a=h//2-1
    else:
        a=h//2-2
    b=h-a
    assert 1<a<b<h and h%a and h%b
    return a,b


def generate(n,h):
    if not 1<=h<n:
        raise ValueError('omitted gap must be nonvacuous')
    a,b=split(h)
    S=1;mask=(1<<n)-1;word=[];boundaries=[]
    def acquire(g):
        nonlocal S
        stack=[(g,False)]
        while stack:
            g,ready=stack.pop()
            if g>=n or (S>>g)&1:continue
            if not ready:
                stack.extend(((g,True),(3*g,False),(2*g,False)))
                continue
            assert all(t>=n or (S>>t)&1 for t in (2*g,3*g))
            # Exact because every multiplier >=2 is already held.
            S=(S|S<<g)&mask
            word.append(g)
        boundaries.append(len(word))
    acquire(a);acquire(b)
    assert S>>h&1 and h not in word
    acquire(1)
    assert S==mask and h not in word
    return dict(n=n,omitted=h,split=[a,b],word=word,boundaries=boundaries,
                scans=sum(n-g for g in word))
