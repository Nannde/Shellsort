"""Fresh actual history checks; never imports or writes registered audits."""
from collections import Counter, defaultdict
from random import Random


def word(n):
    s = set()
    a = 1
    while a < n:
        b = a
        while b < n:
            s.add(b)
            b *= 3
        a *= 2
    return sorted(s, reverse=True)


def check(source, gaps):
    x = list(source)
    events = []
    for phase, g in enumerate(gaps):
        assert all(x[i] < x[i + 2*g] for i in range(len(x)-2*g))
        assert all(x[i] < x[i + 3*g] for i in range(len(x)-3*g))
        used = set()
        for i in range(len(x)-g):
            j = i+g
            if x[i] > x[j]:
                assert not ({i,j} & used)
                used.update((i,j))
                a,b = x[i],x[j]
                events.append((phase,g,a,b,{a:g,b:-g}))
                x[i],x[j] = b,a
    assert x == sorted(x)
    last = {}
    repeats = 0
    marked = defaultdict(Counter)
    for t,(phase,h,a,b,_) in enumerate(events):
        pair = (b,a)
        if pair in last:
            u = last[pair]
            _,g,aa,bb,_ = events[u]
            assert (aa,bb)==(a,b)
            coeff = Counter()
            participants = 0
            for v in range(u+1,t):
                pp,f,_,_,moves = events[v]
                if a in moves or b in moves:
                    assert events[u][0] < pp < phase
                    d = moves.get(b,0)-moves.get(a,0)
                    assert d % f == 0
                    coeff[f] += d//f
                    participants += (a in moves)+(b in moves)
                    marked[a-b][v] += 1
            assert all(abs(c)<=2 for c in coeff.values())
            assert g not in coeff and h not in coeff
            assert sum(f*c for f,c in coeff.items()) == g+h
            assert sum(abs(c) for c in coeff.values()) <= participants
            repeats += 1
        last[pair] = t
    for k in (1,2,4,8,16):
        load = Counter()
        for span, counter in marked.items():
            if span <= k:
                load.update(counter)
        assert all(v<=4*k for v in load.values())
    return len(events), repeats


if __name__ == '__main__':
    rng = Random(191019)
    histories = total = repeats = 0
    for n in range(2,81):
        gaps = word(n)
        sources = [list(range(n-1,-1,-1))]
        for _ in range(8):
            x = list(range(n))
            rng.shuffle(x)
            sources.append(x)
        for x in sources:
            w,r = check(x,gaps)
            histories += 1
            total += w
            repeats += r
    assert repeats > 0
    print({'histories':histories,'successes':total,'repeated_pairs':repeats,
           'status':'exact identities and marking loads PASS; no asymptotic claim'})
