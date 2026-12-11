from itertools import permutations, product
from pathlib import Path
import json

def run(x, gaps):
    a = list(x)
    w = 0
    for g in gaps:
        for i in range(g, len(a)):
            v = a[i]
            j = i
            while j >= g and a[j-g] > v:
                a[j] = a[j-g]
                j -= g
                w += 1
            a[j] = v
    return tuple(a), w

pairs = 0
words = 0
for n in range(2, 8):
    gaps = tuple(range(1, n))
    for p in range(1, min(5, n)):
        for P in product(gaps, repeat=p-1):
            if 1 in P:
                continue
            w = P + (1,)
            M = sorted(set(gaps) - set(P) - {1}, reverse=True)
            front = P + tuple(M) + (1,)
            words += 1
            for x in permutations(range(n)):
                y0, c0 = run(x, w)
                y1, c1 = run(x, front)
                assert y0 == y1 == tuple(range(n))
                assert c1 <= c0
                pairs += 1
result = {"status":"PASS", "words":words, "word_input_pairs":pairs,
          "scope":"exhaustive prefixes length <=4, N=2..7; analytic NF1 is all-N"}
path = Path(__file__).with_name("verify_root_oct28_one_frontier_normal_form.json")
path.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
print(json.dumps(result))
