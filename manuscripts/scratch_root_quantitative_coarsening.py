"""Uniform quantitative atom coarsening and paid joint-CRT word proofs.

Strengthens E_e>=E_d by an explicit ratio and keeps a certified part of
the old negative reserve in frame switches. No file writes. The finite
planner optimizes proven bounds, not exact costs or input-dependent words.
"""
from fractions import Fraction as F
from math import lcm
from scratch_root_nested_atom_rank_transport import _ordinary,atom_state,universal_atom_caps
from scratch_root_held_anchor_energy_switch import maximum_sorted_Q,held_anchor_atom_cap,_divisors
from scratch_root_crt_paid_acquisition import sorted_pass_upper,sorted_chain_inversion_max
from scratch_root_crt_tensor_rank_budget import tensor_rank_budget
from math import gcd


def coarsening_factor(ratio):
    if type(ratio) is not int or ratio<1:
        raise ValueError('positive integer refinement ratio required')
    return F((ratio+1)**2,4*ratio)


def positive_coarsening_remainder(x,coarse,fine,*,max_size=200):
    x=_ordinary(x)
    if type(coarse) is not int or type(fine) is not int or coarse<1 or fine<1 or fine%coarse:
        raise ValueError('positive nested divisors required')
    if len(x)>max_size:
        return dict(status='UNKNOWN',remainder=None,reason='explicit rank-vector budget')
    m=fine//coarse;k=coarsening_factor(m)
    orth=linear=square=zero=F(0);foreign_total=0
    for r in range(min(coarse,len(x))):
        vals=x[r::coarse];rank={v:j for j,v in enumerate(sorted(vals))}
        a=[rank[v] for v in vals];local={}
        for s in range(min(m,len(a))):
            keys=sorted(a[s::m]);local[s]={v:j for j,v in enumerate(keys)}
        us=[];vs=[]
        for i,value in enumerate(a):
            row=i//m;s=i%m;keyrank=local[s][value]
            u=row-keyrank;v=s+m*keyrank-value
            assert m*u+v==i-value
            us.append(u);vs.append(v)
        U=sum(u*u for u in us)
        inner=sum(u*v for u,v in zip(us,vs))
        foreign=F(inner)+F(m-1,2)*U
        assert foreign>=0 and foreign.denominator==1
        foreign_total+=int(foreign)
        if U==0:
            zero+=F(coarse,2)*sum(v*v for v in vs)
        else:
            projection=F(inner,U)
            orth+=F(coarse,2)*sum((v-projection*u)**2 for u,v in zip(us,vs))
            linear+=F(coarse*(m+1),2)*foreign
            square+=F(coarse,2*U)*foreign*foreign
    actual=F(atom_state(x,coarse)['energy'])-k*atom_state(x,fine)['energy']
    assert actual==orth+linear+square+zero>=0
    return dict(status='EXACT_POSITIVE_QUANTITATIVE_COARSENING',factor=k,
                remainder=actual,orthogonal_term=orth,foreign_linear=linear,
                foreign_square=square,zero_local_term=zero,foreign_rank_count=foreign_total,
                scope='pointwise checkpoint inequality; stronger remainder is NOT '
                      'claimed monotone under later passes')


def absorption_switch_bound(alpha,beta,old_frame,new_frame,cap_new,cap_lcm,n):
    if (not isinstance(alpha,(int,F)) or not isinstance(beta,(int,F))
            or alpha<=0 or beta<=0 or type(old_frame) is not int or old_frame<1
            or type(new_frame) is not int or new_frame<1):
        raise ValueError('positive exact prices and frames required')
    e,f=old_frame,new_frame;z=lcm(e,f)
    reserve=min(cap_new,universal_atom_caps(n,f)['energy']-universal_atom_caps(n,z)['energy'])
    return min(beta*cap_new,max(F(0),beta-alpha*coarsening_factor(z//e))*cap_lcm+beta*reserve)


def joint_crt_frame_word_bound(n,word,*,templates=((2,),(3,),(2,3),(3,4),(2,5)),
                              max_size=3000,max_passes=80,max_work=3000000):
    word=tuple(word)
    if type(n) is not int or n<1 or any(type(g) is not int or not 1<=g<n for g in word):
        raise ValueError('positive length and legal fixed word required')
    data=tuple(tensor_rank_budget(tuple(ms)) for ms in templates)
    unknown=lambda why:dict(status='UNKNOWN',moves_upper=None,reason=why)
    if n>max_size or len(word)>max_passes:return unknown('joint frame size/pass budget')
    if not word:
        return dict(status='PROVED_JOINT_CRT_ABSORPTION_WORD_BOUND',moves_upper=F(0),
                    comparisons_upper=F(0),scans=0,total_upper=F(0),raw_frame_upper=F(0),
                    retained_pass_upper=F(0),frame_path=(),best_cut=0,work=0,
                    global_template_hits=0,local_template_hits=0)
    held=[False]*n;held[0]=True;cache={};work=0;global_cache=None
    global_hits=local_hits=0
    def tick():
        nonlocal work
        work+=1
        if max_work is not None and work>max_work:raise RuntimeError('work')
    def known(gens,scale=1):
        return all(scale*g>=n or held[scale*g] for g in gens)
    def global_caps():
        nonlocal global_cache,global_hits
        if global_cache is not None:return global_cache
        energy=F(universal_atom_caps(n,1)['energy'])
        inversions=F(universal_atom_caps(n,1)['inversions'])
        for q in range(1,n):
            tick()
            if held[q]:
                energy=min(energy,F(maximum_sorted_Q(n,q),2))
                inversions=min(inversions,F(sorted_chain_inversion_max(n,q)))
        for info in data:
            tick()
            if known(info['generators']):
                energy=min(energy,F(n,2)*info['energy_density_upper'])
                inversions=min(inversions,n*info['move_density_upper'])
                global_hits+=1
        global_cache=(energy,inversions)
        return global_cache
    def cap(frame):
        nonlocal local_hits
        if frame>=n:return F(0)
        if frame in cache:return cache[frame]
        best=min(F(universal_atom_caps(n,frame)['energy']),global_caps()[0]/coarsening_factor(frame))
        for q in range(frame,n,frame):
            tick()
            if held[q]:best=min(best,F(held_anchor_atom_cap(n,q,frame)))
        for info in data:
            tick()
            if known(info['generators'],frame):
                best=min(best,F(frame*n,2)*info['energy_density_upper'])
                local_hits+=1
        cache[frame]=best
        return best
    try:
        dp={e:(cap(e)/word[0],(e,)) for e in _divisors(word[0])}
        retained=F(0);previous=None;best_global=F(universal_atom_caps(n,1)['inversions']);best_cut=0
        for t,g in enumerate(word):
            single=F(universal_atom_caps(n,g)['inversions'])
            for q in range(1,n):
                tick()
                if held[q]:single=min(single,F(sorted_pass_upper(n,g,q//gcd(q,g))))
            for info in data:
                tick()
                if known(info['generators'],g):single=min(single,n*info['move_density_upper'])
            retained+=single
            if previous is not None:
                nxt={}
                for f in _divisors(g):
                    cf=cap(f);best=None
                    for e,(price,path) in dp.items():
                        z=lcm(e,f)
                        change=absorption_switch_bound(F(1,previous),F(1,g),e,f,cf,cap(z),n)
                        candidate=(price+change,path+(f,))
                        if best is None or candidate[0]<best[0]:best=candidate
                        tick()
                    nxt[f]=best
                dp=nxt
            for v in range(g,n):
                if held[v-g]:held[v]=True
            cache={};global_cache=None;previous=g
            raw_now=min(v[0] for v in dp.values())
            prefix_bound=min(raw_now,retained,F(universal_atom_caps(n,1)['inversions']))
            tail=F(0) if t==len(word)-1 else global_caps()[1]
            if prefix_bound+tail<best_global:
                best_global=prefix_bound+tail;best_cut=t+1
        raw,path=min(dp.values(),key=lambda z:z[0])
    except RuntimeError:
        return unknown('joint frame work budget')
    W=min(best_global,raw,retained,F(universal_atom_caps(n,1)['inversions']))
    scans=sum(n-g for g in word)
    return dict(status='PROVED_JOINT_CRT_ABSORPTION_WORD_BOUND',moves_upper=W,
                comparisons_upper=W+scans,scans=scans,total_upper=2*W+2*scans,
                raw_frame_upper=raw,retained_pass_upper=retained,frame_path=path,
                best_cut=best_cut,work=work,global_template_hits=global_hits,
                local_template_hits=local_hits,
                scope='fixed word unchanged; quantitative negative-reserve absorption, '
                      'verified CRT premises and one common future inversion reserve; '
                      'not exact worst cost or a new asymptotic optimum')


def pratt_joint_template_bound(n,*,max_towers=100000):
    if type(n) is not int or n<1:raise ValueError('positive length required')
    count=gap_sum=towers=0;b=1
    while b<n:
        towers+=1
        if towers>max_towers:
            return dict(status='UNKNOWN',moves_upper=None,reason='tower arithmetic budget')
        length=((n-1)//b).bit_length()
        count+=length;gap_sum+=b*((1<<length)-1);b*=3
    scans=n*count-gap_sum;W=F(n*count,2)
    return dict(status='PROVED_ALL_N_PRATT_JOINT_TEMPLATE',pass_count=count,
                gap_sum=gap_sum,scans=scans,moves_upper=W,
                comparisons_upper=W+scans,total_upper=2*W+2*scans,
                scope='recovers the classical full Pratt O(N log^2 N) bound '
                      'via retained scaled <2,3> template, no improved order claimed')
