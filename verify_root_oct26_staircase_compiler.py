"""Fresh independent dense and Dijkstra checks; never writes frozen outputs."""
import heapq
import json
import random
import numpy as np
from scratch_root_oct26_apery_compression import least_candidates, update, search
from scratch_root_oct26_staircase_compiler import Staircase, search as compressed_search


def dijkstra(q, generators):
    distances = [None]*q
    distances[0] = 0
    heap = [(0, 0)]
    while heap:
        d, r = heapq.heappop(heap)
        if distances[r] != d:
            continue
        for g in generators:
            s = (r+g) % q
            v = d+g
            if distances[s] is None or v < distances[s]:
                distances[s] = v
                heapq.heappush(heap, (v, s))
    return distances


def main():
    rng = random.Random(20261026)
    states = transitions = dominated = 0
    for q in range(2, 81):
        for trial in range(3):
            s = Staircase(q)
            w = np.arange(q, dtype=np.int64)*(q+1)
            generators = [q, q+1]
            for step in range(35):
                assert [s.apery(r) for r in range(q)] == list(w)
                assert list(w) == dijkstra(q, generators)
                c, z = s.stats()
                assert c == int(w.max())-q+1
                assert z == (int(w.sum())-q*(q-1)//2)//q
                full = least_candidates(w)
                small = s.candidates()
                assert set(small) <= set(full)
                states += 1
                if not full:
                    break
                for g in full:
                    r = g % q
                    h = r-g//q
                    a = r
                    while a > 1:
                        old_h = min(s.value(2*(a-1))//2, s.value(3*(a-1))//3)
                        if old_h != h:
                            break
                        a -= 1
                    representative = a+q*(a-h)
                    assert representative in small
                    assert g-representative == (r-a)*(q+1)
                    assert np.all(update(w, representative) <= update(w, g))
                    dominated += 1
                def key(g):
                    ww = update(w, g)
                    return int(ww.sum()), int(ww.max()), g
                assert min(full, key=key) == min(small, key=key)
                g = rng.choice(full)
                old_jumps = len(s.starts)
                s = s.acquire(g)
                assert len(s.starts) <= 2*old_jumps
                w = update(w, g)
                generators.append(g)
                transitions += 1
    paths = []
    for q in (16,32,64,128,256,512):
        for mode in ('genus','conductor'):
            old = search(q, 1.3, mode=mode)
            new = compressed_search(q, old['target'], mode)
            assert new['word'] == old['word']
            paths.append([q,mode,new['passes'],max(x['jumps'] for x in new['history'])])
    print(json.dumps(dict(states=states, transitions=transitions,
                         candidate_domination_checks=dominated, identical_paths=paths,
                         scope='finite verification of exact formulas; no asymptotic pass bound')))


if __name__ == '__main__':
    main()
