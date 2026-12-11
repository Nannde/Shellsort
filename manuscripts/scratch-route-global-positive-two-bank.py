"""Two paid matching banks per node, uniformly c<=2R and scale overlap O(1)."""
from random import Random


def reflected(n):
    if n == 1:
        return [0]
    child = reflected(n//2)
    return [2*r for r in child]+[2*r+1 for r in child[::-1]]


def build(d, R, mode='gray'):
    assert R % d == 1 % d
    if d == 1:
        return dict(word=[], apery=[0], conductor=0, phases=[])
    e = d//2
    child = build(e, R, mode)
    w = [r*R for r in range(d)]
    word = []

    def held(g):
        return g >= w[g % d]

    def add(g):
        nonlocal w
        if held(g):
            return
        assert held(2*g) and held(3*g)
        old = w
        w = [min(old[r], g+old[(r-g) % d]) for r in range(d)]
        word.append(g)

    for g in child['word']:
        add(2*g)
    child_entry = tuple(w)
    order = reflected(e) if mode == 'gray' else list(range(e))
    aux = [R+(s-R) % e for s in order]
    start = len(word)
    for h in aux:
        assert held(4*h) and held(6*h)
        add(2*h)
    middle = len(word)
    assert all(held(2*h) for h in range(R, R+e))
    order = reflected(d) if mode == 'gray' else list(range(d))
    primary = [R+(s-R) % d for s in order if s % 2]
    for g in primary:
        assert g % 2 and R <= g < R+d
        add(g)
    c = max(w)-d+1
    assert c <= 2*R-1
    phases = [dict(p, stride=2*p['stride']) for p in child['phases']]
    phases.append(dict(d=d, R=R, stride=1, start=start, middle=middle,
                       end=len(word), entry=child_entry))
    return dict(word=word, apery=w, conductor=c, phases=phases)


def held(v, g):
    q = len(v)
    return all(v[r] < v[(r+g) % q]+q*((r+g)//q) for r in range(q))


def matching(v, g):
    q = len(v)
    assert held(v, 2*g) and held(v, 3*g)
    output, seen, count = list(v), set(), 0
    for r in range(q):
        lift, s = divmod(r+g, q)
        other = v[s]+q*lift
        if v[r] > other:
            assert r not in seen and s not in seen
            seen.update((r, s))
            output[r], output[s] = other, v[r]-q*lift
            count += 1
    return output, count


def samples(q, rng):
    yield [-(q-1)*r for r in range(q)]
    for trial in range(8):
        z = [0]*q
        if trial < 4:
            mass = 1
            while mass < q:
                z[(q-mass) if trial % 2 else mass] += mass
                mass *= 2
            z[0] += 1
        else:
            support = rng.sample(range(q), rng.randrange(1, min(q, 12)))
            for _ in range(q):
                z[rng.choice(support)] += 1
        a = [0]
        for r in range(1, q):
            a.append(a[-1]+1-z[r])
        yield [r-q*a[r] for r in range(q)]


if __name__ == '__main__':
    rng = Random(261018)
    for J in range(3, 11):
        q = 2**J
        compiled = build(q, q+1)
        fees, hardest = [], None
        for source in samples(q, rng):
            assert held(source, q) and held(source, q+1)
            current, count = source, 0
            for g in compiled['word']:
                current, paid = matching(current, g)
                count += paid
            assert all(held(current, g) for g in range(compiled['conductor'],
                                                        compiled['conductor']+q))
            fees.append(count/q)
        print(dict(q=q, passes=len(compiled['word']), c=compiled['conductor'],
                   canonical=fees[0], sampled_max=max(fees)), flush=True)
