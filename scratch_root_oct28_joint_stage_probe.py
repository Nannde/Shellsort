"""Exploratory exact static-envelope optimizer; not a whole-input lower."""
from functools import lru_cache
from pathlib import Path
import json
import time
from verify_root_oct28_weighted_ray_compiler import closure, ready, states


def solve(n, seconds=20):
    deadline = time.monotonic()+seconds
    full = (1 << n)-1
    price_calls = 0

    @lru_cache(None)
    def price(S, g):
        nonlocal price_calls
        price_calls += 1
        if time.monotonic() > deadline:
            raise TimeoutError
        pred = [sum(1 << i for i in range(j) if j-i in S)
                for j in range(n)]
        lower = [sum(1 << i for i in range(j % g, j, g)) for j in range(n)]

        @lru_cache(None)
        def dp(used):
            if used == full:
                return 0
            best = -1
            for v in range(n):
                if not used >> v & 1 and pred[v] & used == pred[v]:
                    gain = (lower[v] & ~used).bit_count()
                    best = max(best, gain+dp(used | 1 << v))
            return best
        return dp(0)

    def optimize(fundamental):
        @lru_cache(None)
        def dp(S):
            if 1 in S:
                return 0, ()
            return min((n-g+price(S, g)+dp(closure(S, g, n))[0],
                        (g,)+dp(closure(S, g, n))[1])
                       for g in range(1, n) if g not in S
                       and (not fundamental or ready(S, g, n)))
        return dp(frozenset({0}))

    try:
        general = optimize(False)
        fundamental = optimize(True)
        # Probe whether the particular all-missing-ray compiler has an
        # additive static-envelope loss, despite actual move domination.
        worst = (1., None)
        ray_over_joint = (0., None)
        excess_counter = None
        for S in states(n):
            for g in range(1, n):
                if g in S:
                    continue
                T = S
                total = 0
                macro = [h for h in range(g, n, g) if h not in S][::-1]
                for h in macro:
                    total += price(T, h)
                    T = closure(T, h, n)
                ratio = total/price(S, g)
                if ratio > worst[0]:
                    worst = ratio, dict(S=sorted(S), g=g, macro=macro,
                                        direct=price(S,g), expanded=total)
                Q=sum(n-h for h in macro)
                B=n-g
                ratio=Q/(price(S,g)+B)
                if ratio>ray_over_joint[0]:
                    ray_over_joint=ratio, dict(S=sorted(S),g=g,Q=Q,B=B,
                                               direct=price(S,g))
                if 2*price(S,g)<Q-B:
                    excess_counter=dict(S=sorted(S),g=g,Q=Q,B=B,
                                        direct=price(S,g))
        return dict(n=n, status='EXACT_FINITE_ENVELOPE', general=general,
                    fundamental=fundamental, worst_macro=worst,
                    price_calls=price_calls,ray_over_joint=ray_over_joint,
                    excess_half_counter=excess_counter)
    except TimeoutError:
        return dict(n=n, status='UNKNOWN', price_calls=price_calls)


if __name__ == '__main__':
    rows=[]
    for n in range(2,15):
        row=solve(n)
        rows.append(row)
        print(json.dumps(row),flush=True)
        if row['status']=='UNKNOWN':
            break
    Path(__file__).with_suffix('.json').write_text(json.dumps(rows,indent=2)+'\n')
