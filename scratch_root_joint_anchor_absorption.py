"""Same-input, nonnested frame switching using one genuinely held anchor.

Completes squares on the difference of TWO local-rank displacement vectors.
The bound does not separately maximize the two endpoint energies. No writes.
"""
from fractions import Fraction as F
from math import gcd,lcm
from scratch_root_nested_atom_rank_transport import universal_atom_caps
from scratch_root_held_anchor_energy_switch import held_anchor_atom_cap,maximum_sorted_Q,_divisors
from scratch_root_quantitative_coarsening import coarsening_factor,absorption_switch_bound
from scratch_root_centered_residue_transport import centered_transport_cap as anchor_transport_cap
from scratch_root_centered_residue_transport import centered_error_parameters
from scratch_root_anchor_residue_transport import transport_frame_word_bound
from scratch_root_crt_tensor_rank_budget import tensor_rank_budget
from scratch_root_crt_paid_acquisition import sorted_pass_upper,sorted_chain_inversion_max


def joint_anchor_switch_bound(n,anchor,old_frame,new_frame,alpha,beta):
    if any(type(v) is not int or v<1 for v in (n,anchor,old_frame,new_frame)):
        raise ValueError('positive n, anchor and frames required')
    if not isinstance(alpha,(int,F)) or not isinstance(beta,(int,F)) or alpha<=0 or beta<=0:
        raise ValueError('positive exact rational prices required')
    h=gcd(anchor,old_frame)
    if gcd(anchor,new_frame)!=h:
        return dict(status='NOT_APPLICABLE',switch_upper=None,reason='different common anchor divisors')
    q=anchor//h;e=old_frame//h;f=new_frame//h
    A=F(alpha,e);B=F(beta,f)
    if e==f:
        if beta<=alpha:return dict(status='PROVED_JOINT_ANCHOR_SWITCH',switch_upper=F(0),
                                   common_frame=h,quotient_anchor=q,error_per_key=0)
        return dict(status='NOT_APPLICABLE',switch_upper=None,reason='increasing same-frame price')
    if B>=A:
        return dict(status='NOT_APPLICABLE',switch_upper=None,reason='old scaled price must dominate')
    error=centered_error_parameters(q,e,f)['error_per_key']
    price=A*B/(A-B)
    return dict(status='PROVED_JOINT_ANCHOR_SWITCH',switch_upper=F(h*n*error*error,2)*price,
                common_frame=h,quotient_anchor=q,old_quotient=e,new_quotient=f,
                old_scaled_price=A,new_scaled_price=B,error_per_key=error,
                squared_difference_upper=n*error*error,quadratic_price=price,
                scope='ALL anchor-sorted inputs; common local-rank vectors, '
                      'negative old energy retained; no free algorithm pass')


def anchored_frame_word_bound(n,word,*,entry_generators=(),
                              templates=((2,),(3,),(2,3),(3,4),(2,5)),max_size=2000,
                              max_passes=80,max_work=3000000):
    """Full-word analysis DP with same-anchor signed absorption.

    With no entry_generators this is an ALL original-input certificate.
    Conditional entry is explicit and never substitutes for prefix costs.
    """
    word=tuple(word);entry=tuple(entry_generators)
    if type(n) is not int or n<1 or any(type(g) is not int or not 1<=g<n for g in word):
        raise ValueError('positive n and legal fixed word required')
    if any(type(g) is not int or g<1 for g in entry):raise ValueError('positive entry generators required')
    unknown=lambda why:dict(status='UNKNOWN',moves_upper=None,reason=why)
    if n>max_size or len(word)>max_passes:return unknown('size/pass budget')
    template_data=tuple(tensor_rank_budget(tuple(ms)) for ms in templates)
    baseline=None
    if not entry:
        baseline=transport_frame_word_bound(n,word,templates=templates,max_size=max_size,
                    max_passes=max_passes,max_work=max_work)
        if baseline['status']=='UNKNOWN':return unknown('baseline: '+baseline['reason'])
    if not word:return dict(status='PROVED_ANCHORED_FRAME_WORD_BOUND',moves_upper=F(0),
                            raw_frame_upper=F(0),frame_path=(),scans=0,comparisons_upper=F(0),
                            total_upper=F(0),work=0,joint_switches=0,entry_generators=entry)
    held=[False]*n;held[0]=True;work=0;cache={};global_cache=None;inv_cache=None;hits=0
    def tick():
        nonlocal work
        work+=1
        if max_work is not None and work>max_work:raise RuntimeError('work')
    def acquire(g):
        for v in range(g,n):
            if held[v-g]:held[v]=True
    for g in entry:
        if g<n:acquire(g)
    def known(gens,scale=1):return all(scale*g>=n or held[scale*g] for g in gens)
    def global_cap():
        nonlocal global_cache
        if global_cache is not None:return global_cache
        best=F(universal_atom_caps(n,1)['energy'])
        for q in range(1,n):
            tick()
            if held[q]:best=min(best,F(maximum_sorted_Q(n,q),2))
        for data in template_data:
            tick()
            if known(data['generators']):best=min(best,F(n,2)*data['energy_density_upper'])
        global_cache=best;return best
    def inversion_cap():
        nonlocal inv_cache
        if inv_cache is not None:return inv_cache
        best=F(universal_atom_caps(n,1)['inversions'])
        for q in range(1,n):
            tick()
            if held[q]:best=min(best,F(sorted_chain_inversion_max(n,q)))
        for data in template_data:
            tick()
            if known(data['generators']):best=min(best,n*data['move_density_upper'])
        inv_cache=best;return best
    def cap(d):
        if d>=n:return F(0)
        if d in cache:return cache[d]
        best=min(F(universal_atom_caps(n,d)['energy']),global_cap()/coarsening_factor(d))
        for q in range(d,n,d):
            tick()
            if held[q]:best=min(best,F(held_anchor_atom_cap(n,q,d)))
        for data in template_data:
            tick()
            if known(data['generators'],d):best=min(best,F(d*n,2)*data['energy_density_upper'])
        for q in range(1,n):
            tick()
            if not held[q]:continue
            h=gcd(q,d)
            if h==d:continue
            best=min(best,F(anchor_transport_cap(n,q,d,coarse_cap=cap(h))['energy_upper']))
        cache[d]=best;return best
    try:
        dp={e:(cap(e)/word[0],(e,)) for e in _divisors(word[0])};previous=None
        retained=F(0);best_tail=inversion_cap();best_cut=0
        for t,g in enumerate(word):
            single=F(universal_atom_caps(n,g)['inversions'])
            for q in range(1,n):
                tick()
                if held[q]:single=min(single,F(sorted_pass_upper(n,g,q//gcd(q,g))))
            for data in template_data:
                tick()
                if known(data['generators'],g):single=min(single,n*data['move_density_upper'])
            retained+=single
            if previous is not None:
                aa,bb=F(1,previous),F(1,g);nxt={}
                for f in _divisors(g):
                    best=None
                    for e,(value,path) in dp.items():
                        z=lcm(e,f)
                        change=absorption_switch_bound(aa,bb,e,f,cap(f),cap(z),n)
                        for q in range(1,n):
                            tick()
                            if not held[q]:continue
                            cert=joint_anchor_switch_bound(n,q,e,f,aa,bb)
                            if cert['status']=='PROVED_JOINT_ANCHOR_SWITCH' and cert['switch_upper']<change:
                                change=cert['switch_upper'];hits+=1
                        candidate=(value+change,path+(f,))
                        if best is None or candidate[0]<best[0]:best=candidate
                    nxt[f]=best
                dp=nxt
            acquire(g);cache={};global_cache=None;inv_cache=None;previous=g
            raw_now=min(v[0] for v in dp.values())
            prefix=min(raw_now,retained,F(universal_atom_caps(n,1)['inversions']))
            tail=F(0) if t==len(word)-1 else inversion_cap()
            if prefix+tail<best_tail:best_tail=prefix+tail;best_cut=t+1
        raw,path=min(dp.values(),key=lambda z:z[0])
    except RuntimeError:return unknown('joint anchor switch work budget')
    W=min(raw,retained,best_tail,F(universal_atom_caps(n,1)['inversions']))
    if baseline is not None:W=min(W,baseline['moves_upper'])
    scans=sum(n-g for g in word)
    return dict(status='PROVED_ANCHORED_FRAME_WORD_BOUND',moves_upper=W,raw_frame_upper=raw,
                frame_path=path,scans=scans,comparisons_upper=W+scans,total_upper=2*W+2*scans,
                work=work,joint_switches=hits,entry_generators=entry,
                previous_upper=None if baseline is None else baseline['moves_upper'],
                previous_raw=None if baseline is None else baseline['raw_frame_upper'],
                best_cut=best_cut,retained_pass_upper=retained,
                scope='fixed actual word unchanged, all scans paid; conditional entry '
                      'prefix acquisition is excluded only when explicitly requested')
