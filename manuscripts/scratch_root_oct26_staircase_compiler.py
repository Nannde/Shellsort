"""Exact event-based Apéry acquisitions; heuristic word choice, no asymptotic bound.

SC1--5 in scratch-root-oct26-apery-staircase-candidates.md.
Python integers and compressed monotone staircases support arbitrary q.
No registered artifact is imported or overwritten.
"""
from __future__ import annotations
from bisect import bisect_right
from dataclasses import dataclass
import argparse
import json
import time


@dataclass(frozen=True)
class Staircase:
    q: int
    starts: tuple[int, ...] = (0,)
    values: tuple[int, ...] = (0,)

    def value(self, s: int) -> int:
        t, r = divmod(s, self.q)
        return self.values[bisect_right(self.starts, r)-1]+t*(self.q+1)

    def apery(self, r: int) -> int:
        assert 0 <= r < self.q
        return r*(self.q+1)-self.q*self.value(r)

    def stats(self) -> tuple[int, int]:
        area = 0
        peak = 0
        for a, b, v in zip(self.starts, self.starts[1:]+(self.q,), self.values):
            area += (b-a)*v
            peak = max(peak, (b-1)*(self.q+1)-self.q*v)
        return peak-self.q+1, self.q*(self.q-1)//2-area

    def candidates(self) -> list[int]:
        jumps = self.starts[1:]+(self.q,)
        positions = {1}
        for k in (2, 3):
            for b in jumps:
                for j in range(k):
                    t = b+j*self.q
                    if t <= k*(self.q-1):
                        positions.add((t+k-1)//k)
        result = []
        previous_h = None
        for r in sorted(positions):
            if not 1 <= r < self.q:
                continue
            h = min(self.value(2*r)//2, self.value(3*r)//3)
            assert h <= r
            if h == previous_h:
                continue
            previous_h = h
            if h > self.value(r):
                result.append(r+self.q*(r-h))
        return result

    def acquire(self, g: int) -> Staircase:
        k, r = divmod(g, self.q)
        assert r and g < self.apery(r)
        for multiple in (2, 3):
            assert multiple*g >= self.apery(multiple*r % self.q)
        h = r-k
        sites = sorted(set(self.starts) | {(a+r) % self.q for a in self.starts})
        new_starts, new_values = [], []
        for s in sites:
            v = max(self.value(s), self.value(s-r)+h)
            if not new_values or v != new_values[-1]:
                new_starts.append(s)
                new_values.append(v)
        assert new_starts[0] == 0 and new_values[0] == 0
        assert all(a < b for a,b in zip(new_values, new_values[1:]))
        return Staircase(self.q, tuple(new_starts), tuple(new_values))


def search(q: int, target: int, mode: str = 'genus', max_steps: int = 10000):
    assert q >= 2 and target >= 0
    state = Staircase(q)
    word, history = [], []
    start = time.monotonic()
    while state.stats()[0] > target and len(word) < max_steps:
        best = None
        options = state.candidates()
        for g in options:
            nxt = state.acquire(g)
            c, z = nxt.stats()
            if mode == 'genus':
                score = (z, c, g)
            elif mode == 'conductor':
                score = (c, z, g)
            elif mode == 'product':
                score = ((c+q-1)*(q*z+q*(q-1)//2), c, g)
            else:
                raise ValueError(mode)
            if best is None or score < best[0]:
                best = score, g, nxt
        assert best is not None
        _, g, state = best
        word.append(g)
        c, z = state.stats()
        history.append(dict(gap=g, conductor=c, genus=z,
                            jumps=len(state.starts), candidates=len(options)))
    return dict(q=q, target=target, mode=mode, word=word, passes=len(word),
                final_conductor=state.stats()[0], history=history,
                status='VALID_WORD_ONLY' if state.stats()[0] <= target else 'UNKNOWN',
                seconds=time.monotonic()-start)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--q', type=int, default=512)
    parser.add_argument('--target', type=int, required=True)
    parser.add_argument('--mode', choices=('genus','conductor','product'), default='genus')
    parser.add_argument('--max-steps', type=int, default=10000)
    args = parser.parse_args()
    print(json.dumps(search(args.q, args.target, args.mode, args.max_steps)))
