"""Independent actual ordered-support and weighted suffix audit; no old writes."""
from pathlib import Path
from fractions import Fraction as Q
from decimal import Decimal, localcontext
import hashlib
import json
import math

ROOT = Path(__file__).resolve().parent
DEPS = [
    'scratch-chebyshev-prime-weighted-critical-refresh.md', 'README.md',
    '40-proved-results-and-prior-art-ledger.md',
    'scratch-agent-weighted-positive-phase-boundary-budget-61.md',
    'scratch-agent-finite-coset-weighted-obstruction-61.md',
    'scratch-agent-full-prefix-g-grid-certificate-audit-61.md',
    'scratch-agent-full-prefix-g-grid-certificate-audit-61.json',
    'scratch-agent-coset-quasiuniform-long-insertion-61.md',
    'scratch-agent-coset-weighted-spectral-compatibility-61.md',
    'scratch-agent-frequency-two-full-prefix-drop-counterfamily-61.md',
    'verify_agent_frequency_two_full_prefix_drop_61.py',
    'scratch-agent-frequency-two-full-prefix-drop-audit-61.json',
    'scratch-root-doubled-color-full-prefix-drop-counterfamily.md',
    'scratch-root-doubled-color-full-prefix-drop-audit.json',
]

def hashes():
    return {p: hashlib.sha256((ROOT / p).read_bytes()).hexdigest() for p in DEPS}

def source(n, g, lam):
    order = sorted(range(n), key=lambda i: ((lam * i) % g, i))
    x = [0] * n
    for rank, i in enumerate(order):
        x[i] = rank
    return x

def complete(x, v):
    y = x.copy()
    for r in range(min(v, len(x))):
        y[r::v] = sorted(x[r::v])
    return y

def lis(seq):
    from bisect import bisect_left
    tails = []
    for a in seq:
        j = bisect_left(tails, a)
        if j == len(tails):
            tails.append(a)
        else:
            tails[j] = a
    return len(tails)

def support_orbits():
    cases = edges = lis_checks = 0
    for n in [13, 18, 31, 43, 65]:
        for g in [3, 5, 7, 11]:
            for lam in range(1, min(g, 4)):
                if math.gcd(g, lam) != 1:
                    continue
                x = source(n, g, lam)
                gaps = sorted(set([n-1, max(1, n//2), max(1, n//3), g+1, g]), reverse=True)
                gaps = [v for v in gaps if v < n]
                y = x.copy()
                retained = []
                for v in gaps:
                    y = complete(y, v)
                    retained.append(v)
                    d = {i for i in range(n) if y[i] != x[i]}
                    weights = {h: Q(1, len(retained)) for h in retained}
                    charged = Q(0)
                    weighted_phase = Q(0)
                    eps = min(Q(n-h, n) for h in retained)
                    for h in retained:
                        assert all(y[i] < y[i+h] for i in range(n-h))
                        inv = [i for i in range(n-h) if x[i] > x[i+h]]
                        a = lam*h % g
                        assert all((lam*i % g >= g-a) for i in inv)
                        assert len(inv) >= a*((n-h)//g)
                        for i in inv:
                            assert i in d or i+h in d
                        edges += len(inv)
                        charged += weights[h]*len(inv)
                        weighted_phase += weights[h]*Q(a, g)
                        need = n-sum(lis(x[r::h]) for r in range(min(h,n)))
                        assert len(d) >= need
                        lis_checks += 1
                    assert 2*len(d) >= charged
                    assert len(d) >= eps*n*weighted_phase/2-Q(g,2)
                    cases += 1
    return dict(actual_prefix_states=cases, source_edges_checked=edges,
                retained_LIS_checks=lis_checks)

def periodic_counts():
    checks = 0
    for g in range(3, 18):
        for lam in range(1,g):
            if math.gcd(lam,g) != 1:
                continue
            for v in range(1, 2*g+1):
                a = lam*v % g
                for length in [1, g-1, g, g+1, 3*g+4]:
                    count = sum(lam*i % g >= g-a for i in range(length)) if a else 0
                    assert count >= a*(length//g)
                    assert count >= Q(length*a,g)-a
                    checks += 1
    return checks

def cell_suffix_checks():
    cases = 0
    for b in [16, 31, 64, 127, 256]:
        for r in [2, 3, 5, 8, 13]:
            if r>b:
                continue
            cells = [(b+j*b//r, b+(j+1)*b//r) for j in range(r)]
            for n in [2*b, 2*b+1, 3*b, 5*b]:
                for eps in [Q(1,2), Q(1,3), Q(1,8), Q(1,31), Q(1,257)]:
                    threshold = (1-eps)*n
                    # Any permitted point is strictly below its cell right endpoint.
                    eligible = sum(hi-1>threshold for lo,hi in cells)
                    assert eligible <= 2*eps*r+2
                    assert all(v<=threshold for v in range(b//2,b))
                    if all(hi-lo>=4 for lo,hi in cells):
                        for choose_upper in [False,True]:
                            points = [lo+(3*(hi-lo)//4 if choose_upper else (hi-lo+3)//4)
                                      for lo,hi in cells]
                            assert all(lo<=v<hi for v,(lo,hi) in zip(points,cells))
                            assert sum(v>threshold for v in points) <= 2*eps*r+2
                    cases += 1
    return cases

def moment_implications():
    checks = 0
    # Conditional algebra, including unnormalized retained weights after trimming.
    for delta in [Q(1,2),Q(1,4),Q(1,16),Q(1,128)]:
        eps = delta/16
        r = math.ceil(16/delta)
        tau = 2*eps+Q(2,r)
        residual = delta/2
        f_good = delta-tau
        m2_lower = (f_good-residual)/20
        assert tau<=delta/4 and m2_lower>=delta/80
        assert eps*m2_lower/2>=delta**2/2560
        for vals in [(Q(0),Q(1,2)),(Q(1,4),Q(3,4)),(Q(1,3),Q(2,3))]:
            for p in [Q(1,8),Q(1,3),Q(2,3)]:
                m2 = p*vals[0]**2+(1-p)*vals[1]**2
                m1 = p*vals[0]+(1-p)*vals[1]
                assert m2<=m1
                checks += 1
    return checks

def raw_spectral_orbits():
    rows = []
    for s in [128,256,512]:
        for lam in [1,2]:
            g=s-1; n=2*s; gaps=list(range(s,2*s))
            t=2*math.sqrt(math.log(math.log(s))); delta=math.exp(-t)
            residual=160*(lam/g)**2
            if residual>delta/2:
                continue
            x=source(n,g,lam);y=x.copy()
            for v in reversed(gaps):
                y=complete(y,v)
            actual=sum(a!=b for a,b in zip(x,y))
            minimum=min(sum(math.sin(math.pi*u*v/s)**2 for v in gaps)/len(gaps)
                        for u in range(1,s))
            assert abs(minimum-0.5)<1e-11 and minimum>=delta
            # b=0 for these raw window parameters. Full cells meet occupancy,
            # but their width-one central quarter windows are empty: no C1 claim.
            assert math.floor(t/(4*math.log(2)))==0
            eps=delta/16; good=[v for v in gaps if v<=(1-eps)*n]
            tau=1-len(good)/len(gaps)
            assert tau<=2*eps+2/s
            # Here r may be less than 16/delta: use the actual removed mass.
            f_good=sum(math.sin(math.pi*(lam*(s//g))*v/s)**2 for v in good)/s
            phase2=sum(((lam*v)%g/g)**2 for v in good)/s
            phase1=sum(((lam*v)%g/g) for v in good)/s
            assert f_good<=20*phase2+residual+1e-12
            inv_charge=sum(sum(x[i]>x[i+v] for i in range(n-v)) for v in good)/s
            assert 2*actual>=inv_charge
            assert actual>=eps*n*phase1/2-g/2-1e-12
            rows.append(dict(S=s,g=g,lambda_=lam,N=n,actual_changed_sites=actual,
                             raw_min_energy=minimum,raw_delta=delta,
                             controlled_residual=residual,removed_weight=tau,
                             good_phase_first_moment=phase1,
                             scope='Actual raw full-band window; no C1 or registered-cutoff claim.'))
    return rows

def registered_scale_checks():
    logs=[]
    with localcontext() as ctx:
        ctx.prec=80
        for t in [64,65,96,128,256,512,1024]:
            z=Decimal(t)
            margin=z*z/4-z-2*z.ln()+Decimal(4).ln()
            assert margin>0
            logs.append(dict(t=t,log_rstar_over_16_exp_t=str(margin)))
    # Exact conservative finite certificates for the eventual source separation.
    # e^(4sqrt(m+1)) < 3^ceil(4sqrt(m+1)). N>=3m*2^(m^2)/4.
    separation=[]
    for m in [256,512,1024,2048]:
        g=(1<<m)-5; jbar=(m-1).bit_length()
        nmin=Q(3*m*(1<<(m*m)),4)
        root=math.isqrt(16*(m+1)); k=root+(root*root<16*(m+1))
        target=Q(1,2560*3**k)-Q(g,2*nmin)
        sparse=140*m*(jbar+1)*(Q(1,g)+Q(1,nmin))
        assert target>sparse
        assert 640*4*25*m**3<=(1<<m)
        separation.append(dict(m=m,k=k,strict_separation=True,
                               exact_margin_numerator_bits=(target-sparse).numerator.bit_length(),
                               scope='Conditional arithmetic only; no tested-window existence asserted.'))
    return logs,separation

def main():
    before=hashes()
    result=dict(scope='Actual ordered-support lower; no cost/drop upper, no cutoff claims for small arrays.',
                actual_orbits=support_orbits(), periodic_count_cases=periodic_counts(),
                exact_suffix_cell_cases=cell_suffix_checks(),
                exact_moment_implications=moment_implications(),
                raw_spectral_actual_prefixes=raw_spectral_orbits())
    result['registered_rstar_log_checks'],result['conditional_section260_separation']=registered_scale_checks()
    after=hashes()
    assert before==after
    # The manuscript and indexes are maintained by the parent task; compare
    # them within the run but keep volatile contents out of reproducible audit.
    result['frozen_dependencies_sha256']={p:h for p,h in before.items() if p not in DEPS[:3]}
    result['all_frozen_dependencies_unchanged']=True
    result['manuscript_and_indexes_readonly_within_run']=True
    result['new_verifier_sha256']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    result['new_note_sha256']=hashlib.sha256((ROOT/'scratch-agent-actual-support-spectral-61.md').read_bytes()).hexdigest()
    out=ROOT/'scratch-agent-actual-support-spectral-audit-61.json'
    out.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({k:v for k,v in result.items() if k!='frozen_dependencies_sha256'},indent=2))

if __name__=='__main__':
    main()
