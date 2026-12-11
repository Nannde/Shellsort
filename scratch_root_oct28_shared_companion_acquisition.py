"""Fixed universally matching acquisition of the dyadic-drop companion family.

This is an O(N log^2 N) construction, not a better Shellsort upper bound.
It uses only integer generation; no input array is consulted.
"""
def parameters(n):
    k = 0
    while 3*4**(k+1)+1 <= n:
        k += 1
    if k < 2:
        return None
    g = 3**k
    return k, g, [4**j*3**(k-j)-g for j in range(2, k+1)]


def generate(n, complete=True, omit_redundant_triples=False):
    assert n >= 1
    seen = set()
    word = []
    phases = []
    implied = set()

    def execute(h):
        if h < n and h not in seen and h not in implied:
            seen.add(h)
            word.append(h)

    def acquire(h):
        stack = [(h, False)]
        while stack:
            h, parents_done = stack.pop()
            if h >= n or h in seen or h in implied:
                continue
            if parents_done:
                execute(h)
            else:
                stack.extend(((h, True), (3*h, False), (2*h, False)))

    def dyadic(h):
        # Caller's real retained orders include 3h. Consequently every
        # triple parent of these descending powers is already held.
        values = []
        while h < n:
            values.append(h)
            h *= 2
        for h in reversed(values):
            execute(h)

    def record(name, start):
        phases.append(dict(name=name, begin=start, end=len(word),
                           passes=len(word)-start,
                           scans=sum(n-h for h in word[start:])))

    data = parameters(n)
    if data is None:
        acquire(1)
        record('small_size_completion', 0)
        return dict(n=n, k=None, g=None, companions=[], word=word,
                    phases=phases, prefix_end=len(word), target_end=len(word),
                    scans=sum(n-h for h in word), complete=True,
                    omit_redundant_triples=omit_redundant_triples,
                    omitted_implied_gaps=[])
    k, g, companions = data
    start = len(word); acquire(2*g); record('seed_2g', start)
    start = len(word); acquire(3*g); record('seed_3g', start)
    for j, h in enumerate(companions, 2):
        start = len(word)
        if j == 2:
            # 9h_2=7g is held from the paid 2g,3g seed.
            dyadic(3*h)
        elif j >= 4 and omit_redundant_triples:
            # OLD MD2: 3h_j=h_(j-1)+4h_(j-2)+2g. All three terms
            # are held at this actual checkpoint; omit this inert pass.
            assert 3*h == companions[j-3]+4*companions[j-4]+2*g
            implied.add(3*h)
        else:
            # 6h=8h_prev+2g and9h=12h_prev+3g.
            execute(3*h)
        dyadic(h)
        record('companion_'+str(j), start)
    prefix_end = len(word)
    start = len(word); execute(g); record('concentrated_drop', start)
    target_end = len(word)
    if complete:
        start = len(word); acquire(1); record('completion', start)
    return dict(n=n, k=k, g=g, companions=companions, word=word, phases=phases,
                prefix_end=prefix_end, target_end=target_end, complete=complete,
                scans=sum(n-h for h in word),
                omit_redundant_triples=omit_redundant_triples,
                omitted_implied_gaps=sorted(h for h in implied if h<n))


if __name__ == '__main__':
    import argparse
    import json
    parser = argparse.ArgumentParser()
    parser.add_argument('n', type=int)
    parser.add_argument('--summary', action='store_true')
    parser.add_argument('--omit-redundant-triples', action='store_true',
                        help='use OLD MD2 identity to omit implied companion triples')
    args = parser.parse_args()
    result = generate(args.n,omit_redundant_triples=args.omit_redundant_triples)
    if args.summary:
        result['passes'] = len(result.pop('word'))
    print(json.dumps(result))
