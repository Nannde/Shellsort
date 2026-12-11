"""Exact-integer audit of complete-graph zero-deficit tree witnesses."""
from math import comb


def insertion(state, gap):
    state = list(state)
    cost = 0
    for end in range(gap, len(state)):
        rank = state[end]
        pos = end
        while pos >= gap and state[pos-gap] > rank:
            state[pos] = state[pos-gap]
            pos -= gap
            cost += 1
        state[pos] = rank
    return state, cost


def construction(h, k):
    top = list(range((k-1)*h, k*h))
    order = [r for r in reversed(top) if r % 2]
    order += [r for r in reversed(top) if not r % 2]
    for r in reversed(range((k-1)*h)):
        order.extend((r+(k+1)*h, r))
    order += [r+k*h for r in reversed(range(h)) if r % 2]
    order += [r+k*h for r in reversed(range(h)) if not r % 2]
    state = [-1]*len(order)
    for rank, pos in enumerate(order):
        state[pos] = rank
    return state, order


def main():
    cases = arrivals = literal_prefixes = 0
    for depth in range(1, 7):
        h = 2**depth
        for k in range(2, 7):
            original, rank_positions = construction(h, k)
            size = len(original)
            assert sorted(original) == list(range(size))
            state = original
            for gap in reversed(range(k*h, (k+1)*h)):
                state, cost = insertion(state, gap)
                assert state == original and cost == 0
                literal_prefixes += 1
            state, reward = insertion(state, h)
            assert reward == 3*h*comb(k, 2)
            costs = []
            for ell in range(1, depth+1):
                state, cost = insertion(state, h//2**ell)
                costs.append(cost)
            assert state == list(range(size))
            assert costs[:-1] == [h*(3*k-1)//2]*(depth-1)
            assert costs[-1] == h*h//4+(3*k-2)*h//2
            total = sum(costs)
            assert 2*total == h*h//2+h*((3*k-1)*depth-1)
            heights = [0]*h
            double_price = parity = 0
            haar_square_norm = 2*h-2
            for pos in rank_positions:
                leaf = pos % h
                energy = h*sum(v*v for v in heights)-sum(heights)**2
                assert energy <= 8*h*(h-1)
                absolute = 0
                for ell in range(1, depth+1):
                    gap = h//2**ell
                    residue = leaf % gap
                    even = sum(heights[r] for r in range(residue, h, 2*gap))
                    odd = sum(heights[r] for r in range(residue+gap, h, 2*gap))
                    bit = (even+odd) % 2
                    absolute += abs(even-odd)
                    double_price += abs(even-odd-bit)
                    parity += bit
                # Exact complete-graph spectral Cauchy; no floating tolerance.
                assert h*absolute**2 <= haar_square_norm*energy
                heights[leaf] += 1
                arrivals += 1
            assert double_price == 2*total
            assert parity == size*depth//2
            # Whole-tree uniform-budget upper, squared over integers.
            residual4 = max(0, 4*total-size*depth)
            assert h*residual4**2 <= 16*size**2*(2*h-2)*2*h*(h-1)
            assert heights == [2*k]*h
            cases += 1
    print(dict(exact_zero_deficit_families=cases, actual_arrivals=arrivals,
               literal_noop_prefix_passes=literal_prefixes, passed=True))


if __name__ == "__main__":
    main()
