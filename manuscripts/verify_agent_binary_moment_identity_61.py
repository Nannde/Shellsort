"""Exact binary moment identity: I1(x)-I1(Q_d x)=d*I_d(x)."""
import hashlib, itertools, json, random
from pathlib import Path


def insertion(x, d):
    y = x[:]
    for i in range(d, len(y)):
        z = y[i]; j = i
        while j >= d and y[j - d] > z:
            y[j] = y[j - d]; j -= d
        y[j] = z
    return y


def I1(x): return sum(x[i] > x[j] for i in range(len(x)) for j in range(i + 1, len(x)))


def Id(x, d): return sum(x[i] > x[j] for i in range(len(x)) for j in range(i + d, len(x), d))


def check(x, d):
    y = insertion(x, d)
    assert I1(x) - I1(y) == d * Id(x, d)
    assert Id(x, d) <= I1(x) // d
    return y


def main():
    exhaustive = 0
    for N in range(1, 13):
        for d in range(1, min(10, N + 1)):
            for x in itertools.product((0, 1), repeat=N):
                check(list(x), d); exhaustive += 1
    rng = random.Random(2026101192); random_checks = 0
    for _ in range(3000):
        N = rng.randrange(1, 129); d = rng.randrange(1, min(33, N + 1))
        check([rng.randrange(2) for _ in range(N)], d); random_checks += 1
    audit = dict(all_checks_passed=True, seed=2026101192, exhaustive=exhaustive,
        random_checks=random_checks,
        identity='I1(x)-I1(Q_d x)=d*Id(x)',
        proof_scope='all finite binary arrays, including unequal d-chain lengths',
        transfer_caveat='An external weighted-spectral I1 bound applies only after all old weighted generators/anchors establishing it have executed on the current prefix; the binary identity alone is not a full-word mixed-prefix bound.')
    out = 'scratch-agent-binary-moment-identity-audit-61.json'
    Path(out).write_text(json.dumps(audit, indent=2), encoding='utf-8')
    print(json.dumps(dict(output=out, exhaustive=exhaustive, random_checks=random_checks,
        sha256=hashlib.sha256(Path(out).read_bytes()).hexdigest()), indent=2))


if __name__ == '__main__': main()
