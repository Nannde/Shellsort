"""Fresh finite checks for PD2--PD4; not a frozen registration verifier."""
from collections import Counter, defaultdict, deque
from math import log2
from random import Random

rng = Random(20261019)


def pow2(x):
    return x > 0 and x & (x - 1) == 0


single = 0
for q in range(1, 65):
    examples = [set(range(q)), {3**j for j in range(q)}]
    examples += [set(rng.sample(range(-100000, 100001), q)) for _ in range(4)]
    for a in examples:
        edges = sum(pow2(abs(x-y)) for x in a for y in a if x < y)
        assert edges <= q*log2(q) + 1e-8
        single += 1

m = 37
helpers = sorted({2**a*3**b for a in range(6) for b in range(4)
                  if 2**a*3**b < m})
bcount = sum(3**b < m for b in range(20))
base = 1000003
product = lifted_edges = 0
for dim in range(1, 5):
    cores = [base**i for i in range(dim)]
    for trial in range(80):
        wanted = rng.randrange(2, 17)
        vertices = {tuple(0 for _ in range(dim))}
        while len(vertices) < wanted:
            v = list(rng.choice(tuple(vertices)))
            i = rng.randrange(dim)
            v[i] += rng.choice((-1, 1))*rng.choice(helpers)
            vertices.add(tuple(v))
        q = len(vertices)
        physical = {sum(c*z for c, z in zip(cores, v)): v for v in vertices}
        assert len(physical) == q
        edge_count = 0
        adjacency = defaultdict(list)
        for x in physical:
            for y in physical:
                if x >= y:
                    continue
                matches = [(i, h) for i, c in enumerate(cores)
                           for h in helpers if y-x == c*h]
                if matches:
                    assert len(matches) == 1
                    i, h = matches[0]
                    delta = tuple(physical[y][j]-physical[x][j] for j in range(dim))
                    assert delta == tuple(h if j == i else 0 for j in range(dim))
                    adjacency[x].append((y, i, h))
                    adjacency[y].append((x, i, -h))
                    edge_count += 1
        entropy_sum = 0.0
        for i in range(dim):
            counts = Counter(v[:i]+v[i+1:] for v in vertices)
            entropy_sum += sum(f*log2(f)/q for f in counts.values())
        assert entropy_sum <= log2(q)+1e-8
        assert edge_count <= bcount*q*entropy_sum+1e-8
        # Reconstruct the product coordinates by actual physical tree paths.
        root = next(iter(physical))
        lifted = {root: tuple(0 for _ in range(dim))}
        todo = deque([root])
        while todo:
            x = todo.popleft()
            for y, i, h in adjacency[x]:
                z = tuple(lifted[x][j]+(h if j == i else 0) for j in range(dim))
                if y in lifted:
                    assert lifted[y] == z
                else:
                    lifted[y] = z
                    todo.append(y)
        assert len(lifted) == q
        product += 1
        lifted_edges += edge_count

print(f"PD2 powers-two sets={single}; PD3-4 product sets={product}; "
      f"physical lifted edges={lifted_edges}; all checks passed")
