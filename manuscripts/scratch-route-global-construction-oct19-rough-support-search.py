"""Independent constructive support search, never a complexity certificate.

The fixed point is exact: allowed gaps may be acquired only when 2g,3g
are already in the retained additive semigroup.  The initial semigroup
is {0} union [N,infinity).  An acquired fundamental gap adds S union(g+S)
in one shift, since all multiples kg (k>=2) were already held.
"""
from random import Random


def smooth(n):
    a = set()
    x = 1
    while x < n:
        y = x
        while y < n:
            a.add(y)
            y *= 3
        x *= 2
    return a


def close(n, allowed, want_word=False):
    mask = (1 << n) - 1
    state = 1
    pending = sorted(allowed)
    word = []
    while pending:
        progress = False
        rem = []
        for g in pending:
            if (state >> g) & 1:
                continue
            if (2*g >= n or (state >> (2*g)) & 1) and (
                    3*g >= n or (state >> (3*g)) & 1):
                state |= (state << g) & mask
                word.append(g)
                progress = True
            else:
                rem.append(g)
        if state & 2:
            return word if want_word else True
        if not progress:
            return None if want_word else False
        pending = rem
    return None if want_word else False


def minimize(n, allowed, order):
    keep = set(allowed)
    for g in order:
        if g not in keep:
            continue
        keep.remove(g)
        if not close(n, keep):
            keep.add(g)
    return keep


def search(n, rounds=100):
    rng = Random(2026101901+n)
    base = smooth(n)
    assert close(n, base)
    best = base
    neutral = [base]
    rough = [g for g in range(2,n) if g not in base]
    for turn in range(rounds):
        parent = rng.choice(neutral)
        extra = rng.sample(rough, min(len(rough), 1+(turn % 4 == 3)))
        trial = parent | set(extra)
        if turn % 5 == 4:
            trial |= rng.choice(neutral)
        order = list(trial)
        rng.shuffle(order)
        candidate = minimize(n, trial, order)
        if len(candidate) < len(best):
            best = candidate
            print({'N':n,'pratt':len(base),'best':len(best),
                   'support':sorted(best),'word':close(n,best,True)},flush=True)
        if len(candidate) <= len(best)+2:
            neutral.append(candidate)
            if len(neutral)>80:
                neutral.pop(rng.randrange(len(neutral)-1))
    print({'N':n,'pratt':len(base),'best':len(best),'rounds':rounds},flush=True)


if __name__ == '__main__':
    for n in (33,48,64,96,128,192,256,384,512,768,1024):
        search(n,300)
