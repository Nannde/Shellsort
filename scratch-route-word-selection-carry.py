"""Common fixed-word selection using exact rank-row carry certificates.

New unregistered route; no writes/import-time execution. Frozen graph sources
are used read-only. All selection is offline over ONE word distribution.
"""
from fractions import Fraction as F
from math import lcm

from scratch_root_rank_block_cycle_envelope import graph_at_modulus
from scratch_root_anchored_rank_transfer import _edge_fee


def carry_geometry(graph):
    if graph.get('status') != 'exact':
        return dict(status='UNKNOWN', reason='common graph unavailable')
    q = graph['q']
    heights = tuple(sum(a) for a in graph['states'])
    carries = []
    for u, v, r, _ in graph['edges']:
        d = 1 + heights[u] - heights[v]
        if d not in (0, q):
            raise ValueError('graph is not a normalized rank-row graph')
        carries.append(d // q)
    if not any(carries):
        raise ValueError('rank-row graph has no carry edge')
    return dict(status='EXACT_CARRY_GEOMETRY', q=q, heights=heights,
                carry=tuple(carries), count=sum(carries),
                order=tuple(sorted(range(len(heights)), key=heights.__getitem__)))


def noncarry_potential(graph, fields, baseline=0):
    """Longest noncarry DAG paths, allowed to start at every vertex for free."""
    geo = carry_geometry(graph)
    if geo['status'] == 'UNKNOWN':
        return dict(status='UNKNOWN', potential=None, reason=geo['reason'])
    fields = tuple(F(v) for v in fields)
    if len(fields) != len(graph['edges']):
        raise ValueError('one exact field value per common edge required')
    b = F(baseline)
    out = [[] for _ in graph['states']]
    for j, (u, v, r, _) in enumerate(graph['edges']):
        if not geo['carry'][j]:
            out[u].append((v, fields[j] - b))
    h = [F(0)] * len(graph['states'])
    for u in geo['order']:
        for v, weight in out[u]:
            h[v] = max(h[v], h[u] + weight)
    residual = tuple(fields[j] - b + h[u] - h[v]
                     for j, (u, v, r, _) in enumerate(graph['edges']))
    assert all(residual[j] <= 0 for j, c in enumerate(geo['carry']) if not c)
    return dict(status='EXACT_NONCARRY_DAG_DUAL', baseline=b,
                potential=tuple(h), residual=residual,
                carry_residual=tuple(residual[j] for j, c in enumerate(geo['carry']) if c),
                geometry=geo)


def check_carry_certificate(graph, fields, potential, baseline, carry_ceiling):
    geo = carry_geometry(graph)
    if geo['status'] == 'UNKNOWN':
        return dict(status='UNKNOWN', density=None, reason=geo['reason'])
    fields = tuple(F(v) for v in fields)
    h = tuple(F(v) for v in potential)
    b, d = F(baseline), F(carry_ceiling)
    if len(fields) != len(graph['edges']) or len(h) != len(graph['states']):
        return dict(status='REJECTED', density=None, reason='certificate shape')
    for j, (u, v, r, _) in enumerate(graph['edges']):
        if fields[j] - b + h[u] - h[v] > geo['carry'][j] * d:
            return dict(status='REJECTED', density=None, reason='carry inequality')
    # Subtracting d*s/q turns the carry dual into an ordinary all-edge dual.
    ordinary = tuple(h[u] - d * geo['heights'][u] / geo['q'] for u in range(len(h)))
    density = b + d / geo['q']
    assert all(fields[j] <= density + ordinary[v] - ordinary[u]
               for j, (u, v, r, _) in enumerate(graph['edges']))
    return dict(status='PROVED_ALL_LENGTH_CARRY_DUAL', density=density,
                ordinary_potential=ordinary, carry_count=geo['count'], q=geo['q'],
                scope='one common fixed word; all-N rank-separated replica closure')


def ordinary_to_carry(graph, fields, ordinary_potential, density, baseline=0):
    """Lossless conversion; q-renewal is not an approximate cycle relaxation."""
    geo = carry_geometry(graph)
    if geo['status'] == 'UNKNOWN':
        return dict(status='UNKNOWN', density=None, reason=geo['reason'])
    H = tuple(F(v) for v in ordinary_potential)
    rho, b = F(density), F(baseline)
    if len(H) != len(graph['states']):
        raise ValueError('ordinary potential shape')
    h = tuple(H[u] + (rho-b) * geo['heights'][u] for u in range(len(H)))
    d = geo['q'] * (rho-b)
    check = check_carry_certificate(graph, fields, h, b, d)
    if check['status'] != 'PROVED_ALL_LENGTH_CARRY_DUAL':
        return check
    assert check['ordinary_potential'] == H and check['density'] == rho
    return dict(check, potential=h, carry_ceiling=d, baseline=b)


def _floor_log_exact(value, base):
    value, base = F(value), F(base)
    if value <= 0 or base <= 1:
        raise ValueError('positive mass and base>1 required')
    if value >= 1:
        lo, hi = 0, 1
        while base ** hi <= value:
            lo, hi = hi, 2 * hi
    else:
        lo, hi = -1, 0
        while base ** lo > value:
            hi, lo = lo, 2 * lo
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if base ** mid <= value:
            lo = mid
        else:
            hi = mid
    assert base ** lo <= value < base ** (lo + 1)
    return lo


def select_common_word(graph, candidates, *, baseline=0, base=2,
                       max_work=2000000, max_exponent=10000):
    """Exact conditional expectations of carry-risk over a finite word lottery.

    Each candidate: word, fields, probability, optional potential. Potentials
    may vary with the whole candidate word, never with the actual input.
    Candidate field must itself have the promised actual rank-edge semantics.
    Output verifies a complete ordinary all-edge dual independently of mass.
    """
    geo = carry_geometry(graph)
    unknown = lambda reason: dict(status='UNKNOWN', word=None, density=None, reason=reason)
    if geo['status'] == 'UNKNOWN':
        return unknown(geo['reason'])
    candidates = tuple(candidates)
    if not candidates:
        raise ValueError('nonempty finite common-word support required')
    if len(candidates) * len(graph['edges']) > max_work:
        return unknown('shared edge/candidate work budget')
    b, theta = F(baseline), F(base)
    if theta <= 1:
        raise ValueError('exact base greater than one required')
    records = []
    scale = 1
    for candidate in candidates:
        word = tuple(candidate['word'])
        if any(type(g) is not int or g < 1 for g in word):
            raise ValueError('positive actual gaps required')
        p = F(candidate['probability'])
        if p <= 0:
            raise ValueError('strictly positive support probabilities required')
        field = tuple(F(v) for v in candidate['fields'])
        if len(field) != len(graph['edges']):
            raise ValueError('common-edge field shape')
        if 'potential' in candidate:
            h = tuple(F(v) for v in candidate['potential'])
            if len(h) != len(graph['states']):
                raise ValueError('potential shape')
            residual = tuple(field[j] - b + h[u] - h[v]
                             for j, (u, v, r, _) in enumerate(graph['edges']))
            if any(residual[j] > 0 for j, c in enumerate(geo['carry']) if not c):
                raise ValueError('candidate fails its noncarry DAG inequalities')
        else:
            cert = noncarry_potential(graph, field, b)
            h, residual = cert['potential'], cert['residual']
        cr = tuple(residual[j] for j, c in enumerate(geo['carry']) if c)
        for v in cr:
            scale = lcm(scale, v.denominator)
        records.append(dict(word=word, probability=p, fields=field,
                            potential=h, carry_residual=cr))
    probability = sum((r['probability'] for r in records), F(0))
    if probability != 1:
        raise ValueError('support probabilities must sum to one')
    if any(abs(v * scale) > max_exponent for r in records for v in r['carry_residual']):
        return unknown('exact carry exponent budget')
    for r in records:
        r['mass'] = sum((theta ** int(v * scale) for v in r['carry_residual']), F(0))
    expectation = sum((r['probability'] * r['mass'] for r in records), F(0))
    active = list(range(len(records)))
    trace = []
    prefix = ()
    current = expectation
    while len(active) > 1:
        groups = {}
        for i in active:
            word = records[i]['word']
            token = word[len(prefix)] if len(word) > len(prefix) else None
            groups.setdefault(token, []).append(i)
        options = []
        for token, group in groups.items():
            weight = sum((records[i]['probability'] for i in group), F(0))
            mass = sum((records[i]['probability'] * records[i]['mass'] for i in group), F(0)) / weight
            options.append((mass, -1 if token is None else token, token, group))
        next_mass, _, token, group = min(options)
        assert next_mass <= current
        trace.append(dict(prefix=prefix, token=token, conditional_mass=next_mass,
                          support_count=len(group)))
        active, current = group, next_mass
        if token is None:
            # Same word can have multiple prechosen certificates. Select ONE.
            active = [min(active, key=lambda i: records[i]['mass'])]
            break
        prefix += (token,)
    selected = records[active[0]]
    assert selected['mass'] <= expectation
    expected_ceiling = F(_floor_log_exact(expectation, theta), scale)
    ceiling = F(_floor_log_exact(selected['mass'], theta), scale)
    cert = check_carry_certificate(graph, selected['fields'], selected['potential'], b, ceiling)
    assert cert['status'] == 'PROVED_ALL_LENGTH_CARRY_DUAL'
    return dict(status='EXACT_COMMON_FIXED_WORD_SELECTED', word=selected['word'],
                density=cert['density'], potential=selected['potential'],
                ordinary_potential=cert['ordinary_potential'], fields=selected['fields'],
                baseline=b, carry_ceiling=ceiling, carry_count=geo['count'], q=geo['q'],
                expected_carry_ceiling=expected_ceiling,
                expected_density=b + expected_ceiling / geo['q'],
                scale=scale, base=theta, expected_mass=expectation,
                selected_mass=selected['mass'], trace=tuple(trace),
                scope='offline common-word conditional expectations, never random INPUT')


def shellsort_candidates(graph, words, *, probabilities=None, move_multiplier=1,
                         scan_multiplier=0, target_n=None):
    """Fields a*W_edge+b*B_word(N)/N, or a*W_edge+b*|word| for ALL N.

    For cost alpha W+beta C+gamma B use a=alpha+beta,
    b=beta+gamma. Full sorting is supplied by each word containing gap 1.
    An actual earlier prefix remains a separate paid same-input term.
    """
    words = tuple(tuple(w) for w in words)
    if not words:
        raise ValueError('nonempty words required')
    a, b = F(move_multiplier), F(scan_multiplier)
    if a < 0 or b < 0:
        raise ValueError('nonnegative cost multipliers required')
    if target_n is not None and (type(target_n) is not int or target_n < 1):
        raise ValueError('positive target length required')
    ps = tuple(F(p) for p in probabilities) if probabilities is not None else (F(1, len(words)),) * len(words)
    if len(ps) != len(words):
        raise ValueError('probability/word count')
    out = []
    for word, p in zip(words, ps):
        if any(type(g) is not int or g < 1 for g in word):
            raise ValueError('positive actual gaps required')
        scan = F(sum(max(0, target_n-g) for g in word), target_n) if target_n is not None else F(len(word))
        fields = tuple(a * _edge_fee(graph['states'][u], r, word)[0] + b * scan
                       for u, v, r, _ in graph['edges'])
        out.append(dict(word=word, probability=p, fields=fields))
    return tuple(out)
