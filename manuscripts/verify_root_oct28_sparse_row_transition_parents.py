"""Exact positive parents across changed digit radices; no old audits."""
from math import gcd
from pathlib import Path
import json


def main():
    counts = dict(stage_parameters=0, target_parent_witnesses=0,
                  missing_lists=0, representable_multiplier_witnesses=0,
                  changed_radix_stages=0, partial_top_targets=0,
                  symbolic_production_steps=0)
    for h in range(3, 13):
        for t in range(1, min(5,h)+1):
            H,B = 1 << h, 1 << t
            for T in (t,t+1):
                A = 1 << T
                for dec in (1,2,4):
                    R,k = 1 << dec,h+dec
                    counts['stage_parameters'] += 1
                    counts['changed_radix_stages'] += int(T != t)
                    for e in reversed(range(0,h,t)):
                        d,g = 1 << e,H+(1 << e)
                        l,u = divmod(e,T)
                        old = R*H+(1 << (l*T))
                        Rd = (1 << u)*R
                        O = Rd*H+d
                        assert (1 << u)*old == O and l*T < k
                        higher = H+B*d
                        if B*d < H:
                            assert e+t in range(0,h,t)
                        else:
                            assert higher % H == 0
                            counts['partial_top_targets'] += 1
                        assert B*g == higher+(B-1)*H
                        assert gcd(g//d,B) == 1
                        count = sum(-(-((Rd-1)*s)//(B-1)) for s in range(1,B))
                        assert 2*count == B*Rd-1-gcd(Rd-1,B-1)
                        assert 2*count < B*A*R
                        counts['missing_lists'] += 1
                        for s in range(B):
                            q = -(-((Rd-1)*s)//(B-1))
                            for extra in (0,1,3):
                                Q = q+extra
                                z = B*Q+s
                                coefficient = (B-1)*Q-(Rd-1)*s
                                assert coefficient >= 0
                                assert z*g == s*O+Q*higher+coefficient*H
                                counts['representable_multiplier_witnesses'] += 1
                        counts['target_parent_witnesses'] += 1
    # Production parameters computed from encoded exponent h, never allocating2^h.
    for k in (1 << 32,(1 << 48)+17,1 << 64,1 << 128):
        T = (k.bit_length()-1)//4
        A = 1 << T
        M = -(-k//T)
        r = 0
        while (1 << (2*(r+1)))*64*A*A <= M:
            r += 1
        assert (1 << (2*r))*64*A*A <= M
        h = k-r
        t = (h.bit_length()-1)//4
        B = 1 << t
        R = 1 << r
        assert t <= T <= t+1 and h*2 >= k
        assert (B*A*R)**2*64 <= B*B*M
        counts['symbolic_production_steps'] += 1
    Path(__file__).with_suffix('.json').write_text(json.dumps(counts,indent=2))
    print(json.dumps(counts))


if __name__ == '__main__':
    main()
