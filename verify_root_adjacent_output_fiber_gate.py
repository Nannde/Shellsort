"""Independent output-conditioned (2,3) fibers and arbitrary rank-spike laws.

Uses actual permutation insertion as authority, not the frozen fold verifier.
Paired inverse walk description is independently checked against physical runs.
"""
from itertools import combinations, product, permutations
from math import factorial
from pathlib import Path
import json


def colors_array(colors):
    n = len(colors)
    x = [None]*n
    counts = [0,0]
    for rank, color in enumerate(colors):
        x[color+2*counts[color]] = rank
        counts[color] += 1
    assert all(x[i] < x[i+2] for i in range(n-2))
    return tuple(x)


def runpass(x, q):
    y = list(x)
    W = C = R = 0
    for i in range(q, len(y)):
        key = y[i]
        j = i
        failed = False
        while j >= q:
            C += 1
            if y[j-q] < key:
                failed = True
                break
            y[j] = y[j-q]
            j -= q
            W += 1
        if not failed:
            R += 1
        y[j] = key
    assert C == W+max(0,len(y)-q)-R
    return tuple(y), W, C, R


def output_array(m, spikes):
    colors = [r for j in range(m) for r in ((1,0) if j in spikes else (0,1))]
    return colors_array(colors)


def coefficients(spikes):
    spikes = sorted(spikes)
    poly = {0:1}
    for a,b in zip(spikes,spikes[1:]):
        nxt = poly.copy()
        for e,c in poly.items():
            nxt[e+b-a] = nxt.get(e+b-a,0)+c
        poly = nxt
    return poly


def gate_sources(m, spikes):
    spikes = sorted(spikes)
    if len(spikes) < 2:
        return [output_array(m,set(spikes))]
    sources = []
    for chosen in product((0,1),repeat=len(spikes)-1):
        bands = [0]*(m+1)
        for a,b,t in zip(spikes,spikes[1:],chosen):
            for j in range(a+1,b+1):
                bands[j] = t
        heights = [0]
        for j in range(m):
            if j in spikes:
                heights.append(-1)
            else:
                assert bands[j] == bands[j+1]
                heights.append(1 if bands[j] == 0 else -3)
            heights.append(-2*bands[j+1])
        colors = [(1-(b-a))//2 for a,b in zip(heights,heights[1:])]
        assert all(r in (0,1) for r in colors)
        sources.append(colors_array(colors))
    assert len(set(sources)) == 2**(len(spikes)-1)
    return sources


def mahal(n):
    poly = {0:1}
    for j in range(1,n+1):
        nxt = {}
        for e,c in poly.items():
            for d in range(j):
                nxt[e+d] = nxt.get(e+d,0)+c
        poly = nxt
    return poly


def multiply(a,b):
    out = {}
    for i,x in a.items():
        for j,y in b.items():
            out[i+j] = out.get(i+j,0)+x*y
    return out


def occupation_polynomial(m, add_final_pass):
    dp = [{0:1},{}]
    for _ in range(m):
        nxt = [{},{}]
        for before in (0,1):
            for after in (0,1):
                for spike in (0,1):
                    if spike == 0 and before != after:continue
                    fee = before+(spike if add_final_pass else 0)
                    for e,c in dp[before].items():
                        nxt[after][e+fee] = nxt[after].get(e+fee,0)+c
        dp = nxt
    return dp[0]


def main():
    exhaustive_inputs = exact_spike_fibers = explicit_sources = polynomial_cases = 0
    prefix_permutations = conditional_prefix_cases = comparison_amplifications = 0
    for m in range(1,9):
        n = 2*m
        target = {output_array(m,{j for j in range(m) if (mask>>j)&1}):mask
                  for mask in range(1<<m)}
        polys = {mask:{} for mask in range(1<<m)}
        counts = {mask:0 for mask in range(1<<m)}
        direct_union = [{},{}]
        # Every Fix2 permutation is obtained once by choosing A-rank set.
        for A in combinations(range(n),m):
            aset = set(A)
            x = colors_array([0 if i in aset else 1 for i in range(n)])
            y,w,c,r = runpass(x,3)
            exhaustive_inputs += 1
            if y not in target:
                continue
            mask = target[y]
            counts[mask] += 1
            polys[mask][w] = polys[mask].get(w,0)+1
            direct_union[0][w] = direct_union[0].get(w,0)+1
            _,tail_moves,_,_ = runpass(y,1)
            assert tail_moves == mask.bit_count()
            fee = w+tail_moves
            direct_union[1][fee] = direct_union[1].get(fee,0)+1
        for mask in range(1<<m):
            spikes = {j for j in range(m) if (mask>>j)&1}
            y = output_array(m,spikes)
            assert runpass(y,3)[0] == y
            expected = coefficients(spikes)
            assert expected == polys[mask]
            sources = gate_sources(m,spikes)
            assert len(sources) == counts[mask]
            actual_poly = {}
            for x in sources:
                out,w,c,r = runpass(x,3)
                assert out == y
                actual_poly[w] = actual_poly.get(w,0)+1
                # Reverse each first gap2 chain: actual prefix W1=C1=U2.
                original = list(x)
                for color in (0,1):
                    places = list(range(color,n,2))
                    for i,value in zip(places,reversed([x[j] for j in places])):
                        original[i] = value
                intermediate,w2,c2,_ = runpass(original,2)
                assert intermediate == x and w2 == c2 == m*(m-1)
                explicit_sources += 1
            assert actual_poly == expected
            maximum = max(expected)
            assert maximum == (max(spikes)-min(spikes) if spikes else 0)
            exact_spike_fibers += 1
            polynomial_cases += 1
        for add_final_pass in (False,True):
            expected_union = occupation_polynomial(m,add_final_pass)
            assert direct_union[int(add_final_pass)] == expected_union
            assert sum(expected_union.values()) == (3**m+1)//2
            assert max(expected_union) == (2*m-1 if add_final_pass else m-1)
            polynomial_cases += 1
        if m >= 3:
            y = output_array(m,{0,m-1})
            z = output_array(m,{0})
            swapped = tuple(n-1 if v == n-2 else n-2 if v == n-1 else v for v in y)
            assert swapped == z
            source_C = max(runpass(x,3)[2] for x in gate_sources(m,{0,m-1}))
            fixed_C = runpass(z,3)[2]
            assert source_C-fixed_C >= m-4
            comparison_amplifications += 1
        if m <= 4:
            exact_prefix = {mask:{} for mask in range(1<<m)}
            for x in permutations(range(n)):
                mid,w2,c2,_ = runpass(x,2)
                y,w3,c3,_ = runpass(mid,3)
                prefix_permutations += 1
                if y not in target:continue
                mask = target[y]
                fee = w2+w3
                exact_prefix[mask][fee] = exact_prefix[mask].get(fee,0)+1
            base = multiply(mahal(m),mahal(m))
            for mask in range(1<<m):
                assert exact_prefix[mask] == multiply(base,polys[mask])
                conditional_prefix_cases += 1
        print(f'm={m}: complete spike inverse fibers and paid-prefix sources passed',flush=True)

    big_examples = []
    for m in (10,20,40,80,160,320,640):
        y = output_array(m,{0,m-1})
        z = output_array(m,{0})
        sources = gate_sources(m,{0,m-1})
        nontrivial = max(sources,key=lambda x:runpass(x,3)[1])
        out,w,c,r = runpass(nontrivial,3)
        assert out == y and w == m-1 and r <= 3
        assert runpass(z,3)[1] == 0
        assert c-(2*m-3) >= m-4
        big_examples.append(dict(N=2*m,conditional_move_max_difference=m-1,
                                 conditional_comparison_difference=c-(2*m-3),
                                 nonroot_records=r))
    scaled_cases = 0
    for m in (3,5,8,16,40):
        for d in (1,2,3,7,20):
            n = 2*m*d
            yplus = output_array(m,{0,m-1})
            yminus = output_array(m,{0})
            paid = max(gate_sources(m,{0,m-1}),key=lambda x:runpass(x,3)[1])
            original = [None]*n
            target = [None]*n
            target_minus = [None]*n
            for r in range(d):
                local = paid if r == 0 else tuple(range(2*m))
                lifted = list(local)
                for color in (0,1):
                    places = list(range(color,2*m,2))
                    for i,value in zip(places,reversed([local[j] for j in places])):
                        lifted[i] = value
                yp = yplus if r == 0 else tuple(range(2*m))
                ym = yminus if r == 0 else tuple(range(2*m))
                for j in range(2*m):
                    original[r+d*j] = 2*m*r+lifted[j]
                    target[r+d*j] = 2*m*r+yp[j]
                    target_minus[r+d*j] = 2*m*r+ym[j]
            first,w2,c2,_ = runpass(original,2*d)
            result,w3,c3,_ = runpass(first,3*d)
            assert result == tuple(target)
            assert w2 == c2 == d*m*(m-1) and w3 == m-1
            swapped = tuple(2*m-1 if v == 2*m-2 else 2*m-2 if v == 2*m-1 else v
                            for v in target)
            assert swapped == tuple(target_minus)
            upper = d*(m*(m-1)+sum(max(0,2*m-j*3) for j in range(1,2*m)))
            assert w2+w3 <= upper and 6*upper <= 5*n*m
            scaled_cases += 1
    result = dict(exhaustive_Fix2_inputs=exhaustive_inputs,
                  exact_output_spike_fiber_cases=exact_spike_fibers,
                  explicit_inverse_and_paid_first_pass_sources=explicit_sources,
                  exact_output_polynomial_checks=polynomial_cases,
                  exhaustive_original_prefix_permutations=prefix_permutations,
                  full_prefix_Mahonian_factor_checks=conditional_prefix_cases,
                  adjacent_output_comparison_examples=comparison_amplifications,
                  scaled_paid_prefix_neighbor_examples=scaled_cases,
                  large_adjacent_output_examples=big_examples,passed=True,
                  scope='Exact (2,3) output-spike inverse fibers and conditional move law, linear rank-neighbor amplification of conditional prefix max/risk; whole-input rank-Lipschitz307 remains valid, final unrestricted matching unsolved.')
    Path('scratch-root-adjacent-output-fiber-gate-audit.json').write_text(
        json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps({k:v for k,v in result.items() if k!='large_adjacent_output_examples'},ensure_ascii=False))


if __name__=='__main__':main()
