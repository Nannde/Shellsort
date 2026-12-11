"""Fresh exact finite checks of AB3--5; not an unrestricted lower theorem."""
from heapq import heappop, heappush
from random import Random


def apery(q, coins):
    w = [10**30]*q
    w[0] = 0
    todo = [(0, 0)]
    while todo:
        value, r = heappop(todo)
        if value != w[r]:
            continue
        for g in coins:
            v, s = value+g, (r+g) % q
            if v < w[s]:
                w[s] = v
                heappush(todo, (v, s))
    return w


def run():
    rng = Random(261018443)
    histories = steps = 0
    for q in range(2, 49):
        R = q+1
        initial = [r*R for r in range(q)]
        for trial in range(8):
            current, acquired = list(initial), []
            histories += 1
            for _ in range(4*q):
                C = max(current)-q+1
                if C == 0:
                    break
                K = (C+1)//2
                candidates = [K+(r-K) % q for r in range(q)]
                candidates = [g for g in candidates if g < current[g % q]]
                if not candidates:
                    break
                g = rng.choice(candidates)
                assert 2*g >= current[2*g % q]
                assert 3*g >= current[3*g % q]
                assert all(g+h >= C for h in acquired)
                acquired.append(g)
                current = apery(q, [q, R]+acquired)
                translates = [min([initial[r]]+
                    [h+initial[(r-h) % q] for h in acquired]) for r in range(q)]
                assert current == translates
                Cstar = max(current)-q+1
                assert (len(acquired)+1)*((Cstar+q-1)//R+1) >= q
                floor_bound = R*((q+len(acquired))//(len(acquired)+1)-1)-q+1
                assert Cstar >= floor_bound
                threshold = max(0, Cstar//3)
                if threshold < Cstar/2:
                    assert [r for r in range(q) if current[r] <= threshold] == \
                           [r for r in range(q) if initial[r] <= threshold]
                steps += 1
    print(dict(histories=histories, actual_semigroup_extensions=steps,
               exact_translates=True, final_conductor_inequality=True))


if __name__ == '__main__':
    run()
