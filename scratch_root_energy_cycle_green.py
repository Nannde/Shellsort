"""Rank-energy cycle prices with an Apéry Green certificate.

For a fixed cofinite retained semigroup this is an exact finite oracle.
It does not make the retained entry free, and UNKNOWN never carries a
partial numerical value.  The weighted graph is the actual q-rank path
graph; vertex weights are binary moments at the newly revealed cut.
"""
from fractions import Fraction
from scratch_root_anchored_rank_transfer import (
    build_anchored_rank_transfer, certify_cycle_price,
)
from scratch_root_deterministic_rank_state_cooling import moment
from scratch_root_apery_core_green_budget import green_envelope


def compatible_energy_ceiling(w):
    """For a genuine cofinite Apéry vector: Q(x) <= n*ceiling.

    A rank-edge compatibility argument subtracts the semigroup genus from
    twice the single-rank Green envelope.  Same q throughout a history.
    """
    q = len(w); green = green_envelope(w)
    genus = Fraction(sum(w),q)-Fraction(q-1,2)
    assert genus.denominator == 1 and genus >= 0
    ceiling = 2*green-genus
    assert ceiling >= 0
    return dict(green=green,genus=int(genus),ceiling=ceiling)


def legal_rank_edge_slack(a,r,w):
    """E-M(before)-M(after) as a sum of nonnegative products.

    This is an adjacent-rank assertion, not an arbitrary pair of ideals.
    The two moments can use unnormalized counts because of invariance.
    """
    q = len(w); a = tuple(a)
    if len(a)!=q or not 0<=r<q or any(type(v) is not int or v<0 for v in a):
        raise ValueError('nonnegative q counts and one next rank residue required')
    b = tuple(s+q*v for s,v in enumerate(a))
    post = tuple(v+int(s==r) for s,v in enumerate(a))
    bp = tuple(s+q*v for s,v in enumerate(post))
    untouched = Fraction(0); incident = Fraction(0)
    for s in range(q):
        for t in range(q):
            d = (t-s)%q; U = w[d]; V = w[-d%q]
            x = b[t]-b[s]; y = bp[t]-bp[s]
            if min(U-x,V+x,U-y,V+y)<0:
                raise ValueError('rank edge does not hold the retained orders')
            if s!=r and t!=r:
                untouched += Fraction((U-x)*(V+x)+(U-y)*(V+y),4*q*q)
    for s in range(q):
        if s==r: continue
        d = (r-s)%q; U = w[d]; V = w[-d%q]; x = b[r]-b[s]
        # Legal insertion at r sharpens x <= U-q.  These are precisely
        # the two nonnegative residual factors after the genus baseline.
        assert U-q-x>=0 and x+V>=0
        incident += Fraction((x+V)*(U-q-x),q*q)
    info = compatible_energy_ceiling(w)
    edge_sum = moment(a)+moment(post)
    slack = info['ceiling']-edge_sum
    assert slack == untouched+incident >= 0
    return dict(status='EXACT_COMPATIBLE_EDGE_SLACK',before_moment=moment(a),
                after_moment=moment(post),slack=slack,incident=incident,
                untouched=untouched,**info)


def actual_rank_energy_ledger(x,w):
    """Full same-input ledger Q = n*E - sum of legal rank-edge slacks."""
    x = tuple(x); n = len(x); q = len(w)
    if tuple(sorted(x)) != tuple(range(n)):
        raise ValueError('ordinary distinct rank permutation required')
    positions = [0]*n
    for i,v in enumerate(x): positions[v] = i
    counts = [0]*q; slacks = []; moments = [0]
    for p in positions:
        # Prefix q chains must be filled without skips on each actual rank.
        r = p%q
        assert p == r+q*counts[r]
        edge = legal_rank_edge_slack(counts,r,w)
        slacks.append(edge['slack']); counts[r] += 1
        moments.append(moment(counts))
    Q = sum((i-v)**2 for i,v in enumerate(x)); E = compatible_energy_ceiling(w)['ceiling']
    assert moments[-1] == 0 and 2*sum(moments) == Q
    Z = sum(slacks,Fraction(0))
    assert Q+Z == n*E
    return dict(status='EXACT_ACTUAL_RANK_LEDGER',Q=Q,ceiling=E,
                total_slack=Z,edge_slacks=tuple(slacks),moments=tuple(moments))


def actual_word_abel_ledger(x,generators,word, *, max_modulus=1000,max_work=10000000):
    """Exact Green/compatible-rank/excess ledger for one complete actual word.

    Any order/repeats.  The prefix maximum of 1/g pays reordering; its
    overpayment is explicitly refunded. No prefix acquisition is omitted:
    the entry must already hold the provided generators, or raises ValueError.
    """
    from scratch_root_apery_core_green_budget import apery_history
    from scratch_root_uniform_annealed_word_constructor import ordinary_word
    x = tuple(x); word=tuple(word);n=len(x)
    if not n or tuple(sorted(x))!=tuple(range(n)):
        raise ValueError('nonempty ordinary rank permutation required')
    if any(type(g) is not int or not 1<=g<n for g in word):
        raise ValueError('legal positive gaps required')
    if not all(x[i]<x[i+g] for g in generators for i in range(n-g)):
        raise ValueError('retained entry constraints are not held')
    hist=apery_history(generators,word,max_modulus=max_modulus,max_work=max_work)
    if hist['status']!='EXACT_APERY_HISTORY':
        return dict(status='UNKNOWN',value=None,reason=hist['reason'])
    if not word:
        return dict(status='EXACT_WORD_ABEL_LEDGER',moves=0,comparisons=0,scans=0,
                    reconstructed_moves=Fraction(0),output=x)
    states=[x]; costs=[]; Q=[sum((i-v)**2 for i,v in enumerate(x))]
    E=[compatible_energy_ceiling(row['apery'])['ceiling'] for row in hist['history']]
    Z=[n*E[0]-Q[0]]; excess=[]
    assert Z[0]>=0
    for j,g in enumerate(word):
        out,W,C,B=ordinary_word(states[-1],(g,));states.append(out);costs.append((W,C,B))
        Q.append(sum((i-v)**2 for i,v in enumerate(out)));Z.append(n*E[j+1]-Q[-1])
        assert Z[-1]>=0 and E[j+1]<=E[j]
        refund=sum(max(0,states[-2][i]-states[-2][k]-1)
                   for i in range(n) for k in range(i+g,n,g))
        assert Fraction(Q[j]-Q[j+1],2*g)-refund==W
        excess.append(refund)
    prices=[];price=Fraction(0)
    for g in word:
        price=max(price,Fraction(1,g));prices.append(price)
    structural=Fraction(n,2)*sum(p*(a-b) for p,a,b in zip(prices,E,E[1:]))
    initial=prices[0]*Z[0]/2
    terminal=prices[-1]*Z[-1]/2
    releases=sum((prices[j]-prices[j-1])*Z[j]/2 for j in range(1,len(word)))
    reorder=sum((prices[j]-Fraction(1,g))*(Q[j]-Q[j+1])/2 for j,g in enumerate(word))
    actual=sum(c[0] for c in costs)
    exact=structural+terminal-initial-releases-reorder-sum(excess)
    assert exact==actual
    return dict(status='EXACT_WORD_ABEL_LEDGER',moves=actual,comparisons=sum(c[1] for c in costs),
                scans=sum(c[2] for c in costs),output=states[-1],reconstructed_moves=exact,
                structural_purchase=structural,initial_slack_refund=initial,
                terminal_slack=terminal,price_release_refund=releases,
                reordering_refund=reorder,rank_excess_refund=sum(excess),
                ceilings=tuple(E),slacks=tuple(Z),energies=tuple(Q))


def energy_graph(generators, *, max_chains=16, max_states=1000,
                 max_window=4096, max_edge_work=3000000):
    base = build_anchored_rank_transfer(generators, (),
        max_chains=max_chains, max_states=max_states,
        max_window=max_window, max_edge_work=max_edge_work)
    if base.get('status') != 'exact':
        return base
    states = base['states']
    edges = [(u, v, r, moment(states[v])) for u, v, r, _ in base['edges']]
    out = dict(base)
    out['edges'] = edges
    out['objective'] = 'rank-cut binary moment'
    out['green'] = green_envelope(tuple(base['apery']))
    out['max_state_moment'] = max(map(moment, states))
    out['scope'] = 'exact actual S-held rank path graph with vertex energy'
    return out


def energy_cycle_certificate(graph, *, max_cycle_work=5000000,
                             max_cells=1500000):
    if graph.get('status') != 'exact':
        return dict(status='UNKNOWN', reason='energy graph unavailable')
    cert = certify_cycle_price(graph, max_cycle_work=max_cycle_work,
                               max_cells=max_cells)
    if cert.get('status') != 'exact':
        return cert
    rho = Fraction(cert['mean'])
    green = Fraction(graph['green'])
    assert rho <= green
    assert cert['cycleLength'] % graph['q'] == 0
    slack = green-rho
    info = compatible_energy_ceiling(tuple(graph['apery']))
    assert 2*rho <= info['ceiling']
    return dict(cert, green=str(green), cycle_slack=str(slack),
                compatible_ceiling=str(info['ceiling']),
                max_state_moment=graph['max_state_moment'],
                scope='exact maximum normalized cycle mean of rank energy; Green upper')


def finite_energy_maximum(graph, n, *, max_operations=5000000):
    """Maximize sum of moments at cuts 1,...,n-1 over all S-held inputs."""
    if graph.get('status') != 'exact':
        return dict(status='UNKNOWN', reason='energy graph unavailable')
    if type(n) is not int or n < 1:
        raise ValueError('positive length required')
    V = len(graph['states'])
    if max_operations is not None and n*len(graph['edges']) > max_operations:
        return dict(status='UNKNOWN', reason='finite energy DP budget')
    outgoing = [[] for _ in range(V)]
    for u, v, r, w in graph['edges']:
        outgoing[u].append((v, w))
    # First n-1 revelations carry the vertex moment.  The final revelation
    # is constrained only to the exact terminal phase for length n.
    values = [None]*V; values[graph['start']] = 0
    for _ in range(max(0, n-1)):
        nxt = [None]*V
        for u,val in enumerate(values):
            if val is None: continue
            for v,w in outgoing[u]:
                z = val+w
                if nxt[v] is None or z > nxt[v]: nxt[v] = z
        values = nxt
    target = graph['terminalByLengthResidue'][n % graph['q']]
    best = None
    for u,val in enumerate(values):
        if val is None: continue
        if any(v == target for v,w in outgoing[u]):
            if best is None or val > best: best = val
    assert best is not None
    return dict(status='exact', n=n, value=best, target=target,
                scope='ALL finite S-held inputs, endpoint moment sum')


def dual_energy_bound(graph, n, cert):
    """All-N bound from the exact rational cycle dual."""
    if graph.get('status') != 'exact' or cert.get('status') != 'exact':
        return dict(status='UNKNOWN', bound=None)
    n = int(n)
    if n < 1: raise ValueError('positive length required')
    rho = Fraction(cert['mean']); den = rho.denominator
    H = cert['potentialScaled']
    osc = max(H)-min(H)
    bound = rho*max(0,n-1)+Fraction(osc,den)
    return dict(status='exact', n=n, bound=bound, rho=rho,
                dual_oscillation=Fraction(osc,den),
                Q_bound=2*bound,
                scope='uniform finite-length rank-energy bound')
