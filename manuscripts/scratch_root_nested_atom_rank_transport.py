"""Finite same-history nested atom reserves and running-gcd transport.

Ranks are recomputed locally inside each physical residue atom.  This is
not the global-rank displacement projected by Fourier residues.  All
reserves have explicit present-state formulas, not future-cost oracles.
No file writes. Expansion limits return UNKNOWN without a partial ledger.
"""
from fractions import Fraction as F
from math import gcd


def _ordinary(x):
    x = tuple(x)
    if not x or any(type(v) is not int for v in x) or tuple(sorted(x)) != tuple(range(len(x))):
        raise ValueError('nonempty ordinary rank permutation required')
    return x


def atom_state(x, divisor):
    x = _ordinary(x)
    if type(divisor) is not int or divisor < 1:
        raise ValueError('positive divisor required')
    n = len(x)
    ranks = [0]*n
    Q = inv = 0
    for r in range(min(divisor, n)):
        sites = list(range(r, n, divisor))
        keys = sorted(x[p] for p in sites)
        index = {v:j for j,v in enumerate(keys)}
        local = []
        for row,p in enumerate(sites):
            ranks[p] = index[x[p]]
            local.append(ranks[p])
            Q += (row-ranks[p])**2
        inv += sum(local[i] > local[j] for i in range(len(local)) for j in range(i+1,len(local)))
    assert Q % 2 == 0
    return dict(divisor=divisor, ranks=tuple(ranks), inversions=inv,
                half_local_Q=Q//2, energy=divisor*(Q//2))


def nested_reserves(x, coarse, fine):
    if type(coarse) is not int or type(fine) is not int or coarse < 1 or fine % coarse:
        raise ValueError('positive nested divisors coarse|fine required')
    a = atom_state(x, coarse); b = atom_state(x, fine)
    RI = a['inversions']-b['inversions']
    RE = a['energy']-b['energy']
    assert RI >= 0 and RE >= 0
    return dict(inversion_reserve=RI, energy_reserve=RE, coarse=a, fine=b)


def universal_atom_caps(n, divisor):
    if type(n) is not int or n < 1 or type(divisor) is not int or divisor < 1:
        raise ValueError('positive finite length and divisor required')
    rows,tail=divmod(n,divisor)
    c2=lambda k:k*(k-1)//2
    c3=lambda k:k*(k-1)*(k-2)//6
    return dict(inversions=tail*c2(rows+1)+(divisor-tail)*c2(rows),
                energy=divisor*(tail*c3(rows+2)+(divisor-tail)*c3(rows+1)))


def sharp_weighted_reserve_cap(n, edges):
    """ALL nested edges can be saturated by the SAME global reverse input."""
    inv=energy=F(0)
    for coarse,fine,weight in edges:
        if (type(coarse) is not int or type(fine) is not int or coarse < 1
                or fine % coarse or not isinstance(weight,(int,F)) or weight < 0):
            raise ValueError('nested divisors and nonnegative rational weights required')
        a=universal_atom_caps(n,coarse);b=universal_atom_caps(n,fine)
        inv+=weight*(a['inversions']-b['inversions'])
        energy+=weight*(a['energy']-b['energy'])
    return dict(status='PROVED_SHARP_COMMON_INPUT_RESERVE_CAP',
                inversion_cap=inv,energy_cap=energy,
                scope='exact simultaneous initial-state reserve maximum; '
                      'not the maximum chronological word cost')


def uniform_word_bound(n,word,*,initial_divisor=None):
    word=tuple(word)
    if type(n) is not int or n < 1 or any(type(g) is not int or not 1<=g<n for g in word):
        raise ValueError('positive length and legal fixed gaps required')
    d0=n if initial_divisor is None else initial_divisor
    if type(d0) is not int or d0 < 1:
        raise ValueError('positive initial analysis divisor required')
    ds=[d0]
    for g in word:ds.append(gcd(ds[-1],g))
    funds=sum((F(universal_atom_caps(n,ds[t+1])['energy']
                   -universal_atom_caps(n,ds[t])['energy'],g)
               for t,g in enumerate(word)),F(0))
    start=F(universal_atom_caps(n,d0)['energy'],word[0]) if word else F(0)
    reprice=sum((max(F(0),F(1,word[t+1])-F(1,word[t]))
                 *universal_atom_caps(n,ds[t+1])['energy']
                 for t in range(len(word)-1)),F(0))
    raw=funds+start+reprice
    chains=sum(universal_atom_caps(n,g)['inversions'] for g in word)
    W=min(raw,chains,universal_atom_caps(n,1)['inversions'])
    scans=sum(n-g for g in word)
    return dict(status='PROVED_ALL_INPUT_NESTED_WORD_BOUND',divisors=tuple(ds),
                sharp_initial_reserve_purchase=funds,initial_energy_price=start,
                positive_repricing_upper=reprice,raw_energy_move_bound=raw,
                moves_upper=W,comparisons_upper=W+scans,scans=scans,
                total_upper=2*W+2*scans,
                scope='ALL ordinary inputs and arbitrary fixed legal word; '
                      'early-reserve loss/local rank excess safely dropped, '
                      'no improved unrestricted asymptotic claimed')


def positive_rank_histograms(x, *, max_work=1000000):
    x = _ordinary(x); n = len(x)
    if max_work is not None and n*n*n > max_work:
        return dict(status='UNKNOWN', histogram=None, reason='pair/triple expansion budget')
    pairs = [0]*n; triples = [0]*n
    for i in range(n):
        for j in range(i+1,n):
            if x[i] <= x[j]:
                continue
            pairs[j-i] += 1
            for k in range(n):
                if x[j] < x[k] < x[i]:
                    triples[gcd(j-i,abs(k-i))] += 1
    histogram = tuple(p+t for p,t in zip(pairs,triples))
    for d in range(1,n+1):
        state = atom_state(x,d)
        assert sum(histogram[d::d]) == state['half_local_Q']
        assert sum(pairs[d::d]) == state['inversions']
    return dict(status='EXACT_POSITIVE_DIVISOR_ZETA', histogram=histogram,
                pair_histogram=tuple(pairs), triple_histogram=tuple(triples))


def _pass_trace(x,g):
    """Conceptual adjacent-in-g-chain swaps, same insertion outputs and W/C."""
    cur = list(x); trace = []; C = scans = 0
    for outer in range(g,len(cur)):
        scans += 1; j = outer
        while j >= g:
            C += 1
            if cur[j-g] < cur[j]:
                break
            before = tuple(cur)
            cur[j-g],cur[j] = cur[j],cur[j-g]
            trace.append((j-g,j,before,tuple(cur)))
            j -= g
    return tuple(cur), tuple(trace), C, scans


def positive_reserve_decomposition(x, coarse, fine):
    x = _ordinary(x)
    R = nested_reserves(x,coarse,fine)
    out,trace,C,B = _pass_trace(x,fine)
    foreign = 0
    for i,j,pre,post in trace:
        a = atom_state(pre,coarse); b = atom_state(pre,fine)
        delta = (a['ranks'][i]-a['ranks'][j])-(b['ranks'][i]-b['ranks'][j])
        assert delta >= 0
        foreign += delta
    remaining = atom_state(out,coarse)['energy']
    assert R['energy_reserve'] == remaining+fine*foreign
    return dict(status='EXACT_POSITIVE_MERGE_DECOMPOSITION',
                reserve=R['energy_reserve'], remaining_coarse_energy=remaining,
                foreign_rank_term=fine*foreign,
                diagnostic_moves=len(trace), diagnostic_comparisons=C,
                diagnostic_scans=B,
                scope='F_fine is an analysis probe; if executed, all its fees are paid')


def micro_rank_transport(before, i, j, fine):
    before = _ordinary(before)
    if not 0 <= i < j < len(before) or before[i] <= before[j]:
        raise ValueError('actual inverted endpoint exchange required')
    state = atom_state(before,fine)
    after = list(before); after[i],after[j] = after[j],after[i]; after=tuple(after)
    u,v = i%fine,j%fine
    if u == v:
        span = state['ranks'][i]-state['ranks'][j]
        expected = -(j-i)*span
    else:
        high,low = before[i],before[j]
        expected = sum((i-k) for k,a in enumerate(before)
                       if k%fine == u and low < a < high)
        expected += sum((k-j) for k,a in enumerate(before)
                        if k%fine == v and low < a < high)
    actual = atom_state(after,fine)['energy']-state['energy']
    assert actual == expected
    return dict(status='EXACT_LOCAL_RANK_ENERGY_TRANSPORT',
                delta=actual, after=after, internal=(u==v))


def running_gcd_ledger(x, word, *, initial_divisor=None,
                       max_size=50, max_work=10000000):
    x = _ordinary(x); word = tuple(word); n = len(x)
    if any(type(g) is not int or not 1 <= g < n for g in word):
        raise ValueError('all executed gaps must be legal')
    d0 = n if initial_divisor is None else initial_divisor
    if type(d0) is not int or d0 < 1:
        raise ValueError('positive initial analysis divisor required')
    unknown = lambda why: dict(status='UNKNOWN', ledger=None, reason=why)
    if n > max_size:
        return unknown('explicit actual-history size budget')
    # Conservative work guard before any ledger is returned.
    predicted = max(1,len(word))**2*n**4
    if max_work is not None and predicted > max_work:
        return unknown('explicit rank transport work budget')
    ds=[d0]
    for g in word:
        ds.append(gcd(ds[-1],g))
    active0=atom_state(x,d0)
    cur=x; stages=[]; W=C=B=0
    purchasesE=[]; purchasesI=[]; excess=[]
    initialE=[]; initialI=[]
    future_lossesE=[0]*len(word);future_lossesI=[0]*len(word)
    foreign_matrix=[[0]*len(word) for _ in word]
    coarsest_excess=0
    for t in range(len(word)):
        R=nested_reserves(x,ds[t+1],ds[t])
        initialE.append(R['energy_reserve']);initialI.append(R['inversion_reserve'])
    for t,g in enumerate(word):
        oldd,newd=ds[t],ds[t+1]
        R=nested_reserves(cur,newd,oldd)
        purchasesE.append(R['energy_reserve']);purchasesI.append(R['inversion_reserve'])
        oldactive=atom_state(cur,oldd)
        entryactive=atom_state(cur,newd)
        out,trace,c,b=_pass_trace(cur,g)
        X=bonus=0
        for i,j,pre,post in trace:
            a=atom_state(pre,newd)
            ell=a['ranks'][i]-a['ranks'][j]
            X += ell-1
            final_ranks=atom_state(pre,ds[-1])['ranks']
            final_ell=final_ranks[i]-final_ranks[j]
            shell_sum=0
            coarsest_excess+=final_ell-1
            bonus += sum(pre[j]<pre[k]<pre[i] and k%newd==i%newd for k in range(i+1,j))
            for future in range(t+1,len(word)):
                fine,coarse=ds[future],ds[future+1]
                assert g%fine==0
                rf=nested_reserves(pre,coarse,fine)
                rg=nested_reserves(post,coarse,fine)
                de=rf['energy_reserve']-rg['energy_reserve']
                di=rf['inversion_reserve']-rg['inversion_reserve']
                assert de>=0 and di>=0
                ae=rf['coarse']['ranks'][i]-rf['coarse']['ranks'][j]
                af=rf['fine']['ranks'][i]-rf['fine']['ranks'][j]
                assert de == g*(ae-af)
                foreign_matrix[t][future]+=ae-af
                shell_sum+=ae-af
                me=sum(pre[j]<pre[k]<pre[i] and k%coarse==i%coarse for k in range(i+1,j))
                mf=sum(pre[j]<pre[k]<pre[i] and k%fine==i%fine for k in range(i+1,j))
                assert di == 2*(me-mf)
                future_lossesE[future]+=de;future_lossesI[future]+=di
            assert final_ell-1==ell-1+shell_sum
        finalactive=atom_state(out,newd)
        assert finalactive['energy']==oldactive['energy']+purchasesE[-1]-g*(len(trace)+X)
        assert finalactive['inversions']==oldactive['inversions']+purchasesI[-1]-len(trace)-2*bonus
        stages.append(dict(gap=g,old_divisor=oldd,new_divisor=newd,
                           purchase_energy=purchasesE[-1],purchase_inversions=purchasesI[-1],
                           active_energy_before=oldactive['energy'],
                           active_energy_after=finalactive['energy'],
                           active_inversions_after=finalactive['inversions'],
                           moves=len(trace),comparisons=c,scans=b,
                           local_rank_excess=X,active_middle_bonus=bonus))
        excess.append(X);cur=out;W+=len(trace);C+=c;B+=b
    for t in range(len(word)):
        assert purchasesE[t]==initialE[t]-future_lossesE[t]
        assert purchasesI[t]==initialI[t]-future_lossesI[t]
        assert future_lossesE[t]==sum(word[s]*foreign_matrix[s][t] for s in range(t))
    final=atom_state(cur,ds[-1])
    assert sum(initialE)==atom_state(x,ds[-1])['energy']-active0['energy']
    assert sum(initialI)==atom_state(x,ds[-1])['inversions']-active0['inversions']
    assert W+2*sum(s['active_middle_bonus'] for s in stages)+final['inversions']==active0['inversions']+sum(purchasesI)
    assert sum(s['gap']*(s['moves']+s['local_rank_excess']) for s in stages)+final['energy']==active0['energy']+sum(purchasesE)
    if word:
        a=[F(1,g) for g in word]
        reprice=sum((a[t+1]-a[t])*stages[t]['active_energy_after'] for t in range(len(word)-1))
        purchase=sum((F(p,g) for p,g in zip(purchasesE,word)),F(0))
        identity=purchase+a[0]*active0['energy']-a[-1]*final['energy']+reprice-sum(excess)
        assert identity==W
        static_fund=sum((F(p,g) for p,g in zip(initialE,word)),F(0))
        early_refund=sum((F(p,g) for p,g in zip(future_lossesE,word)),F(0))
        assert purchase==static_fund-early_refund
    else:
        reprice=purchase=static_fund=early_refund=F(0)
    record=W+B-C
    assert 0<=record<=B
    return dict(status='EXACT_RUNNING_GCD_SHARED_LEDGER',ledger=tuple(stages),
                output=cur,divisors=tuple(ds),moves=W,comparisons=C,scans=B,
                initial_atom=active0,final_atom=final,
                initial_energy_reserves=tuple(initialE),initial_inversion_reserves=tuple(initialI),
                preactivation_energy_losses=tuple(future_lossesE),
                preactivation_inversion_losses=tuple(future_lossesI),
                energy_purchase=purchase,energy_repricing=reprice,
                initial_energy_fund=static_fund,preactivation_refund=early_refund,
                foreign_rank_occupation=tuple(tuple(row) for row in foreign_matrix),
                coarsest_rank_excess=coarsest_excess,
                local_excess_refund=sum(excess),
                record_refund=record,actual_total=2*W+2*B-record,
                total_upper=2*W+2*B,
                scope='arbitrary fixed legal word; exact structural payment, '
                      'not a proven small bound on purchases or repricing')
