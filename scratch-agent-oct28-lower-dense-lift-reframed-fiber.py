"""Fresh local physical inverse and finite once-ranked dense-word mechanism audit."""
from pathlib import Path
from random import Random
from collections import Counter
from importlib.util import spec_from_file_location, module_from_spec
import json
from itertools import permutations


HERE=Path(__file__).resolve().parent
spec=spec_from_file_location('old_rf',HERE/'scratch-agent-oct28-lower-strict-row-inverse-fiber.py')
old_rf=module_from_spec(spec);spec.loader.exec_module(old_rf)


def layout(H,B):
    ds=[];d=1
    while d<H:ds.append(d);d*=B
    return ds


def dense(B,rho,K):return rho-sum(B**a for a in range(1,K+1))


def fiber(H,B,M,c,A):
    D=pow(B-1,A,H);ref=c*pow(D,-1,H)%H;inv=pow(ref,-1,H)
    ds=layout(H,B);selected=[j for j,d in enumerate(ds) if d*B<=H]
    gs=[H+c*d%H for d in ds]
    def delta(z):return 0 if z in (0,M-1) else M-1-2*z
    def tau(u):return sum(gs[j]*delta((u//ds[j])%M) for j in selected)
    def pi(i,j):return i+gs[j]*delta(((inv*i%H)//ds[j])%M)
    mapping=[]
    for i in range(H):
        at=i
        for j in selected[::-1]:at=pi(at,j)
        assert at==i+tau(inv*i%H)
        mapping.append(at)
    assert len({i%H for i in mapping})==H
    assert sum(mapping)==H*(H-1)//2
    assert all((inv*gs[j]//ds[j])%M==1 for j in selected)
    return dict(H=H,B=B,M=M,c=c,A=A,ref=ref,inv=inv,ds=ds,selected=selected,
                gs=gs,tau=tau,pi=pi,mapping=mapping)


def prefix_check(f,R,rho,K,depth,counts):
    H=f['H'];B=f['B'];c=f['c'];inv=f['inv'];tau=f['tau'];L=dense(B,rho,K)
    tv=[tau(u) for u in range(H)];minimum=None
    for k in range(1,depth+1):
        anchor=R**k*H;oldc=c*pow(L,k,anchor)%anchor
        for G in [anchor]+[anchor+oldc*d%anchor for d in layout(anchor,B)]:
            s=inv*G%H
            for u in range(H):
                gap=G+tv[(u+s)%H]-tv[u]
                assert gap>=H
                minimum=gap if minimum is None else min(minimum,gap)
                counts['all_old_gap_phase_separations']+=1
            if k<=f['A']:
                Z=-B**(K+1)+(rho+1)*B-rho
                assert inv*G%H==pow(B-1,f['A']-k,H)*pow(Z,k,H)*(0 if G==anchor else
                    next(d for d in layout(anchor,B) if anchor+oldc*d%anchor==G))%H
                counts['old_reference_translation_identities']+=1
    return minimum


def periodic(counts,rng):
    records=[]
    for H,B,R,rho,K,c,A in [(1024,32,4,31,3,3,200),(2048,32,4,31,3,5,2)]:
        M=4;f=fiber(H,B,M,c,A);Y=rng.sample(range(H),H)
        X=old_rf.source_from_endpoint(Y,f['mapping']);v=X[:];ids=list(range(H));total=0
        minimum=prefix_check(f,R,rho,K,6,counts)
        for j in [-1]+list(range(len(f['ds'])-1,-1,-1)):
            g=H if j==-1 else f['gs'][j]
            v,ids,w=old_rf.fullpass(v,ids,g)
            assert w==(H//4 if j in f['selected'] else 0)
            total+=w;counts['actual_periodic_row_passes']+=1
        assert v==Y
        # Carried values, not source IDs, specify an arbitrary exact endpoint.
        counts['arbitrary_endpoint_values']+=H
        counts['ordered_composition_values']+=H
        counts['actual_periodic_row_moves']+=total
        # A noncommuting pair is allowed; the A2 frame exercises it explicitly.
        noncommuting=any(f['pi'](f['pi'](i,0),1)!=f['pi'](f['pi'](i,1),0) for i in range(H))
        counts['noncommuting_row_examples']+=noncommuting
        records.append(dict(H=H,B=B,R=R,rho=rho,K=K,c=c,A=A,M=M,
                            reference_unit=f['ref'],minimum_old_separation=minimum,
                            actual_moves=total,partial_top=H!=B**len(f['selected']),
                            noncommuting_inverse_maps=noncommuting,
                            production_constant_guard=False))
    assert counts['noncommuting_row_examples']
    return records


def insertion(a,g,H=None,protected=None):
    w=c=inside=0;N=len(a)
    for i in range(g,N):
        key=a[i];at=i
        while at>=g:
            c+=1
            if a[at-g]<key:break
            if protected is not None and at//H in protected:
                assert (at-g)//H==at//H
                inside+=1
            a[at]=a[at-g];at-=g;w+=1
        a[at]=key
    return w,c,max(0,N-g),inside


def ordinary(counts,rng):
    H=1024;B=32;R=4;rho=31;K=3;c=3;A=200;M=4;N=262144
    L=dense(B,rho,K);f=fiber(H,B,M,c,A);y=rng.sample(range(H),H)
    xperiod=old_rf.source_from_endpoint(y,f['mapping'])
    envelope=max(abs(v-i) for i,v in enumerate(xperiod))
    T=1+len(f['ds']);Gamma=(4*T+2)*envelope+2*H
    protected={a//H for a in range(0,N,H) if a>=Gamma and a+H<=N-Gamma}
    assert protected
    raw=[xperiod[i%H]+H*(i//H) for i in range(N)]
    sortedraw=sorted(raw);rank={x:i for i,x in enumerate(sortedraw)}
    assert len(rank)==N
    a=[rank[x] for x in raw]  # The ONLY rank map in this original's history.
    top=H
    while top<N:top*=R
    anchors=[];anchor=top
    while anchor>=1:anchors.append(anchor);anchor//=R
    assert anchors[-1]==1
    units={H:c};anchor=H;k=0
    while anchor<top:
        anchor*=R;k+=1;units[anchor]=c*pow(L,k,anchor)%anchor
    anchor=H
    while anchor>1:
        low=anchor//R;units[low]=units[anchor]*pow(L,-1,low)%low if low>1 else 0
        anchor=low
    passes=[]
    for anchor in anchors:
        unit=units[anchor];passes.append((anchor,anchor,'anchor'))
        if anchor>1:
            passes.extend((anchor,anchor+unit*d%anchor,'offset') for d in layout(anchor,B)[::-1])
    row_end=max(i for i,(anchor,g,_) in enumerate(passes) if anchor==H)
    minimum=prefix_check(f,R,rho,K,anchors.index(H),counts)
    totals=Counter();child=y[:];future=[];row_moves=0
    for index,(anchor,g,kind) in enumerate(passes):
        w,cc,s,inside=insertion(a,g,H,protected if index>row_end else None)
        totals.update(moves=w,comparisons=cc,scans=s)
        if anchor>H:assert w==0;counts['actual_inert_prefix_passes']+=1
        elif anchor==H:row_moves+=w
        if index==row_end:
            for block in protected:
                base=block*H
                assert a[base:base+H]==[base+v for v in y]
                assert [sortedraw[v] for v in a[base:base+H]]==[base+v for v in y]
                counts['finite_exact_endpoint_values']+=H
            # Each retained block is globally numerically separated, verified
            # against all outside values by prefix/suffix extrema.
            prefix=[];at=-1
            for v in a:at=max(at,v);prefix.append(at)
            suffix=[N]*N;at=N
            for i in range(N-1,-1,-1):at=min(at,a[i]);suffix[i]=at
            for block in protected:
                base=block*H
                assert (base==0 or prefix[base-1]<base)
                assert (base+H==N or suffix[base+H]>=base+H)
                counts['globally_separated_endpoint_blocks']+=1
        if index>row_end:
            cw,ccc,cs,_=insertion(child,g)
            assert inside==len(protected)*cw
            for block in protected:
                base=block*H
                assert a[base:base+H]==[base+v for v in child]
                counts['future_isolated_child_values']+=H
            counts['future_protected_moves']+=inside
            counts['isolated_child_moves']+=cw
            counts['actual_future_passes']+=1
            future.append(dict(gap=g,whole_moves=w,isolated_child_moves=cw,protected_moves=inside))
    assert a==list(range(N)) and child==list(range(H))
    assert row_moves>0
    counts.update(actual_finite_word_moves=totals['moves'],actual_finite_word_comparisons=totals['comparisons'],
                  actual_finite_word_scans=totals['scans'],actual_finite_word_passes=len(passes),
                  once_ranked_complete_dense_words=1)
    return dict(N=N,H=H,B=B,R=R,rho=rho,K=K,c=c,A=A,M=M,
                reference_unit=f['ref'],actual_raw_envelope=envelope,Gamma=Gamma,
                retained_blocks=len(protected),minimum_old_separation=minimum,
                actual_selected_row_moves=row_moves,totals=dict(totals),future=future,
                production_constant_guard=False,
                scope='One original ranked once, actual vacuous-top dense word through real final1; exact old orders and protected child future. Mechanism-only parameters.')


def inversions(p):return sum(p[i]>p[j] for i in range(len(p)) for j in range(i+1,len(p)))


def smooth_p(M):
    assert M%3==2
    L=(M-2)//3
    return list(range(0,M,3))+list(range(3*L-1,1,-3))+list(range(1,M,3))


def smooth_and_parity(counts,rng):
    rows=[]
    for M in (8,32,128):
        p=smooth_p(M);L=(M-2)//3;delta=[a-i for i,a in enumerate(p)]
        assert sorted(p)==list(range(M)) and p[0]==0 and p[-1]==M-1
        inv=inversions(p);jump=max(abs(delta[(i+1)%M]-delta[i]) for i in range(M))
        assert inv==L*(2*L+1) and jump<=4
        counts['smooth_exact_permutations']+=1
        counts['smooth_displacement_edges']+=M
        rows.append(dict(M=M,inversions=inv,max_periodic_displacement_jump=jump))
    trials=[]
    for M in (4,8):
        trials.extend([0]+list(mid)+[M-1] for mid in permutations(range(1,M-1)))
    for _ in range(100):trials.append([0]+rng.sample(list(range(1,15)),14)+[15])
    for p in trials:
        M=len(p);delta=[a-i for i,a in enumerate(p)]
        C=max(delta[i]-delta[(i+2)%M] for i in range(M))
        F=sum(abs(v) for v in delta);inv=inversions(p)
        assert inv<=F and F<=M*M*C//2
        assert max(map(abs,delta))<=M*C//2
        counts['footrule_and_parity_cycle_checks']+=1
    return rows


def sidon_phase_case(K,rho,R,M,B,c,counts,rng=None):
    J=4*K*K+1;S=[J*a+a*a for a in range(1,K+1)];U=2*max(S);m=U+1
    pairs={};coeff={0:rho*rho}
    for s in S:coeff[s]=-2*rho
    for i,s in enumerate(S):
        for j in range(i,K):
            at=s+S[j];assert at not in pairs and at not in S
            pairs[at]=(i,j);coeff[at]=1 if i==j else 2
    assert len(pairs)==K*(K+1)//2
    assert B>rho*rho+2*rho+M and B&(B-1)==0
    t=B.bit_length()-1;H=1<<(t*m);L=dense(B,rho,0)-sum(B**s for s in S)
    assert L==rho-sum(B**s for s in S)
    pbase=smooth_p(M)
    ps={j:([0]+rng.sample(list(range(1,M-1)),M-2)+[M-1] if rng else pbase) for j in coeff}
    ds={j:[a-i for i,a in enumerate(p)] for j,p in ps.items()}
    original_digits={};updated_digits={};drop=0;offdrop=0
    for j,b in coeff.items():
        delta=ds[j]
        if b>=0:
            z=max(range(M),key=lambda z:delta[z]-delta[(z+b)%M]);before=z;after=z+b
        else:
            q=-b;z=max(range(M),key=lambda z:delta[(z+q)%M]-delta[z]);before=q+z;after=z
        assert 0<=before<B and 0<=after<B
        change=delta[before%M]-delta[after%M];assert change>=0
        original_digits[j]=before;updated_digits[j]=after
        g=H+c*(1<<(t*j))%H;drop+=g*change
        if j in pairs and pairs[j][0]!=pairs[j][1]:offdrop+=change
        counts['independent_signed_coefficient_phase_choices']+=1
    u=sum(v<<(t*j) for j,v in original_digits.items())
    new=sum(v<<(t*j) for j,v in updated_digits.items())
    assert u+L*L==new and 0<=u<H and 0<=new<H
    def tau(v):
        return sum((H+c*(1<<(t*j))%H)*ds[j][(v>>(t*j))%M] for j in coeff)
    assert tau(u)-tau(new)==drop
    anchor=R*R*H;oldc=c*pow(L,2,anchor)%anchor;G=anchor+oldc
    i=c*u%H;iv=pow(c,-1,H)
    assert iv*(i+G)%H==new
    actual=G+tau(iv*(i+G)%H)-tau(iv*i%H)
    assert actual==G-drop
    if offdrop>=2*R*R:assert actual<0
    counts['exact_sidon_old_depth_two_phases']+=1
    counts['sidon_pair_uniqueness_checks']+=len(pairs)
    return dict(K=K,rho=rho,R=R,M=M,B=B,c=c,m_full_digits=m,H_bits=H.bit_length(),
                offdiagonal_positions=K*(K-1)//2,offdiagonal_C2_sum=offdrop,
                actual_old_conjugated_gap_negative=actual<0,
                actual_old_gap_ratio_upper=2*R*R,
                arbitrary_per_digit_permutations=rng is not None,
                scope='Exact two physical sites and coefficient phases; huge period is NOT materialized.')


def sidon_obstruction(counts,rng):
    rows=[]
    for args in [(4,31,2,8,2048,1),(6,63,4,32,8192,3)]:
        rows.append(sidon_phase_case(*args,counts))
        assert rows[-1]['actual_old_conjugated_gap_negative']
    for _ in range(10):rows.append(sidon_phase_case(2,15,2,8,512,3,counts,rng))
    # Audit the exact window/interior incidence used in DF14, without claiming
    # an actual Shellsort upper from these necessary inverse constraints.
    K=3;J=4*K*K+1;S=[J*a+a*a for a in range(1,K+1)];U=2*max(S)
    T={S[i]+S[j] for i in range(K) for j in range(i+1,K)};m=3*U+7
    incidence=Counter(a+t for a in range(m-U) for t in T)
    for j in range(U,m-U):
        assert incidence[j]==len(T);counts['sidon_interior_window_incidences']+=1
    assert len([j for j in range(m) if not U<=j<m-U])==2*U
    return rows


def correlated_energy(counts,rng):
    rows=[]
    for H,B,M,c,R in [(64,8,4,3,16),(512,8,4,5,16)]:
        ds=layout(H,B);selected=[j for j,d in enumerate(ds) if B*d<=H]
        inv=pow(c,-1,H);gs=[H+c*d%H for d in ds]
        profiles={j:{} for j in selected}
        for j in selected:
            for ell in range(ds[j]):
                active=(ell.bit_count()+ell//max(1,ds[j]//3))%3!=0
                profiles[j][ell]=[0,2,1,3] if active else list(range(M))
        def delta(u,j):
            z=(u//ds[j])%M;p=profiles[j][u%ds[j]]
            return p[z]-z
        def pi(i,j):return i+gs[j]*delta(inv*i%H,j)
        mapping=[];tv=[]
        for i in range(H):
            at=i
            for j in selected[::-1]:at=pi(at,j)
            tau=sum(gs[j]*delta(inv*i%H,j) for j in selected)
            assert at==i+tau;mapping.append(at);tv.append(tau)
            counts['correlated_ordered_displacement_values']+=1
        assert len({i%H for i in mapping})==H and sum(tv)==0
        energy=sum(t*t for t in tv)
        diagonal=sum(gs[j]*gs[j]*sum(delta(u,j)**2 for u in range(H)) for j in selected)
        assert energy==diagonal
        # H times the fee per key is the actual periodic row fee, an integer.
        fee=sum(sum(inversions(profiles[j][u%ds[j]]) for u in range(H))//M for j in selected)
        assert 2*H*H*H*fee<=H*energy
        D=max(tv)-min(tv)
        assert 8*H*H*fee<=H*D*D
        counts['correlated_exact_energy_identities']+=1
        counts['correlated_range_fee_inequalities']+=1
        Y=rng.sample(range(H),H);X=old_rf.source_from_endpoint(Y,mapping)
        v=X[:];ids=list(range(H));actual=0
        for j in [-1]+list(range(len(ds)-1,-1,-1)):
            g=H if j==-1 else gs[j]
            v,ids,w=old_rf.fullpass(v,ids,g);actual+=w
            counts['correlated_actual_row_passes']+=1
        assert v==Y and actual==fee
        counts['correlated_arbitrary_endpoint_values']+=H
        counts['correlated_actual_row_moves']+=actual
        rho=7;K=3;L=dense(B,rho,K)
        assert D<=(R-1)*H
        # Actual all-old order/separation plus every profile's necessary same-place
        # inequality. This is an arbitrary irregular-polynomial test of the local
        # interface; no large-m stopped-source asymptotic is materialized here.
        for k in range(1,4):
            anchor=R**k*H;oldc=c*pow(L,k,anchor)%anchor
            for place,d in enumerate(layout(anchor,B)):
                G=anchor+oldc*d%anchor;s=inv*G%H
                tau=lambda u:sum(gs[j]*delta(u,j) for j in selected)
                for u in range(H):
                    assert G+tau((u+s)%H)-tau(u)>=H
                    counts['correlated_actual_old_phase_orders']+=1
                if place in selected:
                    a=pow(rho,k,M)
                    for ell,p in profiles[place].items():
                        dd=[p[z]-z for z in range(M)]
                        for z in range(M):
                            assert gs[place]*(dd[z]-dd[(z+a)%M])<G
                            counts['correlated_same_place_profile_constraints']+=1
        rows.append(dict(H=H,B=B,M=M,c=c,R=R,actual_row_moves=actual,
                         displacement_range=D,mean_displacement_zero=True,
                         energy_identity_exact=True,arbitrary_endpoint_exact=True,
                         scope='Actual correlated runner fibers, exact energy/range inequalities, true old orders and conditional necessary profiles.'))
    return rows


def stopped_source(counts,rng):
    H=4096;B=4;M=4;c=3;R=16
    ds=layout(H,B);gs=[H+c*d%H for d in ds];inv=pow(c,-1,H)
    L=(R-2)*H//2;b=L-2*H
    fields=[];active=[];tv=[]
    for u in range(H):
        S=0;alive=True;deltas=[];flags=[]
        for j,d in enumerate(ds):
            flags.append(alive)
            z=u//d%M;delta=(1 if z==1 else -1 if z==2 else 0) if alive else 0
            deltas.append(delta);S+=gs[j]*delta
            if abs(S)>b:alive=False
        fields.append(deltas);active.append(flags);tv.append(S)
    assert max(map(abs,tv))<=L and max(tv)-min(tv)<=(R-2)*H
    assert sum(tv)==0
    counts['stopped_source_conditional_phases']+=H*len(ds)
    stopped_profiles=sum(not flags[j] for flags in active for j in range(len(ds)))
    assert stopped_profiles>0
    mapping=[]
    for i in range(H):
        at=i
        for j in range(len(ds)-1,-1,-1):at+=gs[j]*fields[inv*at%H][j]
        assert at==i+tv[inv*i%H];mapping.append(at)
    assert len({i%H for i in mapping})==H
    energy=sum(t*t for t in tv)
    assert energy==sum(gs[j]*gs[j]*sum(f[j]*f[j] for f in fields) for j in range(len(ds)))
    expected_fee=sum(sum(flags[j] for flags in active)//M for j in range(len(ds)))
    assert energy<=8*H*H*expected_fee
    Y=rng.sample(range(H),H);X=old_rf.source_from_endpoint(Y,mapping)
    v=X[:];ids=list(range(H));actual=0
    for j in [-1]+list(range(len(ds)-1,-1,-1)):
        g=H if j==-1 else gs[j]
        v,ids,w=old_rf.fullpass(v,ids,g);actual+=w
        counts['stopped_source_actual_periodic_passes']+=1
    assert v==Y and actual==expected_fee
    counts['stopped_source_exact_endpoint_values']+=H
    counts['stopped_source_actual_moves']+=actual
    # The exact range certifies ALL physical gaps >=RH, not merely sampled
    # old translates. All old orders of any irregular lift inherit this guard.
    assert R*H-(max(tv)-min(tv))>=2*H
    return dict(H=H,B=B,M=M,c=c,R=R,m=len(ds),L=L,stopping_threshold=b,
                displacement_range=max(tv)-min(tv),stopped_conditional_phases=stopped_profiles,
                actual_row_moves=actual,exact_arbitrary_endpoint=True,
                all_old_orders_by_range=True,
                rate_guard_satisfied=len(ds)>=(R-2)**2,
                scope='One materialized correlated stopped source with genuine full-prefix arbitrary-endpoint interface. Small m checks mechanism only, not asymptotic Theta(R^2) rate.')


def main():
    rng=Random(281091);counts=Counter()
    periods=periodic(counts,rng);finite=ordinary(counts,rng)
    smooth=smooth_and_parity(counts,rng);sidon=sidon_obstruction(counts,rng)
    correlated=correlated_energy(counts,rng)
    stopped=stopped_source(counts,rng)
    result=dict(scope='Denominator-cleared RF6 physical ordered inverse fibers and one finite once-ranked complete actual dense word; small parameters outside asymptotic production constant guard.',
                counts=dict(counts),periodic_examples=periods,finite_original=finite,
                smooth_permutations=smooth,sidon_current_frame_obstruction=sidon,
                correlated_physical_energy_examples=correlated,stopped_correlated_source=stopped)
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf8')
    print(json.dumps(dict(counts=dict(counts),finite_original={k:v for k,v in finite.items() if k!='future'})))


if __name__=='__main__':main()
