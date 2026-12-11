"""Deterministic simultaneous rank-state cooling, with paid ALL-entry bounds.

Production uses the absolute constant A=2^64 proved from 518. A different
positive A is explicitly CALIBRATION_ONLY: a finite returned certificate
still checks its actual stage bounds, but has no production round theorem.
No file writes. Offline limits return UNKNOWN without a partial word.
"""
from collections import Counter
from math import gcd, isqrt
from scratch_root_anchored_rank_transfer import build_anchored_rank_transfer

AMPLITUDE = 1 << 64


def moment(a):
    q = len(a); tau = sum(a)
    return sum(r*c+q*c*(c-1)//2 for r,c in enumerate(a))-tau*(tau-1)//2


def held_profile(a, gaps):
    q = len(a)
    return all(a[(r+g) % q] <= a[r]+(r+g)//q for r in range(q) for g in gaps)


def binary_retraction(a, g, work_limit=1000000):
    """Exact q-prefix -> g-prefix -> q-count map, O(qg/gcd), no height loop."""
    a = tuple(a); q = len(a)
    if not q or any(not isinstance(v, int) or v < 0 for v in a) or not isinstance(g, int) or g < 1:
        raise ValueError('nonnegative integer prefix counts and positive gap required')
    e = gcd(q,g)
    if work_limit is not None and 2*q*g//e > work_limit:
        return dict(status='UNKNOWN', state=None, reason='arithmetic retraction work budget')
    counts = [0]*g
    period = g//e
    for r, length in enumerate(a):
        for j in range(min(length, period)):
            counts[(r+q*j) % g] += (length-1-j)//period+1
    out = [0]*q
    period = q//e
    for s, length in enumerate(counts):
        for j in range(min(length, period)):
            out[(s+g*j) % q] += (length-1-j)//period+1
    # q-order is preserved by the complete pass, so these q counts specify
    # its actual LOW ideal. The two independently calculated moments agree.
    tau = sum(a)
    post = sum(s*c+g*c*(c-1)//2 for s,c in enumerate(counts))-tau*(tau-1)//2
    assert sum(out) == tau and moment(out) == post
    common = min(out); state = tuple(v-common for v in out)
    assert moment(state) == post <= moment(a)
    return dict(status='EXACT_RETRACTION', state=state, common_offset=common,
                moment=post, gap_counts=tuple(counts), work=2*q*g//e)


def stage_parameters(state_count):
    if not isinstance(state_count, int) or state_count < 1:
        raise ValueError('nonempty state family required')
    power = (2*state_count-1).bit_length()
    assert state_count <= 1 << (power-1)
    return dict(power=power, rounds=8192*power,
                amplitude=AMPLITUDE, threshold_scale=1 << 61)


def construct_entropy_suffix(generators, *, amplitude=AMPLITUDE, max_chains=16,
                             max_states=20000, max_window=4096,
                             max_work=30000000, max_passes=100000):
    if not isinstance(amplitude, int) or amplitude < 1:
        raise ValueError('positive integer amplitude required')
    geometry_work = max_work if max_work is not None else max_states*max_chains*max_window+1
    base = build_anchored_rank_transfer(generators, (), max_chains=max_chains,
                                        max_states=max_states, max_window=max_window,
                                        max_edge_work=geometry_work)
    if base['status'] != 'exact':
        return dict(status='UNKNOWN', word=None, reason=base['reason'])
    q = base['q']; c = max(base['apery'])-q+1
    states = set(base['states']); held = set(base['generators'])
    word = []; records = []; work = 0

    def unknown(reason):
        return dict(status='UNKNOWN', word=None, reason=reason,
                    explored_work=work, completed_stages=len(records))

    if c <= 1:
        return dict(status='PROVED_DETERMINISTIC_ENTROPY_SUFFIX', word=(), stages=(),
                    initial_states=len(states), final_states=len(states), old_modulus=q,
                    pre_final_states=len(states), conductor=c, entropy_sum=0,
                    full_entropy_sum=0, worst_total_per_size_upper=0,
                    production_entropy_upper=0, amplitude=amplitude,
                    held_generators=tuple(sorted(held)), work=0)
    h = max(3, (c+1)//2)
    while True:
        count = len(states); p = stage_parameters(count); power = p['power']
        weights = Counter({a:1 for a in states})
        first_max = max(map(moment, states)); threshold = amplitude*h*h
        assert first_max <= 4*threshold
        rounds = 0; stageword = []; potential_before = sum(moment(a)**power for a in weights)
        while max(map(moment, weights)) > threshold:
            if rounds >= p['rounds']:
                return unknown('round limit; calibration has no production convergence guarantee')
            if max_passes is not None and len(word)+1 >= max_passes:
                return unknown('pass budget')
            best = None; best_map = None
            for g in range(h | 1, 2*h, 2):
                images = {}; value = 0
                for a, weight in weights.items():
                    cost = 2*q*g//gcd(q,g)
                    if max_work is not None and work+cost > max_work:
                        return unknown('joint candidate evaluation budget')
                    result = binary_retraction(a, g, None)
                    work += cost
                    images[a] = result['state']
                    value += weight*result['moment']**power
                if best is None or (value,g) < best:
                    best = (value,g); best_map = images
            value, g = best
            new_weights = Counter()
            for a, weight in weights.items():
                new_weights[best_map[a]] += weight
            # Exact image = induced stronger old-modulus graph, including all
            # background states. Do not change old q after a smaller gap.
            target = {a for a in weights if held_profile(a, (g,))}
            assert set(new_weights) == target
            assert all(held_profile(a, held | {g}) for a in new_weights)
            weights = new_weights; held.add(g);word.append(g);stageword.append(g);rounds += 1
        states = set(weights)
        last_max = max(map(moment, states))
        assert last_max <= threshold
        records.append(dict(h=h, states_before=count, states_after=len(states),
                            power=power, round_bound=p['rounds'], actual_rounds=rounds,
                            initial_max_moment=first_max, final_max_moment=last_max,
                            initial_potential=potential_before,
                            final_potential=sum(w*moment(a)**power for a,w in weights.items()),
                            stage_word=tuple(stageword)))
        if h == 3:
            break
        h = max(3, (h+1)//2)
    if max_passes is not None and len(word)+1 > max_passes:
        return unknown('final pass budget')
    word.append(1)
    full_entropy = sum(r['power'] for r in records)
    entropy = sum(r['power'] for r in records if r['actual_rounds'])
    # This finite returned certificate is valid even in calibration: all
    # stage maxima and actual pass counts were explicitly checked. Production
    # additionally has the proved 8192*entropy count bound.
    root = isqrt(8*amplitude)
    if root*root < 8*amplitude:
        root += 1
    high_per_size = 4*root+2
    final_root = isqrt(18*amplitude)
    if final_root*final_root < 18*amplitude:
        final_root += 1
    per_size = high_per_size*(len(word)-1)+4*final_root+2
    if amplitude == AMPLITUDE:
        assert len(word) <= 1+8192*entropy
        assert per_size <= (1 << 50)*(1+entropy)
    held.add(1)
    return dict(status='PROVED_DETERMINISTIC_ENTROPY_SUFFIX' if amplitude == AMPLITUDE else 'CALIBRATION_STAGE_CERTIFICATE',
                word=tuple(word), stages=tuple(records), initial_states=len(base['states']),
                pre_final_states=len(states), final_states=q, old_modulus=q, conductor=c,
                entropy_sum=entropy, full_entropy_sum=full_entropy,
                worst_total_per_size_upper=per_size, amplitude=amplitude,
                production_entropy_upper=(1 << 50)*(1+entropy) if amplitude == AMPLITUDE else None,
                held_generators=tuple(sorted(held)), work=work,
                scope='ALL retained-sorted inputs, all finite N after deleting gaps>=N; '
                      'initial retained-order acquisition is NOT included')
