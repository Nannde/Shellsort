"""Small exact search for weighted d-inversion kernel monotonicity."""
import hashlib, itertools, json, math
from pathlib import Path


def qsort(x, q):
    y = x[:]
    for i in range(q, len(y)):
        z = y[i]; j = i
        while j >= q and y[j-q] > z:
            y[j] = y[j-q]; j -= q
        y[j] = z
    return y


def lca_weight(a, b, bits):
    if a == b: return 0.0
    x = a ^ b; depth = bits - x.bit_length()
    return (depth + 1) / bits


def phi(x, d, kind):
    N = len(x); bits = max(1, (N - 1).bit_length()); total = 0.0
    for i in range(N):
        for j in range(i + d, N, d):
            if x[i] <= x[j]: continue
            span = x[i] - x[j]
            if kind == 'log': w = math.log2(1 + span)
            elif kind == 'lca': w = lca_weight(x[i], x[j], bits)
            elif kind == 'sqrt': w = math.sqrt(span)
            elif kind == 'linear': w = float(span)
            elif kind == 'constant': w = 1.0
            else: raise ValueError(kind)
            total += w
    return total


def search(Nmax=9):
    rows=[]
    for N in range(3, Nmax + 1):
        for d in range(1, N):
            for q in range(1, N):
                for kind in ('constant','linear','sqrt','log','lca'):
                    found=None
                    for x in itertools.permutations(range(N)):
                        y=qsort(list(x), q); a=phi(x,d,kind); b=phi(y,d,kind)
                        if b>a+1e-12:
                            found=dict(N=N,d=d,q=q,input=list(x),output=y,phi_before=a,phi_after=b)
                            break
                    rows.append(dict(N=N,d=d,q=q,kind=kind,monotone=(found is None),counterexample=found))
                    if found: break
    return rows


def main():
    rows=search(6)
    summary=[]
    for kind in ('constant','linear','sqrt','log','lca'):
        bad=next((r for r in rows if r['kind']==kind and not r['monotone']),None)
        summary.append(dict(kind=kind,first_counterexample=bad))
    audit=dict(finite_diagnostic_only=True,scope='complete finite q insertion passes; rank endpoints are permutation values; no asymptotic claim',
               kernels='constant, linear span, sqrt span, log rank distance, dyadic LCA normalized',summary=summary,rows=rows)
    out='scratch-agent-kernel-monotonicity-audit-61.json';Path(out).write_text(json.dumps(audit,indent=2))
    print(json.dumps(dict(output=out,summary=summary,sha256=hashlib.sha256(Path(out).read_bytes()).hexdigest()),indent=2))

if __name__=='__main__':main()
