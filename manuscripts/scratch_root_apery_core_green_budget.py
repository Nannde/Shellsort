"""Exact Apéry Green envelopes and complete paid Shellsort-word certificates.

No file writes. All real prefix passes and scans are paid. Virtual orders
at distances >= N are vacuous, not free physical passes. The main new
constructor hits bad core states and permits every within-stage order.
Budget exhaustion returns UNKNOWN, with no partial bound or word.
"""
from fractions import Fraction
from heapq import heappop, heappush
from math import gcd, isqrt
from itertools import combinations

CORE_THRESHOLD = 1 << 61


def green_envelope(w):
    q = len(w)
    if not q or w[0] != 0 or any(type(v) is not int or v < 0 or v % q != r
                                for r, v in enumerate(w)):
        raise ValueError('Apéry shape required; semantic provenance is separate')
    result = Fraction(sum(w[r]*w[-r % q] for r in range(q)), 4*q)-Fraction(q*q-1,24)
    assert result >= 0
    return result


def _adjoin_apery(w, g):
    """Requires a genuine cofinite-semigroup Apéry vector for the SAME q.

    Two forward relaxations on each g-cycle suffice for every shortest
    path (at most cycle_length-1 edges). Exactly 2q edge relaxations.
    """
    if type(g) is not int or g < 1:
        raise ValueError('positive gap required')
    q = len(w); out = list(w); e = gcd(q,g); length = q//e
    for root in range(e):
        r = root
        for _ in range(2*length):
            s = (r+g) % q
            out[s] = min(out[s],out[r]+g)
            r = s
    assert all(out[r] <= w[r] and out[r] % q == r for r in range(q))
    return tuple(out)


def apery_history(generators, word=(), *, max_modulus=100000, max_work=10000000):
    gens = tuple(sorted(set(generators))); word = tuple(word)
    if not gens or any(type(v) is not int or v < 1 for v in gens+word):
        raise ValueError('positive generators/gaps required')
    d = 0
    for g in gens:
        d = gcd(d,g)
    if d != 1:
        raise ValueError('cofinite entry required')
    q = min(gens)
    if q > max_modulus:
        return dict(status='UNKNOWN',history=None,reason='modulus budget')
    work = 0; dist = [None]*q; dist[0] = 0; heap = [(0,0)]
    while heap:
        value,r = heappop(heap)
        if dist[r] != value:
            continue
        for g in gens:
            work += 1
            if max_work is not None and work > max_work:
                return dict(status='UNKNOWN',history=None,reason='Apéry work budget')
            s = (r+g) % q; z = value+g
            if dist[s] is None or z < dist[s]:
                dist[s] = z; heappush(heap,(z,s))
    w = tuple(dist); history = [dict(apery=w,green=green_envelope(w))]
    for g in word:
        work += 3*q
        if max_work is not None and work > max_work:
            return dict(status='UNKNOWN',history=None,reason='update work budget')
        out = _adjoin_apery(w,g)
        old_green = history[-1]['green']; new_green = green_envelope(out)
        assert new_green <= old_green
        history.append(dict(apery=out,green=new_green,gap=g,
                            envelope_release=old_green-new_green))
        w = out
    return dict(status='EXACT_APERY_HISTORY',q=q,history=tuple(history),work=work)


def binary_slack(a, w, *, max_cells=1000000):
    """Nonnegative directed products; accepts only an actual held ideal."""
    a = tuple(a); q = len(w)
    if len(a) != q or any(type(v) is not int or v < 0 for v in a):
        raise ValueError('nonnegative q-chain counts required')
    if q*q > max_cells:
        return dict(status='UNKNOWN',slack=None,reason='product-cell budget')
    b = tuple(r+q*v for r,v in enumerate(a)); numerator = 0
    for d in range(q):
        for r in range(q):
            delta = b[(r+d) % q]-b[r]
            right = w[d]-delta; left = w[-d % q]+delta
            if right < 0 or left < 0:
                raise ValueError('entry does not hold the retained semigroup')
            numerator += right*left
    tau = sum(a)
    M = sum(r*v+q*v*(v-1)//2 for r,v in enumerate(a))-tau*(tau-1)//2
    slack = Fraction(numerator,4*q*q)
    assert M+slack == green_envelope(w)
    return dict(status='EXACT_NONNEGATIVE_SLACK',moment=M,slack=slack)


def _adjoin_flags(flags,g):
    out = list(flags)
    for h in range(g,len(out)):
        out[h] = out[h] or out[h-g]
    return tuple(out)


def _chain_row(n,g,held):
    """Held is EXACT truncated positive additive closure of the actual prefix."""
    m = (n+g-1)//g
    local = tuple(held[k*g] if k*g < n else True for k in range(m+1))
    q = next(k for k in range(1,m+1) if local[k])
    w = [None]*q
    for k in range(m+q):
        if (k >= m or local[k]) and w[k % q] is None:
            w[k % q] = k
    w = tuple(w); G = green_envelope(w)
    a,r = divmod(n,g)

    def one_chain(length):
        square = 2*length*(length-1)*G
        # Inv <= footrule <= sqrt(length*Q); integer Inv allows floor.
        energy = isqrt(square.numerator//square.denominator)
        capacity = length*(length-1)//2
        physical_holes = sum(length-k for k in range(1,length) if not local[k])
        genus = sum(not local[k] for k in range(1,length))
        # At any key, left inversion distances A and max(A)+right distances
        # are disjoint holes; hence incident inversion degree <= genus.
        degree = length*genus//2
        return min(energy,capacity,physical_holes,degree)

    W = r*one_chain(a+1)+(g-r)*one_chain(a)
    B = n-g
    return dict(gap=g,chain_modulus=q,local_apery=w,green=G,
                short_chain=a,long_chains=r,move_upper=W,
                comparison_upper=W+B,scans=B,total_upper=2*W+2*B,
                work=3*m+q+g)


def certify_schedule(n, word, *, max_size=1000000, max_work=30000000):
    word = tuple(word)
    if type(n) is not int or n < 1 or any(type(g) is not int or not 1 <= g < n for g in word):
        raise ValueError('positive size and legal gaps required')
    if n > max_size:
        return dict(status='UNKNOWN',word=None,total_upper=None,reason='size budget')
    held = (True,)+(False,)*(n-1); rows = []; work = n
    for g in word:
        work += n+4*((n+g-1)//g)+g
        if max_work is not None and work > max_work:
            return dict(status='UNKNOWN',word=None,total_upper=None,reason='word work budget')
        row = _chain_row(n,g,held); rows.append(row)
        held = _adjoin_flags(held,g)
    sorted_all = n == 1 or held[1]
    return dict(status='PROVED_ALL_INPUT_TOTAL' if sorted_all else 'PROVED_PREFIX_TOTAL',
                n=n,word=word,sorts_all_inputs=sorted_all,rows=tuple(rows),
                move_upper=sum(r['move_upper'] for r in rows),
                comparison_upper=sum(r['comparison_upper'] for r in rows),
                scans=sum(r['scans'] for r in rows),
                total_upper=sum(r['total_upper'] for r in rows),work=work,
                scope='same actual prefix, ALL original inputs, no acquisition omission')


def canonical_core(a):
    """Remove common LOW rows and then the remaining leading LOW prefix.

    A canonical beta-set has no LOW at position0. This O(q) calculation
    never expands heights. It quotients moment states, NOT marked rank fees.
    """
    a = tuple(a)
    if not a or any(type(v) is not int or v < 0 for v in a):
        raise ValueError('nonnegative chain counts required')
    common = min(a); a = tuple(v-common for v in a); q = len(a)
    d = next(r for r,v in enumerate(a) if v == 0)
    out = tuple(a[(r+d) % q]-(r+d)//q for r in range(q))
    assert out[0] == 0 and min(out) == 0
    return out


def core_phases(a):
    a = canonical_core(a); q = len(a)
    return tuple(tuple(a[(r-d) % q]+int(r<d) for r in range(q)) for d in range(q))


def exact_bad_core_cover(core_profiles,h, *, threshold=CORE_THRESHOLD,
                         max_subsets=1000000,max_work=30000000):
    """Exact integer cover of PROVIDED cores; ALL-entry completeness is separate.

    UNKNOWN has no support/size. This does not claim a fractional optimum.
    """
    from scratch_root_deterministic_rank_state_cooling import moment,held_profile
    profiles = tuple(set(map(tuple,core_profiles)))
    if type(h) is not int or h<3 or type(threshold) is not int or threshold<1:
        raise ValueError('temperature>=3 and positive threshold required')
    if not profiles or len({len(a) for a in profiles}) != 1:
        raise ValueError('nonempty family with one common modulus required')
    if any(canonical_core(a) != a for a in profiles):
        raise ValueError('canonical core profiles required')
    bad = tuple(a for a in profiles if moment(a)>threshold*h*h)
    if not bad:
        return dict(status='EXACT_PROVIDED_CORE_COVER',support=(),size=0,bad_cores=0,subsets=1)
    candidates = range(h | 1,2*h,2)
    work = len(candidates)*len(bad)*len(profiles[0])
    if max_work is not None and work>max_work:
        return dict(status='UNKNOWN',support=None,size=None,reason='cover incidence budget')
    hits = {g:sum((1<<j) for j,a in enumerate(bad) if not held_profile(a,(g,))) for g in candidates}
    target = (1<<len(bad))-1; union = 0
    for mask in hits.values():
        union |= mask
    if union != target:
        return dict(status='UNCOVERABLE_PROVIDED_BAD_CORES',support=None,size=None)
    count = 0
    for k in range(1,len(candidates)+1):
        for support in combinations(candidates,k):
            count += 1
            if max_subsets is not None and count>max_subsets:
                return dict(status='UNKNOWN',support=None,size=None,reason='integer-cover subset budget')
            union = 0
            for g in support:
                union |= hits[g]
            if union == target:
                return dict(status='EXACT_PROVIDED_CORE_COVER',support=tuple(reversed(support)),
                            size=k,bad_cores=len(bad),subsets=count,work=work)
    raise AssertionError('complete candidate union was checked')


def construct_core_cover_suffix(generators, *, threshold=CORE_THRESHOLD,
                                max_chains=16,max_states=20000,max_window=4096,
                                max_work=30000000,max_passes=100000):
    """Greedy BAD-CORE hitting, independent of the actual numeric input.

    Every within-stage order works; output is strictly descending. The
    uniform 2048*bitlength bound is production-only. Other thresholds are
    labelled finite calibration, and require explicit complete stage covers.
    """
    from scratch_root_anchored_rank_transfer import build_anchored_rank_transfer
    from scratch_root_deterministic_rank_state_cooling import moment,held_profile
    if type(threshold) is not int or threshold < 1:
        raise ValueError('positive threshold required')
    base = build_anchored_rank_transfer(generators,(),max_chains=max_chains,
            max_states=max_states,max_window=max_window,
            max_edge_work=max_work if max_work is not None else 10**100)
    if base['status'] != 'exact':
        return dict(status='UNKNOWN',word=None,reason=base['reason'])
    q = base['q']; c = max(base['apery'])-q+1
    cores = {canonical_core(a) for a in base['states']}
    assert q*len(cores) == len(base['states'])
    work = len(base['edges'])*base['frontierWindow']; stages = []; word = []

    def unknown(reason):
        return dict(status='UNKNOWN',word=None,reason=reason)

    if c <= 1:
        return dict(status='PROVED_DESCENDING_CORE_COVER',word=(),stages=(),
                    core_entropy=0,initial_cores=1,old_modulus=q,
                    worst_total_per_size_upper=0,threshold=threshold)
    h = max(3,(c+1)//2)
    while True:
        entry = len(cores); top = max(map(moment,cores)); target = threshold*h*h
        assert top <= 4*target
        bad = {a for a in cores if moment(a) > target}
        bad_count = len(bad); bits = bad_count.bit_length(); selected = []
        while bad:
            if len(selected) >= 2048*bits:
                return unknown('round budget; small-threshold calibration may fail')
            if max_passes is not None and len(word)+len(selected)+1 >= max_passes:
                return unknown('pass budget')
            best = None
            for g in range(h | 1,2*h,2):
                work += q*len(bad)
                if max_work is not None and work > max_work:
                    return unknown('joint held-order evaluation budget')
                hit = {a for a in bad if not held_profile(a,(g,))}
                if best is None or (-len(hit),g) < best[:2]:
                    best = (-len(hit),g,hit)
            _,g,hit = best
            if not hit:
                return unknown('full candidate band cannot cover remaining bad calibration cores')
            selected.append(g); bad.difference_update(hit)
        # Each new retained core was already in this full entry class.
        out = {a for a in cores if held_profile(a,selected)}
        assert out and max(map(moment,out)) <= target
        stage_word = tuple(sorted(selected,reverse=True))
        word.extend(stage_word)
        stages.append(dict(h=h,cores_before=entry,cores_after=len(out),bad_cores=bad_count,
                           bits=bits,round_bound=2048*bits,actual_rounds=len(selected),
                           entry_max_moment=top,final_max_moment=max(map(moment,out)),
                           selected_in_greedy_order=tuple(selected),stage_word=stage_word))
        cores = out
        if h == 3:
            break
        h = max(3,(h+1)//2)
    if max_passes is not None and len(word)+1 > max_passes:
        return unknown('final pass budget')
    word.append(1)
    assert all(a>b for a,b in zip(word,word[1:]))
    entropy = sum(s['bits'] for s in stages)
    high_root = isqrt(8*threshold)
    if high_root*high_root < 8*threshold:
        high_root += 1
    last_root = isqrt(18*threshold)
    if last_root*last_root < 18*threshold:
        last_root += 1
    bound = (4*high_root+2)*(len(word)-1)+4*last_root+2
    if threshold == CORE_THRESHOLD:
        assert bound <= (1 << 47)*(1+entropy)
    return dict(status='PROVED_DESCENDING_CORE_COVER' if threshold == CORE_THRESHOLD else
                'CALIBRATION_COMPLETE_CORE_COVER',word=tuple(word),stages=tuple(stages),
                core_entropy=entropy,initial_cores=len(base['states'])//q,old_modulus=q,
                threshold=threshold,worst_total_per_size_upper=bound,work=work,
                production_entropy_upper=(1 << 47)*(1+entropy) if threshold == CORE_THRESHOLD else None,
                scope='ALL retained inputs, all N after pruning gaps>=N; every within-stage order '
                      'works; retained-order acquisition must be paid separately')
