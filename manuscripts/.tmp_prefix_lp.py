from scipy.optimize import linprog


SCHEDULES = {
    128: (92, 88, 63, 45, 44, 20, 16, 12, 9, 6, 4, 3, 2, 1),
    256: (255, 237, 231, 215, 183, 167, 121, 73, 45, 39, 16, 12, 9, 5, 3, 2, 1),
}


def closure_add(S, p, D):
    return {x + k * p for x in S for k in range((D - 1 - x) // p + 1)}


def analyse(D, stop=None):
    schedule = SCHEDULES[D]
    if stop is not None:
        schedule = schedule[:stop]
    S = {0}
    passes = []
    for p in schedule:
        uncovered = [k * p for k in range(1, (D - 1) // p + 1) if k * p not in S]
        U = sum(D - d for d in uncovered)
        passes.append((p, U, uncovered))
        S = closure_add(S, p, D)

    vmax = D * (D * D - 1) // 6
    # Variables x[j,r], relaxed number of swaps of rank span r in pass j.
    # Each pass/rank span has at most D-r unordered rank pairs.  The exact
    # semigroup-hole positional upper U_j is an additional row constraint.
    n = len(passes) * (D - 1)
    c = [-1.0] * n
    A = []
    b = []
    credit = [0.0] * n
    bounds = []
    for j, (p, U, _) in enumerate(passes):
        row = [0.0] * n
        for r in range(1, D):
            idx = j * (D - 1) + r - 1
            row[idx] = 1.0
            credit[idx] = p * r
            bounds.append((0.0, float(D - r)))
        A.append(row)
        b.append(float(U))
    A.append(credit)
    b.append(float(vmax))
    ans = linprog(c, A_ub=A, b_ub=b, bounds=bounds, method="highs")
    print("D", D, "passes", len(passes), "Vmax", vmax)
    print("static U sum", sum(u for _, u, _ in passes))
    min_credit = 0
    for p, U, _ in passes:
        remaining = U
        for r in range(1, D):
            take = min(D - r, remaining)
            min_credit += p * r * take
            remaining -= take
            if remaining == 0:
                break
    print("minimum credit at all static maxima", min_credit)
    print("rank-product LP", -ans.fun, "credit", sum(x * y for x, y in zip(ans.x, credit)))
    for j, (p, U, unc) in enumerate(passes):
        row = ans.x[j * (D - 1):(j + 1) * (D - 1)]
        print(p, "U", U, "LP", sum(row), "credit", sum((r + 1) * p * z for r, z in enumerate(row)), "uncovered", unc)


if __name__ == "__main__":
    analyse(128)
    analyse(128, 9)
    analyse(256)
