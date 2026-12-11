"""Generic extended-rising-copy search for reflected affine profiles.

Profiles have an odd constant falling arm and a palindromic rising complement,
with optional long zero plateaus at the two extrema.  They are independent
static states, not registered-source orbit points.
"""
import hashlib, json, random
from pathlib import Path
from verify_agent_affine_closed_cost_61 import cycles_fold


def reflected_edges(d, L, t, rng):
    C = d // 2 - 1
    assert L % 2 == 1 and L <= C and (C - L) % 2 == 0
    s = (C - L) // 2
    P = d - L
    g = [None] * d
    for j in range(L):
        g[(s + j) % d] = -d * t
    # Rising complement sequence, with edge reflection represented by a
    # palindrome. Endpoints are forced to zero (global-extremum plateaus).
    B = 2 * (t - 1); T = t * L; n = (P - 1) // 2
    for trial in range(1000):
        u = [0] * P; rem = T
        # Fill the interior mirrored pairs while preserving exact feasibility
        # for the remaining pairs and the central fixed edge.
        for i in range(1, n):
            slots_after = n - i - 1
            cap_after = 2 * B * slots_after + B
            lo = max(0, (rem - cap_after + 1) // 2)
            hi = min(B, rem // 2)
            if hi < lo: break
            x = rng.randint(lo, hi); u[i] = u[-1-i] = x; rem -= 2 * x
        else:
            if 0 <= rem <= B:
                u[n] = rem
                if sum(u) == T:
                    for j, x in enumerate(u): g[(s + L + j) % d] = d * x
                    assert all(g[a] == g[(C - a - 1) % d] for a in range(d))
                    assert sum(g) == 0
                    return g, s, P, u
    return None


def integrate(g):
    d = len(g); w = [0]
    for x in g[:-1]: w.append(w[-1] + x)
    assert sum(w) % d == 0
    mean = sum(w) // d
    v = [x - mean for x in w]
    assert sum(v) == 0
    return v


def neg_run(g):
    d = len(g); neg = [i for i, x in enumerate(g) if x < 0]
    if not neg: return None
    for s in neg:
        if g[(s - 1) % d] >= 0:
            e = []; a = s
            while len(e) < d and g[a] < 0:
                e.append(g[a]); a = (a + 1) % d
            if len(e) == len(neg): return s, e
    return None


def rising_complement(g, trim=1):
    z = neg_run(g)
    if z is None: return []
    s, e = z; d = len(g); L = len(e)
    r = [g[(s + L + j) % d] for j in range(d - L)]
    return r[trim:len(r)-trim] if len(r) >= 2 * trim else []


def is_sublist(old, new):
    return any(old[j:j + len(new)] == new for j in range(len(old) - len(new) + 1))


def row(d, L, t, rng, trial):
    z = reflected_edges(d, L, t, rng)
    if z is None: return None
    g, s, P, u = z; v = integrate(g); p = d * t + 1; q = p - d
    x = [(a + v[a]) % d for a in range(d)]
    assert len(set(x)) == d
    assert all(v[a] + v[(d // 2 - 1 - a) % d] == 0 for a in range(d))
    assert max(-x for x in g if x < 0) < p
    assert p < 2 * q and all(x < 0 for x in g if x < 0)
    fall = neg_run(g)[1]
    old_fall_C = sum(p + x for x in fall[1:-1]) if len(fall) > 2 else 0
    assert old_fall_C < p
    fs = neg_run(g)[0]
    fall_phase = [j + (v[(fs + j) % d] - v[fs]) / q for j in range(len(fall) + 1)]
    old_fall_phasewidth = max(fall_phase) - min(fall_phase)
    assert old_fall_phasewidth < 1 + p
    old = rising_complement(g, 1)
    out = cycles_fold(v, q)
    gout = [out[(a + 1) % d] - out[a] for a in range(d)]
    new = rising_complement(gout, 1)
    # Output should retain the same odd reflection and unimodal sign pattern.
    reflected = all(out[a] + out[(d // 2 - 1 - a) % d] == 0 for a in range(d))
    copy = is_sublist(old, new)
    return dict(d=d, L=L, t=t, p=p, q=q, trial=trial, start=s, P=P,
                old_extended_trim1=old, new_extended_trim1=new,
                old_fall_C=old_fall_C, old_fall_phasewidth=old_fall_phasewidth,
                copy=copy, reflected=reflected, old_gradients=g,
                new_gradients=gout, old_state=v, new_state=out,
                units=u, old_digest=hashlib.sha256(','.join(map(str, v)).encode()).hexdigest())


def main():
    rng = random.Random(610861); rows = []; violations = []; attempts = 0
    for d in (8, 16, 32, 64):
        for L in range(1, d, 2):
            if L > d // 2 - 1: continue
            for trial in range(80):
                # Keep t well above dL so the old p/q phase-width hypotheses
                # are strongly separated from the arm length.
                t = 100000 + 17 * trial + 3 * d + L
                attempts += 1; z = row(d, L, t, rng, trial)
                if z is None: continue
                rows.append(dict(d=d, L=L, t=t, copy=z['copy'], reflected=z['reflected'],
                                 old_trim_len=len(z['old_extended_trim1']), new_trim_len=len(z['new_extended_trim1'])))
                if not z['copy']:
                    violations.append(z)
    audit = dict(finite_diagnostic_only=True,
        scope='generic dyadic odd-reflected affine profiles; independent static states, not one registered orbit',
        trim_definition='remove one gradient at each end of the extended rising complement',
        attempts=attempts, valid=len(rows), violations=len(violations),
        first_violation=violations[0] if violations else None, rows=rows,
        script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    out = 'scratch-agent-extended-rising-copy-search-61.json'
    Path(out).write_text(json.dumps(audit, indent=2), encoding='utf-8')
    print(json.dumps(dict(attempts=attempts, valid=len(rows), violations=len(violations),
        output=out, sha256=hashlib.sha256(Path(out).read_bytes()).hexdigest()), indent=2))


if __name__ == '__main__': main()
