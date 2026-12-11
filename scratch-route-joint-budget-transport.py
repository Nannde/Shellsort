"""Shared signed lifetime budgets for divisor-tail energy transport.

Independent scratch route. No frozen source/audit is written or imported.
The Bellman value is exact for the stated abstract downward-transport class;
on ordinary Shellsort it is a proved upper, not an exact worst-case oracle.
"""
from fractions import Fraction as F


def _rational(x):
    if type(x) is not int and not isinstance(x, F):
        raise ValueError('exact integer/rational required')
    return F(x)


def lifetime_dual(word, levels, checkpoint_weights=None, move_weights=None):
    """Time/level Bellman dual, with real preservation at v2(g).

    `levels` is the number J of atoms at d=1,2,...,2**(J-1).
    At a pass with r=min(J,v2(g)), atoms j<r are fixed; higher
    mass may move from j to any i in [r,j], or die. Death pays
    alpha/(2g). Checkpoint weights may have either sign.
    """
    word = tuple(word)
    if type(levels) is not int or levels < 1:
        raise ValueError('positive number of atom levels required')
    if any(type(g) is not int or g < 1 for g in word):
        raise ValueError('positive integer actual gaps required')
    T = len(word)
    if checkpoint_weights is None:
        lam = tuple((F(0),) * levels for _ in range(T+1))
    else:
        lam = tuple(tuple(map(_rational, row)) for row in checkpoint_weights)
        if len(lam) != T+1 or any(len(row) != levels for row in lam):
            raise ValueError('one signed weight per checkpoint and atom required')
    alpha = ((F(1),) * T if move_weights is None
             else tuple(map(_rational, move_weights)))
    if len(alpha) != T or any(a < 0 for a in alpha):
        raise ValueError('one nonnegative actual move weight per pass required')
    V = [None] * (T+1)
    choices = [None] * T
    V[T] = lam[T]
    for t in range(T-1, -1, -1):
        g = word[t]
        r = min(levels, (g & -g).bit_length()-1)
        values, selected = [], []
        for j in range(levels):
            if j < r:
                value, dest = V[t+1][j], j
            else:
                value, dest = alpha[t]/(2*g), None
                for i in range(r, j+1):
                    if V[t+1][i] > value:
                        value, dest = V[t+1][i], i
            values.append(lam[t][j] + value)
            selected.append(dest)
        V[t], choices[t] = tuple(values), tuple(selected)
    return dict(status='PROVED_SIGNED_LIFETIME_DUAL', word=word,
                levels=levels, checkpoint_weights=lam, move_weights=alpha,
                value=tuple(V), choices=tuple(choices),
                scope='exact abstract downward-energy transport support; '
                      'upper on ordinary actual histories, not ordinary exact attainment')


def abstract_attainer(initial, dual):
    """A maximizing abstract mass history, not an ordinary input claim."""
    initial = tuple(map(_rational, initial))
    J, word = dual['levels'], dual['word']
    if len(initial) != J or any(a < 0 for a in initial):
        raise ValueError('matching nonnegative initial atoms required')
    current = list(initial)
    rows = [tuple(current)]
    deaths = []
    for t, g in enumerate(word):
        nxt = [F(0)] * J
        death = F(0)
        for j, mass in enumerate(current):
            dest = dual['choices'][t][j]
            if dest is None:
                death += mass
            else:
                nxt[dest] += mass
        current = nxt
        rows.append(tuple(current))
        deaths.append(death)
    reward = sum((dual['checkpoint_weights'][t][j] * rows[t][j]
                  for t in range(len(rows)) for j in range(J)), F(0))
    reward += sum((a*d/(2*g) for a,d,g in
                   zip(dual['move_weights'], deaths, word)), F(0))
    bound = sum((a*v for a,v in zip(initial, dual['value'][0])), F(0))
    assert reward == bound
    return dict(atoms=tuple(rows), deaths=tuple(deaths), objective=reward,
                scope='abstract transport only; no ordinary-input attainer asserted')


def ordinary_atoms(x):
    """Exact §499 atoms via direct finite residue charges, including sentinels."""
    x = tuple(x)
    n = len(x)
    if n < 1 or sorted(x) != list(range(n)):
        raise ValueError('positive ordinary rank permutation required')
    M = 1 << max(1, (n-1).bit_length())
    v = tuple(x[i]-i for i in range(n)) + (0,)*(M-n)
    U = []
    for j in range(M.bit_length()):
        d = 1 << j
        U.append(F(d, M)*sum(sum(v[r::d])**2 for r in range(d)))
    A = tuple(U[j+1]-U[j] for j in range(len(U)-1))
    assert all(a >= 0 for a in A) and sum(A) == sum(a*a for a in v)
    return A


def literal_pass(x, g):
    x = list(x)
    W = C = B = 0
    for i in range(g, len(x)):
        B += 1
        key, j = x[i], i
        while j >= g:
            C += 1
            if x[j-g] < key:
                break
            x[j] = x[j-g]
            j -= g
            W += 1
        x[j] = key
    return tuple(x), W, C, B


def ordinary_history(x, word, checkpoint_weights=None, move_weights=None):
    word = tuple(word)
    if any(type(g) is not int or not 1 <= g < len(x) for g in word):
        raise ValueError('actual gaps must be legal on original input')
    rows = [ordinary_atoms(x)]
    cur = tuple(x)
    moves = []
    total_C = total_B = 0
    for g in word:
        old = rows[-1]
        cur, W, C, B = literal_pass(cur, g)
        new = ordinary_atoms(cur)
        J = len(old)
        r = min(J, (g & -g).bit_length()-1)
        assert old[:r] == new[:r]
        assert all(sum(new[j:]) <= sum(old[j:]) for j in range(J))
        assert 2*g*W <= sum(old)-sum(new)
        rows.append(new)
        moves.append(W)
        total_C += C
        total_B += B
    dual = lifetime_dual(word, len(rows[0]), checkpoint_weights, move_weights)
    objective = sum((dual['checkpoint_weights'][t][j] * rows[t][j]
                     for t in range(len(rows)) for j in range(len(rows[0]))), F(0))
    objective += sum((a*W for a,W in zip(dual['move_weights'], moves)), F(0))
    bound = sum((a*v for a,v in zip(rows[0], dual['value'][0])), F(0))
    assert objective <= bound
    return dict(output=cur, atoms=tuple(rows), moves=tuple(moves),
                comparisons=total_C, scans=total_B, objective=objective,
                bound=bound, dual=dual)


def gradient_switch_bound(initial, prices):
    """Spatial-gradient bank for arbitrarily many temporal price switches.

    Prices are nonnegative. This is a bound for endpoint-free repricing
    plus initial/terminal cancellation along any downward/death transport.
    It bounds all charged drop work by one initial spatial-gradient fund.
    """
    initial = tuple(map(_rational, initial))
    p = tuple(tuple(map(_rational, row)) for row in prices)
    J = len(initial)
    if not p or any(len(row) != J for row in p) or any(v < 0 for row in p for v in row):
        raise ValueError('nonnegative matching time/level prices required')
    b = [max(row[0] for row in p)]
    for j in range(1, J):
        b.append(max(F(0), max(row[j]-row[j-1] for row in p)))
    weights = tuple(sum(b[:j+1]) for j in range(J))
    return dict(increments=tuple(b), weights=weights,
                bound=sum((a*w for a,w in zip(initial, weights)), F(0)),
                scope='one initial bank, independent of the number of time switches; '
                      'requires downward/death energy transport, not local-rank reserve monotonicity')
