"""Finite original-input certificates -> complete all-N grid words.

Unregistered route. No import-time work/writes. Source finite bounds must be
ALL ordinary inputs; samples are never accepted as exact certificates.
"""
from fractions import Fraction as F
from itertools import permutations
from math import factorial, isqrt


def insertion(x, word):
    a = list(x)
    W = C = 0
    for g in word:
        for i in range(g, len(a)):
            key, j = a[i], i
            while j >= g:
                C += 1
                if a[j-g] < key:
                    break
                a[j] = a[j-g]
                j -= g
                W += 1
            a[j] = key
    return tuple(a), W, C, sum(max(0,len(a)-g) for g in word)


def coefficients(values):
    if len(values) != 3:
        raise ValueError('weights=(moves,comparisons,scans) required')
    a,b,c = (F(v) for v in values)
    if min(a,b,c) < 0 or a+b+c == 0:
        raise ValueError('nonnegative nonzero objective required')
    return a,b,c


def finite_original_certificate(n, word, *, weights=(0,1,0), max_inputs=100000):
    word = tuple(word)
    a,b,c = coefficients(weights)
    if type(n) is not int or n < 2 or any(type(g) is not int or not 1<=g<n for g in word):
        raise ValueError('legal original finite word required')
    if 1 not in word:
        raise ValueError('full sorter must contain gap 1')
    if factorial(n) > max_inputs:
        return dict(status='UNKNOWN', bound=None, witness=None, reason='ALL-input finite certificate budget')
    best = F(-1)
    witness = None
    for x in permutations(range(n)):
        y,W,C,B = insertion(x,word)
        assert y == tuple(range(n))
        value = a*W+b*C+c*B
        if value > best:
            best,witness = value,x
    return dict(status='EXACT_ALL_ORIGINAL_INPUTS', n=n, word=word,
                weights=(a,b,c), bound=best, witness=witness, input_count=factorial(n))


def finite_original_optimum(n, *, weights=(0,1,0), max_histories=2000000):
    """Exact ALL-word, ALL-original-input minimax, or UNKNOWN before search.

    Repeat passes are inert and everything after the first 1 is inert.
    Therefore ordered subsets of 2,...,n-1 followed by 1 are complete.
    """
    coefficients(weights)
    if type(n) is not int or n<2:
        raise ValueError('original optimum uses n>=2')
    p = factorial(n-2)
    word_count = sum(p//factorial(n-2-k) for k in range(n-1))
    work = word_count*factorial(n)
    if work>max_histories:
        return dict(status='UNKNOWN', bound=None, word=None, reason='exact ALL-word/input optimization budget')
    best = None
    for k in range(n-1):
        for prefix in permutations(range(2,n),k):
            source = finite_original_certificate(n,prefix+(1,),weights=weights,max_inputs=factorial(n))
            if best is None or (source['bound'],source['word'])<(best['bound'],best['word']):
                best=source
    return dict(best, status='EXACT_ALL_ORIGINAL_INPUTS', optimal_over_all_words=True,
                complete_word_count=word_count, original_histories=work)


def canonical_restriction(word, q):
    word = tuple(word)
    if type(q) is not int or q < 2 or not word or 1 not in word:
        raise ValueError('q>=2 and a full finite word required')
    if any(type(g) is not int or g<1 for g in word):
        raise ValueError('positive actual gaps required')
    cap = max(word)
    generators = [q,q+1]
    kept = []
    for g in word:
        flags = [True]+[False]*cap
        for k in range(1,cap+1):
            flags[k] = any(h<=k and flags[k-h] for h in generators)
        if flags[g]:
            continue
        kept.append(g)
        generators.append(g)
        if g == 1:
            break
    assert kept and kept[-1] == 1 and len(kept) == len(set(kept))
    return tuple(kept)


def transfer_certificate(source, q=None):
    """Transfer an EXACT_ALL_ORIGINAL_INPUTS or analytic all-input certificate.

    An analytic source must explicitly use status PROVED_ALL_ORIGINAL_INPUTS.
    This tool checks arithmetic/shape, not an external proof's truth.
    """
    if source.get('status') not in ('EXACT_ALL_ORIGINAL_INPUTS','PROVED_ALL_ORIGINAL_INPUTS'):
        return dict(status='UNKNOWN', macro=None, price=None, reason='no ALL-original-input bound')
    n = source['n']
    word = tuple(source['word'])
    a,b,c = coefficients(source['weights'])
    bound = F(source['bound'])
    if type(n) is not int or n<2 or bound<0 or any(type(g) is not int or not 1<=g<n for g in word) or 1 not in word:
        raise ValueError('invalid original-input certificate')
    q = isqrt(isqrt(n)) if q is None else q
    if type(q) is not int or q<2:
        raise ValueError('retained q>=2 required (automatic q requires n>=16)')
    U = canonical_restriction(word,q)
    A = q*(q-1)*(q*q-1)//6
    error = (a+3*b+c)*A
    price = (bound+error)/n
    return dict(status='PROVED_TRANSFER_OF_ALL_INPUT_CERTIFICATE', n=n, q=q,
                generators=(q,q+1), macro=U, weights=(a,b,c), source_bound=bound,
                hole_first_moment=A, boundary_error=error, price=price,
                scope='price upper for this reduced macro on ALL lengths of Fix(q,q+1); no free original prefix')


def grid_nodes(n, q, *, max_nodes=1000000):
    if type(n) is not int or n<1 or type(q) is not int or q<2:
        raise ValueError('positive physical length and q>=2 required')
    nodes = []
    pa = 1
    while pa<n:
        value = pa
        while value<n:
            if len(nodes) >= max_nodes:
                return dict(status='UNKNOWN', nodes=None, reason='grid node budget')
            nodes.append(value)
            value *= q+1
        pa *= q
    assert len(nodes) == len(set(nodes))
    return dict(status='EXACT_GRID', nodes=tuple(sorted(nodes,reverse=True)))


def all_n_word(n, certificate, *, max_nodes=1000000, max_passes=1000000):
    if certificate.get('status') != 'PROVED_TRANSFER_OF_ALL_INPUT_CERTIFICATE':
        return dict(status='UNKNOWN', word=None, bound=None, reason='macro transfer unavailable')
    if type(n) is not int or n<1:
        raise ValueError('positive physical length required')
    q,U = certificate['q'], certificate['macro']
    nodes = grid_nodes(n,q,max_nodes=max_nodes)
    if nodes['status'] == 'UNKNOWN':
        return dict(status='UNKNOWN', word=None, bound=None, reason=nodes['reason'])
    word = []
    blocks = []
    for H in nodes['nodes']:
        block = tuple(H*g for g in U if H*g<n)
        if len(word)+len(block)>max_passes:
            return dict(status='UNKNOWN', word=None, bound=None, reason='actual pass budget')
        word.extend(block)
        blocks.append((H,block))
    assert len(word) == len(set(word))
    assert n==1 or word[-1]==1
    return dict(status='PROVED_ALL_ORIGINAL_INPUTS_GRID_WORD', n=n, q=q, macro=U,
                word=tuple(word), blocks=tuple(blocks), node_count=len(nodes['nodes']),
                weights=certificate['weights'], price=certificate['price'],
                bound=F(n)*len(nodes['nodes'])*certificate['price'],
                actual_scans=sum(n-g for g in word),
                scope='complete original array; ALL parents actually acquired or vacuous; no conditional entrance assumed')


def select_amplified_source(n, certificates, *, max_nodes=1000000,max_passes=1000000):
    """Choose using exact rational proved bounds, never using a target input."""
    certificates = tuple(certificates)
    if not certificates:
        raise ValueError('nonempty proven transfer certificates required')
    best = None
    for cert in certificates:
        output = all_n_word(n,cert,max_nodes=max_nodes,max_passes=max_passes)
        if output['status']=='UNKNOWN':
            return output
        if best is None or (output['bound'],output['word'])<(best['bound'],best['word']):
            best=output
    return dict(best, source_candidates=len(certificates),
                selection_scope='one fixed word selected using only N and finite original certificates')


def regularity_arithmetic(n, *, weights=(0,1,0)):
    a,b,c = coefficients(weights)
    if type(n) is not int or n<16:
        raise ValueError('quartic regularity uses n>=16')
    q = isqrt(isqrt(n))
    A = q*(q-1)*(q*q-1)//6
    assert q**4<=n<(q+1)**4 and 6*A<=n
    return dict(n=n,q=q,A=A,normalized_boundary=F((a+3*b+c)*A,n),
                quartic_lower=q**4,quartic_upper=(q+1)**4)
