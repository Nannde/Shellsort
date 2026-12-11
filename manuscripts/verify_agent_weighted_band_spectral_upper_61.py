"""Independent weighted profile, missing-band cutoff, and probability audit."""
from fractions import Fraction
import json
import math
from pathlib import Path


def weights(count):
    base = [Fraction(1,(1<<k)*(k+1)**2) for k in range(count)]
    total = sum(base)
    assert 1<=total<=2
    return [v/total for v in base]


def conductance(m,bands,w):
    h = Fraction(1)
    for mask in range(1,1 << m):
        size = mask.bit_count()
        if size>m//2:
            continue
        flow = sum(wk*Fraction(sum(1 for a in band for r in range(m)
                                   if mask>>r&1 and not(mask>>((r+a)%m)&1)),
                               len(band)) for wk,band in zip(w,bands))
        h = min(h,flow/size)
    return h


def sine_minimum(m,bands,w):
    return min(sum(float(wk)*sum(math.sin(math.pi*t*a/m)**2 for a in band)/len(band)
                   for wk,band in zip(w,bands)) for t in range(1,m))


def main():
    counts = dict(exact_weighted_graphs=0,exact_weighted_ideals=0,
                  smallball_log_parameters=0,missing_old_band_cutoffs=0,
                  finite_weighted_spectral_diagnostics=0,
                  arbitrary_N_top_chain_bounds=0,high_modulus_triple_bounds=0)
    for m in range(2,6):
        n = 3*m+1
        for bands in [[(1,),(m-1,)],[(1,m-1),(1,m//2)],
                      [(m-1,),(1,)]]:
            w = weights(2)
            h = conductance(m,bands,w)
            assert h>0
            energy = sine_minimum(m,bands,w)
            assert energy<=float(h)+1e-12
            gaps = [m]+[m*(1<<k)+a for k,band in enumerate(bands) for a in band]
            assert max(gaps)<n
            chain_masks = [sum(1<<i for i in range(r,n,m)) for r in range(m)]
            counts['exact_weighted_graphs'] += 1
            for mask in range(1 << n):
                if any((mask>>g)&~mask for g in gaps):
                    continue
                ell = [(mask&chain).bit_count() for chain in chain_masks]
                for k,band in enumerate(bands):
                    assert all(ell[(r+a)%m]-ell[r]<=1<<(k+1)
                               for a in band for r in range(m))
                D1 = sum(wk*Fraction(sum(abs(ell[(r+a)%m]-ell[r])
                                        for a in band for r in range(m)),len(band))
                         for wk,band in zip(w,bands))
                assert D1<=8*m
                med = sorted(ell)[m//2]
                assert 2*h*sum(abs(v-med) for v in ell)<=D1
                mean = Fraction(sum(ell),m)
                assert sum(abs(v-mean) for v in ell)<=8*m/h
                counts['exact_weighted_ideals'] += 1

    for t in range(64,1025):
        b = math.floor(t/(4*math.log(2)))
        assert math.log(2)+2*math.log(b+1)<=t/4
        assert math.log(2)+(15/16)*(math.log(15)-t/4)<=-t/8
        assert b+1>=t/(4*math.log(2))
        # t=2sqrt(log L); union exponent coefficient is strictly negative.
        assert 2/math.log(2)-1>1
        counts['smallball_log_parameters'] += 1

    for A in range(16,2049):
        tN = 2*math.sqrt(math.log(A*math.log(2)))
        bN = math.floor(tN/(4*math.log(2)))
        missing = []
        for J in range(2,A):
            tm = 2*math.sqrt(math.log(J*math.log(2)))
            bm = math.floor(tm/(4*math.log(2)))
            if J+bm+1>A:
                u = A-J
                assert u<=bN
                missing.append(u)
        assert sum(1<<u for u in missing)<=(1<<(bN+1))-2
        assert bN*math.log(2)<=tN/4
        counts['missing_old_band_cutoffs'] += 1

    for P in [16,32,64,128,256,512]:
        for n in range(P,2*P):
            for q in range(P//2,P):
                lengths = [len(range(r,n,q)) for r in range(q)]
                assert max(lengths)<=4
                assert 2*sum(ell*(ell-1)//2 for ell in lengths)<=3*n
                counts['arbitrary_N_top_chain_bounds'] += 1
    for M in [256,512,1024,2048,4096]:
        for d in range(M//2+1,M):
            distance_sum = sum(min(g%d,d-g%d) for g in [M//2,3*M//4,M-1])
            assert 4*distance_sum>d
            counts['high_modulus_triple_bounds'] += 1

    # Reuse frozen finite valid phase data; do not resample or rerun its main.
    previous = json.loads(Path('scratch-agent-spectral-stage-upper-audit-61.json')
                          .read_text(encoding='utf-8'))
    phase_rows = {(row['M'],row['kind']):row for row in previous['finite_phase_rows']}
    diagnostics = []
    for m in [128,256,512,1024,2048]:
        for kind in ['uniform_distinct','central_jitter']:
            bands = [[g%m for g in phase_rows[(2*m*(1<<k),kind)]['selected']]
                     for k in range(3)]
            w = weights(3)
            energy = sine_minimum(m,bands,w)
            diagnostics.append(dict(m=m,kind=kind,band_count=3,
                                    weights=[str(v) for v in w],
                                    minimum_weighted_sine_energy=energy))
            assert energy>0
            counts['finite_weighted_spectral_diagnostics'] += 1
    result = dict(all_checks_passed=True,counts=counts,
                  finite_weighted_diagnostics=diagnostics,
                  scope='weighted all-input upper interface; finite trig diagnostics only')
    Path('scratch-agent-weighted-band-spectral-upper-audit-61.json').write_text(
        json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(result))


if __name__=='__main__':
    main()
