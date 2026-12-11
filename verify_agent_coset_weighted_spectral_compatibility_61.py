"""Independent elementary checks for constrained-coset spectral compatibility."""
import json
import math
from pathlib import Path


def main():
    counts = dict(character_grids=0, shifted_small_arc_checks=0,
                  probability_constant_checks=0, low_order_window_checks=0,
                  repeated_triangular_sources=0, reversed_windows=0,
                  old_prefix_comparisons=0)
    m = 1024
    for d in [4,8,16,32,64]:
        for u in range(1,m):
            T = m//math.gcd(u,m)
            if T<=d:
                value = math.sin(math.pi*u/m)**2
                assert value+1e-14>=4/(T*T)
            else:
                Q = T//d
                values = [math.sin(math.pi*u*(d*j+1)/m)**2 for j in range(Q)]
                assert abs(sum(values)/Q-.5)<1e-11
                for eta in [1e-6,.001,.01,.1,.25]:
                    small = sum(v<=eta+1e-14 for v in values)
                    assert small/Q<=math.sqrt(eta)+2/Q+1e-10
                    counts['shifted_small_arc_checks'] += 1
                for length in [2*Q,2*Q+1,3*Q-1]:
                    start = u%Q
                    mean = sum(values[(start+j)%Q] for j in range(length))/length
                    assert mean>=.25-1e-11
                    counts['low_order_window_checks'] += 1
            counts['character_grids'] += 1

    for t in range(64,161):
        b = math.floor(t/(4*math.log(2)))
        assert math.log(2)+2*math.log(b+1)<=t/4
        assert math.log(2)+(15/16)*(math.log(20)-t/4)<=-t/8
        assert 4*math.exp(-t/4)>math.exp(-t/2)
        assert 4*math.exp(-t/4)>2*math.exp(-t)
        assert (t+1)/32<=t/8
        counts['probability_constant_checks'] += 1

    for d in [8,16]:
        for L in [4,8]:
            q = d*L+1
            c = L+1
            n = 8*d*q
            ell = d//4
            score = [i//d+c*min(i%d,d-1-i%d) for i in range(n)]
            positions = sorted(range(n),key=lambda i:(score[i],i))
            x = [0]*n
            for rank,i in enumerate(positions):
                x[i] = rank
            for g in range(q+1,min(n,3*q+2)):
                if g%d in [0,1,d-1]:
                    assert all(x[i]<x[i+g] for i in range(n-g))
                    counts['old_prefix_comparisons'] += n-g
            selected = 0
            cost = 0
            for root in range(q):
                chain = list(range(root,n,q))
                cost += sum(x[chain[j]]>x[chain[k]]
                            for j in range(len(chain)) for k in range(j+1,len(chain)))
                offset = (d//2-root%d)%d
                for start in range(offset,len(chain)-ell+1,d):
                    window = chain[start:start+ell]
                    assert all(x[window[j]]>x[window[j+1]] for j in range(ell-1))
                    selected += 1
                    counts['reversed_windows'] += 1
            assert selected>=n//d-2*q
            assert selected>=n/(2*d)
            assert cost>=selected*ell*(ell-1)//2
            assert cost>=n*d/128
            counts['repeated_triangular_sources'] += 1
    result = dict(all_checks_passed=True,counts=counts,
                  scope='character-grid constants and repeated single-stage source; no band lower')
    Path('scratch-agent-coset-weighted-spectral-compatibility-audit-61.json').write_text(
        json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(result))


if __name__=='__main__':
    main()
