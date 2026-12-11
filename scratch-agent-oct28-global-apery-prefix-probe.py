"""Exact full old-frame Apéry source; exploratory constant-rho physical fees."""
import heapq
import json


def base7_digits(x):
    out = []
    while x:
        out.append(x%7)
        x //= 7
    return out


def price_separation_audit():
    # Integer form of alpha=log_7 2 at B=2^(3k): use exact
    # upper/lower scale tests only, without floating arithmetic.
    checked = 0
    for t in range(3,33):
        B = 1 << t
        for r in {0,7,14,21,7*(B//7),7*((B//7)//2)}:
            if r < 0:
                continue
            digits = base7_digits(r)
            assert not digits or digits[0] == 0
            price = sum(d*(1 << (a+1)) for a,d in enumerate(digits))
            if r:
                k = len(digits)-1
                assert price < 24*(1 << k)
                assert 7**k <= r
            else:
                assert price == 0
            checked += 1
    return checked


def case(t, rho=7, R=2, physical_scale=1, current_unit=1):
    B = 1 << t
    H = B*physical_scale
    assert current_unit%2 and 0 < current_unit < H
    cinv = pow(current_unit,-1,B)
    lam = rho-B
    gens = []
    for a in range(1, t+4):
        oldH = R**a * H
        c = current_unit*pow(lam, a, oldH)%oldH
        gap = oldH+c
        gens.append(gap)
    # H is held, so larger lifts in each residue cannot improve Apéry.
    A = [10**100]*B
    A[0] = 0
    pq = [(0,0)]
    while pq:
        price, r = heapq.heappop(pq)
        if price != A[r]:
            continue
        for gap in gens:
            rr = (r+cinv*gap)%B
            new = price+gap
            if new < A[rr]:
                A[rr] = new
                heapq.heappush(pq, (new,rr))
    # X(i)=i+A(-i) holds all old generators exactly.
    bad = sum(A[r] > A[(r-cinv*gap)%B]+gap
              for r in range(B) for gap in gens)
    V = [A[-cinv*i%B] for i in range(B)]
    g = H+current_unit
    inversions = 0
    maxell = max(V)//g
    for ell in range(1,maxell+1):
        shift = ell*g%B
        inversions += sum(V[i] > ell*g+V[(i+shift)%B]
                          for i in range(B))
    inactive_higher = []
    d = B
    while d < H:
        higher_gap = H+(current_unit*d%H)
        assert higher_gap%B == 0
        inactive_higher.append(higher_gap)
        d *= B
    return dict(t=t, B=B, H=H, rho=rho, R=R, frames=len(gens),
                current_unit=current_unit,
                inert_current_higher_passes=len(inactive_higher),
                max_price_H=max(A)/H, mean_price_H=sum(A)/(B*H),
                price_residue_one_H=A[1]/H,
                actual_moves_per_key=inversions/B,
                inversions_per_period=inversions,
                held_failures=bad,
                cutoff_complete=max(A)<R**(t+4)*H)


if __name__ == '__main__':
    rows = [case(t) for t in range(3,15)]
    lifted_rows = [case(t, physical_scale=1 << shift,current_unit=unit)
                   for t,shift,unit in [(8,16,1),(8,16,67),
                                        (10,10,341),(12,24,2049)]]
    symbolic_checks = price_separation_audit()
    output = {'cases':rows, 'physical_lift_cases':lifted_rows,
              'integer_price_checks':symbolic_checks,
              'failures':sum(r['held_failures'] for r in rows+lifted_rows)}
    with open('scratch-agent-oct28-global-apery-prefix-probe-audit.json','w') as f:
        json.dump(output,f,indent=2)
    print(json.dumps(output,indent=2))
