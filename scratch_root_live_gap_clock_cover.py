"""Chronological shared exact-lag clocks for the registered 504 regeneration fee.

Loads include only obligations still unheld AFTER the pass. Common-g lag
losses are excluded by lcm absorption, retaining an extra intersection
credit. Each exact-lag clock is purchased once at entry; its suffix-max
envelope releases unused stock on the ONE ordinary input history.
"""
from fractions import Fraction as F
from math import lcm
from scratch_root_rank_excess_hinge_ledger import concave_curvatures,fee,chain_hinge
from scratch_root_ordinary_divisor_energy_bridge import validate_input,pass_literal


def defect_clocks(x,phi):
    validate_input(x);slope,_=concave_curvatures(phi);n=len(x)
    return tuple(F(0) if ell==0 else sum((slope*(x[i]-x[i+ell])-F(phi[x[i]-x[i+ell]])
                  for i in range(n-ell) if x[i]>x[i+ell]),F(0)) for ell in range(n))


def uniform_defect_mean(n,ell,phi):
    if not isinstance(n,int) or not isinstance(ell,int) or n<1 or ell<1:
        raise ValueError('positive integer size and lag required')
    if n<2 or ell>=n:return F(0)
    if len(phi)<n:raise ValueError('fee table must cover the actual rank span')
    slope,_=concave_curvatures(phi)
    return F(n-ell,n*(n-1))*sum(((n-delta)*(slope*delta-F(phi[delta])) for delta in range(1,n)),F(0))


def held_profiles(n,word):
    """Exact truncated additive closures of all genuinely completed gaps."""
    held=[False]*n;held[0]=True;out=[tuple(held)]
    for g in word:
        if not isinstance(g,int) or g<1:raise ValueError('positive integer gap required')
        if g<n:
            for h in range(g,n):held[h]=held[h] or held[h-g]
        out.append(tuple(held))
    return tuple(out)


def loads(n,word,weights):
    word=tuple(word);profiles=held_profiles(n,word);out=[]
    for t,g in enumerate(word):
        after=profiles[t+1]
        out.append(tuple(sum((F(c) for d,c in weights.items()
                              if 1<=d<n and ell%d==0 and not after[d] and g%d!=0),F(0))
                         if ell and not profiles[t][ell] and ell%g!=0 else F(0) for ell in range(n)))
    future=[F(0)]*n;envelope=[None]*len(word)
    for t in range(len(word)-1,-1,-1):
        future=[max(a,b) for a,b in zip(future,out[t])];envelope[t]=tuple(future)
    return dict(profiles=profiles,loads=tuple(out),suffix_envelope=tuple(envelope))


def shared_history(x,word,phi,weights=None):
    validate_input(x);n=len(x);word=tuple(word)
    if len(phi)<max(n,2):raise ValueError('span fee table must cover the input ranks')
    if weights is None:weights={g:F(1) for g in set(word) if g<n}
    if any(not isinstance(d,int) or d<1 or c<0 for d,c in weights.items()):
        raise ValueError('positive gap and nonnegative fee weights required')
    timing=loads(n,word,weights);states=[tuple(x)];clock=[defect_clocks(x,phi)];rows=[]
    initial=sum((F(c)*fee(x,d,phi) for d,c in weights.items()),F(0))
    paid=F(0);foreign=F(0);live=F(0);clock_amount=F(0);intersection_credit=F(0);old_live=F(0)
    slope,_=concave_curvatures(phi)
    for t,g in enumerate(word):
        old=states[-1];new,W,C,B=pass_literal(old,g);now=defect_clocks(new,phi)
        assert all(a>=b for a,b in zip(clock[-1],now))
        actual_foreign=F(0);actual_live=F(0);actual_old_live=F(0);actual_credit=F(0)
        for d,c in weights.items():
            if g%d==0:continue
            charge=F(c)*sum((clock[-1][ell]-now[ell] for ell in range(d,n,d)),F(0))
            actual_foreign+=charge
            if d<n and not timing['profiles'][t+1][d]:
                actual_old_live+=charge
                source=sum((clock[-1][ell]-now[ell] for ell in range(d,n,d) if ell%g),F(0))
                m=lcm(d,g);k=m//d
                refund=slope*(k-1)*chain_hinge(old,m,0)+fee(old,m,phi)
                assert fee(new,d,phi)-fee(old,d,phi)+refund<=source
                actual_live+=F(c)*source;actual_credit+=F(c)*refund
        grouped=sum((timing['loads'][t][ell]*(clock[-1][ell]-now[ell]) for ell in range(1,n)),F(0))
        assert actual_live==grouped<=actual_foreign
        foreign+=actual_foreign;live+=actual_live;clock_amount+=grouped
        old_live+=actual_old_live;intersection_credit+=actual_credit
        paid+=F(weights.get(g,0))*fee(old,g,phi)
        terminal=sum((F(c)*fee(new,d,phi) for d,c in weights.items()),F(0))
        assert paid<=initial-terminal+live-intersection_credit
        for d in range(1,n):
            if timing['profiles'][t+1][d]:
                assert all(new[i]<new[i+d] for i in range(n-d))
        rows.append(dict(g=g,W=W,C=C,scans=B,old_foreign=actual_foreign,
                         live_foreign=actual_live,grouped_clock=grouped,
                         old_live_foreign=actual_old_live,lcm_intersection_credit=actual_credit))
        states.append(new);clock.append(now)
    terminal=sum((F(c)*fee(states[-1],d,phi) for d,c in weights.items()),F(0))
    if not word:
        return dict(output=tuple(x),initial=initial,terminal=terminal,paid=paid,
                    old_foreign=foreign,live_foreign=live,intersection_credit=intersection_credit,rows=rows)
    cap=sum((timing['suffix_envelope'][0][ell]*(clock[0][ell]-clock[-1][ell]) for ell in range(1,n)),F(0))
    envelope_sum=sum((timing['suffix_envelope'][t][ell]*(clock[t][ell]-clock[t+1][ell])
                      for t in range(len(word)) for ell in range(1,n)),F(0))
    release=sum(((timing['suffix_envelope'][t-1][ell]-timing['suffix_envelope'][t][ell])*clock[t][ell]
                  for t in range(1,len(word)) for ell in range(1,n)),F(0))
    boundary=sum((timing['suffix_envelope'][0][ell]*clock[0][ell]
                   -timing['suffix_envelope'][-1][ell]*clock[-1][ell] for ell in range(1,n)),F(0))
    assert live==clock_amount<=envelope_sum==boundary-release<=cap
    entry_upper=F(0);entry_cap=F(0);entry_release=F(0);pre_entry_credit=F(0);entries={}
    for ell in range(1,n):
        active=[t for t in range(len(word)) if timing['loads'][t][ell]>0]
        if not active:continue
        tau=active[0];entries[ell]=tau;buy=timing['suffix_envelope'][tau][ell]*clock[tau][ell]
        refund=timing['suffix_envelope'][-1][ell]*clock[-1][ell]
        paid_release=sum(((timing['suffix_envelope'][t-1][ell]-timing['suffix_envelope'][t][ell])*clock[t][ell]
                          for t in range(tau+1,len(word))),F(0))
        entry_upper+=buy-refund-paid_release;entry_release+=paid_release
        entry_cap+=timing['suffix_envelope'][tau][ell]*(clock[tau][ell]-clock[-1][ell])
        pre_entry_credit+=timing['suffix_envelope'][tau][ell]*(clock[0][ell]-clock[tau][ell])
    assert live<=entry_upper<=entry_cap<=cap
    assert entry_upper==envelope_sum-pre_entry_credit
    return dict(output=states[-1],initial=initial,terminal=terminal,paid=paid,
                old_foreign=foreign,old_live_foreign=old_live,live_foreign=live,
                intersection_credit=intersection_credit,shared_cap=cap,
                released_stock=release,envelope_upper=envelope_sum,entry_times=entries,
                entry_upper=entry_upper,entry_cap=entry_cap,entry_release=entry_release,
                pre_entry_credit=pre_entry_credit,rows=rows,timing=timing)
