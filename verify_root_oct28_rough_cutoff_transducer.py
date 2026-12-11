"""Direct original replay versus cutoff recursion and bounded cycle certificates."""
from pathlib import Path
import hashlib
import json
from fractions import Fraction
from scratch_root_oct28_rough_core_history_probe import source_displacements,requests,periodic
from scratch_root_oct28_rough_cutoff_transducer import words,transition,execute,orbit,effective_band,diagonal_probe,canonical_bulk_source,anchor_state_displacements,anchor_gap_differences,ANCHOR_QUARTER_OFFSETS,inverse_dilation_lift,weighted_cutoff_band


def verify_phase_certificates():
    counts=dict(certificates=0,residue_classes=0,intervals=0,raw_child_states=0,
                literal_child_histories=0,large_period_prefixes=0,
                finite_threshold_bridge=0,failed_prethresholds=0,
                bulk_translation_raw_keys=0,bulk_fee_classes=0,boundary_error_checks=0)
    expected=[(1,0),(22,0),(116,-3),(832,-21)]
    for j in range(1,5):
        cert=json.loads(Path(f'scratch_root_oct28_rough_cutoff_transducer_phase_j{j}.json').read_text())
        Q=3**j;L=(2*Q).bit_length()-1;r=1<<L
        assert (cert['Q'],cert['L'],cert['r'],cert['minimum_D'])==(Q,L,r,(j+1)*Q)
        labels={(0,0),(Q,0)}
        for b in range(j):
            for den,u in ((3**(b+1),b+1),(3**b,b),(1,b+1)):
                labels.update((h*(Q//den),u) for h in range(1,den+1))
        labels=sorted(labels,key=lambda z:(z[0],-z[1]))
        cache={}
        canonical=canonical_bulk_source(j)
        _,canonical_fee=execute(canonical,cert['word'])
        assert len(cert['word'])<=3*L*j
        assert [x['residue'] for x in cert['residue_classes']]==[s for s in range(1,Q) if s%3]
        for row in cert['residue_classes']:
            residue=row['residue'];slope=Fraction(0);intercept=Fraction(0)
            assert len(row['intervals'])==len(labels)-1
            for n,item in enumerate(row['intervals']):
                left,right=labels[n:n+2]
                assert item['left']==list(left) and item['right']==list(right)
                ah,au=left;bh,bu=right
                da=Fraction(bh-ah,Q)
                db=Fraction((bh*residue+Q-1)//Q-bu-(ah*residue+Q-1)//Q+au)-da*residue
                for D in ((j+1)*Q+residue,(j+2)*Q+residue):
                    lo=(ah*D+Q-1)//Q-au;hi=(bh*D+Q-1)//Q-bu
                    assert hi-lo==da*D+db and 0<=lo<hi<=D
                    for e in {lo,hi-1}:
                        desc=[]
                        for b in range(j-1,-1,-1):
                            q=3**b;I=pow(3*q,-1,r);s=e+b+1
                            A=3*q*s//D;B=q*(s-1)//D;E=s//D
                            desc.append([q,(E-I*A)%r,q-A+B+2*q*E])
                        assert desc==item['descriptors']
                        key=tuple(tuple(v) for v in desc)
                        if key not in cache:
                            R=r*D;c=Q*(e+j)%D;raw=[]
                            for t in range(r):
                                z=D*t+c
                                for b in range(j-1,-1,-1):
                                    q=3**b;z+=q*(R-1)-2*q*((pow(3*q,-1,R)*z)%R)
                                assert (z-e)%D==0
                                raw.append((z-e)//D-t)
                            # Literal independent disjoint-swap replay on the actual child.
                            v=raw;fee=0
                            for g in cert['word']:
                                assert all(v[i]<p+v[(i+p)%r] for p in (2*g,3*g) for i in range(r))
                                starts=[i for i in range(r) if v[i]>g+v[(i+g)%r]]
                                assert not(set(starts)&{(i+g)%r for i in starts})
                                old=v[:]
                                for i in starts:
                                    z=(i+g)%r;v[i]=old[z]+g;v[z]=old[i]-g
                                fee+=len(starts)
                            cache[key]=fee;counts['raw_child_states']+=1
                            counts['literal_child_histories']+=1
                        assert cache[key]==item['fee']
                slope+=item['fee']*da;intercept+=item['fee']*db
                counts['intervals']+=1
            assert (slope,intercept)==expected[j-1]
            assert row['slope']==[slope.numerator,slope.denominator]
            assert row['intercept']==[intercept.numerator,intercept.denominator]
            assert slope==canonical_fee
            # Each long interval contains a genuine bulk representative; these
            # are all physical translations of one charged canonical source.
            D=(j+2)*Q+residue
            error_count=0
            for item in row['intervals']:
                ah,au=item['left'];bh,bu=item['right']
                lo=(ah*D+Q-1)//Q-au;hi=(bh*D+Q-1)//Q-bu
                if ah==bh:
                    error_count+=hi-lo
                    continue
                h=ah
                raw=list(range(r))
                for q,phase,charge in item['descriptors']:
                    I=pow(3*q,-1,r)
                    raw=[z+charge+q*(r-1)-2*q*((I*z+phase)%r) for z in raw]
                for t,z in enumerate(raw):
                    assert z==(t-h)+canonical[(t-h)%r]
                    counts['bulk_translation_raw_keys']+=1
                assert item['fee']==canonical_fee
                counts['bulk_fee_classes']+=1
            assert error_count<=j*Q
            assert abs(intercept)<=j*Q*r*len(cert['word'])/2
            counts['boundary_error_checks']+=1
            counts['residue_classes']+=1
        assert len(cache)==cert['distinct_child_descriptors']
        # Check the closed formula at a genuine binary period beyond its threshold.
        m=L+((j+1)*Q-1).bit_length();R=1<<m;D=R//r
        v=source_displacements(m,j);P=11*(R//2)**2;paid=0
        cutoff=2*max(map(abs,v))+2
        for g,core in requests(cutoff,[1,5,11]):
            if 9*core*(g//core)**2>P:
                v,fee=execute(v,[g]);paid+=fee
        assert paid==expected[j-1][0]*D+expected[j-1][1]
        counts['large_period_prefixes']+=1;counts['certificates']+=1
    first_m=[2,3,5,7];analytic_m=[5,9,12,16]
    for m in range(1,16):
        R=1<<m;band,_=words(m);v=[0]*R;fee=0
        for j in range(1,5):
            v,paid=transition(v,band);fee+=paid
            Q=3**j;r=1<<((2*Q).bit_length()-1)
            target=Fraction(expected[j-1][0]*R,r)+expected[j-1][1]
            if first_m[j-1]<=m<analytic_m[j-1]:
                assert fee==target
                counts['finite_threshold_bridge']+=1
            elif m==first_m[j-1]-1:
                assert fee!=target
                counts['failed_prethresholds']+=1
    return counts


def canonical_mask_diagnostic():
    counts=dict(rectangles=0,passes=0,smooth_passes=0,perfect_smooth_masks=0,
                inert_core11_passes=0)
    witness=None
    for L in range(2,11):
        r=1<<L;P=11*(r//2)**2
        for j in range(1,9):
            Q=3**j;v=[(Q-1)//2*(r-2*((pow(Q,-1,r)*i)%r)) for i in range(r)]
            request=sorted([(c*4**a*9**b,c*2**a*3**b,c,a,b)
                            for c in (1,5,11) for a in range(L) for b in range(j)
                            if 9*c*4**a*9**b>P],reverse=True)
            prefix=[];fee=0;smooth_fee=0
            for _,g,c,a,b in request:
                prefix.append(g)
                mask=[int(v[i]>g+v[(i+g)%r]) for i in range(r)]
                v,paid=execute(v,[g]);fee+=paid
                assert paid==sum(mask)
                if c==1:
                    expected=r//(2 if (L-1-a)%2==0 else 4)
                    assert paid==expected
                    smooth_fee+=paid;counts['smooth_passes']+=1
                    if (L-1-a)%2==0:
                        assert all(mask[i]+mask[(i+g)%r]==1 for i in range(r))
                        counts['perfect_smooth_masks']+=1
                if c==11:
                    assert paid==0
                    counts['inert_core11_passes']+=1
                counts['passes']+=1
                if (L,j,g)==(6,4,1080):
                    inverse=[None]*r
                    for i,z in enumerate(v):
                        y=i+z;inverse[y%r]=i-y+y%r
                    assert inverse[0]==-1264 and inverse[8]==-616 and inverse[16]==-400
                    assert inverse[24]==-832
                    additive=inverse[8]+inverse[16]-inverse[0]
                    assert additive==248 and additive!=inverse[24]
                    witness=dict(L=L,j=j,period=r,prefix=prefix.copy(),
                                 last_pass_moves=paid,input_rank_residue=24,
                                 actual_inverse=-832,digit_additive_prediction=248,
                                 inverse_samples={str(u):inverse[u] for u in (0,8,16,24)})
            counts['rectangles']+=1
    assert witness is not None
    return dict(status='FINITE_DIAGNOSTIC',counts=counts,base4_additivity_counterexample=witness,
                scope='Perfect-mask and fee patterns checked only on L2..10,j1..8; no all-parameter lower proved')


def canonical_four_runner_audit():
    counts=dict(original_child_keys=0,prefix_fee_identities=0,evolved_child_keys=0)
    for L in range(3,9):
        R=1<<L;r=R//4
        for j in range(1,6):
            Q=3**j;I=pow(Q,-1,R);C=(Q-1)*R//2
            original=[C-(Q-1)*((I*i)%R) for i in range(R)]
            smaller=[(Q-1)*r//2-(Q-1)*((pow(Q,-1,r)*i)%r) for i in range(r)]
            z=44*9**(j-1)
            word=sorted([(core*4**a*9**b,core*2**a*3**b)
                         for core in (1,5,11) for a in range(L) for b in range(j)
                         if core*4**a*9**b>z],reverse=True)
            assert all(g%4==0 for _,g in word)
            final,fee=execute(original,[g for _,g in word])
            small_final,small_fee=execute(smaller,[g//4 for _,g in word])
            assert fee==4*small_fee;counts['prefix_fee_identities']+=1
            for c in range(4):
                eta=I*c%4;phi=((I*c-eta)//4)%r
                e=(c-(Q-1)*eta)%4;delta=Q*phi%r
                K=(c+C-(Q-1)*eta-e)//4
                shift=K-delta-(Q-1)*r//2
                for t in range(r):
                    assert 4*t+c+original[4*t+c]==4*(t+delta+smaller[(t+delta)%r]+shift)+e
                    assert 4*t+c+final[4*t+c]==4*(t+delta+small_final[(t+delta)%r]+shift)+e
                    counts['original_child_keys']+=1;counts['evolved_child_keys']+=1
    # A legal actual nonmultiple pass breaks one-key-residue-per-runner closure.
    R=64;Q=81;v=[40*(R-2*((pow(Q,-1,R)*i)%R)) for i in range(R)]
    prefix=[9504,4320,4752,2160,3168,864,2376,1440,1080,1584,432,1188,
            720,1056,288,540,792,216,480,594,360,528,144]
    before,_=execute(v,prefix)
    assert all({(i+before[i])%4 for i in range(c,R,4)}=={c} for c in range(4))
    after,paid=execute(before,[270]);assert paid==8
    assert after[0]==282 and 4+after[4]==512
    residues=[sorted({(i+after[i])%4 for i in range(c,R,4)}) for c in range(4)]
    assert residues==[[0,2],[1,3],[0,2],[1,3]]
    return dict(status='PASS',counts=counts,phase_purity_counterexample=dict(
                L=6,j=4,prefix=prefix+[270],last_pass_moves=8,
                key_residues_after=residues,runner0_keys_at_sites0_and4=[282,512]),
                scope='Exact canonical four-runner source/high-prefix identity; arbitrary later prefix does not preserve pure child residues')


def four_cycle_cone_audit():
    from itertools import product
    cases=0;passes=0
    for q in (3,9,27):
        for h in range(1,6):
            R=4*h
            for a,b,c in product(range((3*q-2)*h+1,3*q*h),repeat=3):
                if not ((6*q-2)*h<=a+b<(6*q-1)*h and
                        (6*q-2)*h<=b+c<(6*q-1)*h):continue
                levels=[0,a,a+b,a+b+c]
                v=[levels[((i//h)*pow(q,-1,4))%4] for i in range(R)]
                assert all(v[i]<3*q*h+v[(i+3*q*h)%R] for i in range(R))
                assert all((6*q-2)*h<=abs(v[(i+2*h)%R]-v[i])<(6*q-1)*h for i in range(R))
                for g,expected in ((5*q*h,R//4),(2*q*h,R//2),(q*h,R//4)):
                    v,fee=execute(v,[g]);assert fee==expected;passes+=1
                assert all((2*q-2)*h<=abs(v[(i+2*h)%R]-v[i])<(2*q-1)*h for i in range(R))
                assert all(v[i]<q*h+v[(i+q*h)%R] for i in range(R))
                cases+=1
    # Independently enumerate all normalized small integer cones. Do not assume
    # the three-positive-edge shape that is derived in the analytic proof.
    exhaustive=0;lower_edge=0;last_integer_upper_edge=0
    for q in (3,5,9):
        for h in range(1,5):
            R=4*h;low=(6*q-2)*h;high=(6*q-1)*h
            allowed=list(range(low,high))+list(range(-high+1,-low+1))
            for D0,D1 in product(allowed,repeat=2):
                for y1 in range(-9*q*h+1,9*q*h):
                    y=[0,y1,D0,y1+D1]
                    if not all(y[(t+1)%4]-y[t]<3*q*h for t in range(4)):continue
                    v=[y[((i//h)*pow(q,-1,4))%4] for i in range(R)]
                    for g,expected in ((5*q*h,R//4),(2*q*h,R//2),(q*h,R//4)):
                        v,fee=execute(v,[g]);assert fee==expected
                    assert all((2*q-2)*h<=abs(v[(i+2*h)%R]-v[i])<(2*q-1)*h for i in range(R))
                    exhaustive+=1
                    lower_edge+=int(abs(D0)==low or abs(D1)==low)
                    last_integer_upper_edge+=int(abs(D0)==high-1 or abs(D1)==high-1)
    # The exact half-period cone and selected parents alone omit a real order.
    actual=[34,24,17,9,2,-8,50,-24]
    altered=[34,24,10,16,2,-8,-23,49]
    H=4;R=8
    assert sorted(actual[(i+H)%R]-actual[i] for i in range(R))==sorted(altered[(i+H)%R]-altered[i] for i in range(R))
    assert all(altered[i]<p+altered[(i+p)%R] for p in (24,36,60,90) for i in range(R))
    violating=[p for p in (396,180,198,90,132,36,99,60,45,66,18,8,27)
               if any(altered[i]>=p+altered[(i+p)%R] for i in range(R))]
    assert violating==[45,18,27]
    x,a=execute(actual,[30]);_,b=execute(x,[12]);assert(a,b)==(2,4)
    x,a=execute(altered,[30]);_,b=execute(x,[12]);assert(a,b)==(2,0)
    return dict(status='PASS',four_cycle_cone_cases=cases,actual_macro_passes=passes,
                exhaustive_normalized_cones=exhaustive,lower_edge_cones=lower_edge,
                last_integer_upper_edge_cones=last_integer_upper_edge,
                selected_parent_only_counterexample=dict(actual=actual,altered=altered,
                violated_original_orders=violating,actual_macro_fees=[2,4],altered_macro_fees=[2,0]),
                scope='Conditional uninterrupted three-pass cone lemma; actual mixed-word interleavings not yet controlled')


def full_closure_mask_counterexample():
    R=16;Q=27;h=4
    original=[13*(R-2*((pow(Q,-1,R)*i)%R)) for i in range(R)]
    def adjacent_labels(v):
        return [x+(1 if (i+x)%R==0 else -1 if (i+x)%R==1 else 0) for i,x in enumerate(v)]
    altered_original=adjacent_labels(original)
    prefix=[792,360,396,180,264,72,198,120,90,132,36,99,60,88,24,45,66]
    actual,w=execute(original,prefix)
    altered,w2=execute(altered_original,prefix)
    assert w==w2==34 and altered==adjacent_labels(actual)
    assert actual==[27,-5,8,18,31,-1,12,32,7,13,-12,38,13,19,-6,14]
    assert altered==[27,-5,8,18,31,-1,12,32,7,13,-12,37,13,20,-6,14]
    for v in (actual,altered):
        assert sum(v)==208 and len({(i+v[i])%R for i in range(R)})==R
        assert all(v[i]<g+v[(i+g)%R] for g in prefix+[R,Q] for i in range(R))
        assert all(16<=abs(v[(i+8)%R]-v[i])<24 for i in range(R))
    masks=[[int(v[i]>18+v[(i+18)%R]) for i in range(R)] for v in (actual,altered)]
    assert all(masks[0][i]==masks[0][(i+h)%R] for i in range(R))
    assert not all(masks[1][i]==masks[1][(i+h)%R] for i in range(R))
    assert [i for i in range(R) if masks[0][i]!=masks[1][i]]==[11]
    x,a=execute(actual,[18]);y,b=execute(altered,[18]);assert (a,b)==(8,7) and x==y
    P=11*(R//2)**2
    word=[g for _,g in sorted([(c*4**a*9**b,c*2**a*3**b)
          for c in (1,5,11) for a in range(4) for b in range(3)
          if 9*c*4**a*9**b>P],reverse=True)]
    x,a=execute(original,word);y,b=execute(altered_original,word)
    assert (a,b)==(56,55) and x==y
    return dict(status='PASS',R=R,Q=Q,h=h,prefix=prefix,actual_entry=actual,
                altered_entry=altered,held_generators=prefix+[R,Q],preserved_cone=[16,24],
                actual_mask=masks[0],altered_mask=masks[1],earlier_prefix_moves=[34,34],
                target_moves=[8,7],complete_cutoff_prefix_moves=[56,55],
                scope='Exact mask periodicity is not forced by complete held closure plus this cone; one paid adjacent-label source perturbation loses exactly one move, not an asymptotic-lower counterexample')


def first_exception_audit():
    certificate=json.loads(Path('scratch_root_oct28_rough_cutoff_transducer_first_exception.json').read_text())
    symbolic_comparisons=0;parent_inequalities=0
    for branch in certificate['branches']:
        rho=branch['q_mod24'];inv=pow(3*rho,-1,8)
        state=[(Fraction(-3*(inv*i%8)),Fraction(inv*i%8)) for i in range(8)]
        def positive_all(A,B):return A>=0 and A*rho+B>0
        for row in branch['rows']:
            coefficient=Fraction(*row['gap_coefficient']);shift=int(coefficient*rho)%8
            for parent in (2*coefficient,3*coefficient):
                offset=int(parent*rho)%8
                for i in range(8):
                    t=(i+offset)%8
                    assert positive_all(parent+state[t][0]-state[i][0],state[t][1]-state[i][1])
                    parent_inequalities+=1
            starts=[]
            for i in range(8):
                t=(i+shift)%8;A=state[i][0]-state[t][0]-coefficient;B=state[i][1]-state[t][1]
                assert row['comparison_affine'][i]==[[A.numerator,A.denominator],[B.numerator,B.denominator]]
                if A*rho+B>0:
                    assert A>=0;starts.append(i)
                else:assert A<=0
                symbolic_comparisons+=1
            assert starts==row['starts']
            old=state[:]
            for i in starts:
                t=(i+shift)%8;state[i]=(old[t][0]+coefficient,old[t][1]);state[t]=(old[i][0]-coefficient,old[i][1])
            assert row['output']==[[[a.numerator,a.denominator],[b.numerator,b.denominator]] for a,b in state]
        assert [len(row['starts']) for row in branch['rows']]==[0,0,0,2,0,4,0,0,1]
        before=[(Fraction(*a),Fraction(*b)) for a,b in branch['rows'][-2]['output']]
        assert before[0]==(-8,4) and state[0]==(-8,3)
        assert sum(abs(state[i][1]-before[i][1]) for i in range(8))==2
    cases=0;label_pairs=0
    for L in range(3,9):
        R=1<<L;s=R//8
        for j in range(2,7):
            Q=3**j;q=Q//3
            original=[(Q-1)//2*(R-2*((pow(Q,-1,R)*i)%R)) for i in range(R)]
            request=sorted([(c*4**a*9**b,c*2**a*3**b,c,a,b)
                            for c in (1,5,11) for a in range(L) for b in range(j)],reverse=True)
            state=original;paid=[]
            for _,g,c,a,b in request:
                if (c,a,b)==(5,L-3,j-1):break
                state,w=execute(state,[g])
                if w:paid.append((g,w))
            assert paid==[(10*q*s,2*s),(4*q*s,4*s)]
            after,w=execute(state,[5*q*s]);assert w==s
            assert sum(abs(x-y) for x,y in zip(state,after))==2*s*s
            assert sum((x-y)**2 for x,y in zip(state,after))==2*s**3
            pairs=[]
            for i in range(R):
                high=i+state[i];low=i+5*q*s+state[(i+5*q*s)%R]
                if high>low:pairs.append((low%R,high-low))
            assert sorted(pairs)==[(t,s) for t in range(3*s,4*s)]
            permutation=list(range(R))
            for t in range(3*s,4*s):permutation[t],permutation[t+s]=permutation[t+s],permutation[t]
            inversions=sum(permutation[a]>permutation[b] for a in range(R) for b in range(a+1,R))
            assert inversions==s*s
            label_pairs+=len(pairs);cases+=1
    return dict(status='PASS',symbolic_comparisons=symbolic_comparisons,
                symbolic_parent_inequalities=parent_inequalities,literal_source_cases=cases,
                actual_rank_pairs=label_pairs,exact_injection=dict(Kendall='R^2/64',L1='R^2/32',quadratic='R^3/256'),
                scope='Exact first actual exception and rank-distance charge; no all-history small-injection claim')


def uniform_coarse_state_counterexample():
    v=[-3,-3,17,37,1,1,-7,41,17,17,-3,17,21,21,13,21]
    R=16;h=4;q=3;shape=[40,36,60,56]
    prefix=[792,360,396,180,264,72,198,120,90,132,36,99,60,88,24,45,66]
    assert sum(v)==208 and len({(i+x)%R for i,x in enumerate(v)})==R
    assert all(v[i]<g+v[(i+g)%R] for g in prefix+[R,27] for i in range(R))
    assert all(abs(v[(i+8)%R]-v[i])==20 for i in range(R))
    descriptors=[]
    for c in range(h):
        found=[]
        for phase in range(4):
            charge=v[c+phase*h]-shape[0]
            if all(v[c+((phase+t*q)%4)*h]==charge+shape[t] for t in range(4)):
                anchor=charge+c+phase*h
                assert 3*h<=anchor%R<4*h
                found.append(dict(phase=phase,charge=charge,anchor_raw=anchor))
        assert len(found)==1;descriptors.append(found[0])
    coarse=[]
    for i,x in enumerate(v):
        z=i+x;period,residue=divmod(z,R)
        coarse.append((period*R+2*h if h<=residue<3*h else z)-i)
    differences=[coarse[i]-18-coarse[(i+18)%R] for i in range(R)]
    mixed=[c for c in range(h) if min(differences[c::h])<0<max(differences[c::h])]
    assert mixed==[3]
    _,fee=execute(v,[18]);assert fee==4
    fixed,prefix_fee=execute(v,prefix);assert fixed==v and prefix_fee==0
    return dict(status='PASS',state=v,held=prefix+[R,27],uniform_shape=shape,
                actual_fourcycle_descriptors=descriptors,coarsened_comparison_differences=differences,
                mixed_sign_h_orbits=mixed,gap18_moves=fee,
                scope='Not reachable from the canonical original by this prefix; refutes only uniform local shape plus anchor-quarter plus full held closure as a sufficient weak-sign-coherence condition')


def anchor_lift_audit():
    counts=dict(inverse_rank_identities=0,two_value_comparisons=0,
                adaptive_reference_macro_entries=0,token_residue_checks=0,
                nondivisible_inert_requests=0)
    for j in range(2,6):
        v=canonical_bulk_source(j);R=len(v);h=R//4;q=3**(j-1);Q=3*q
        P=[(Q+2)*h+Q*u for u in range(h)]
        reverse={P[u]%h:u for u in range(h)}
        for u in range(h):
            for d in range(4):
                label=u+d*h;pos=P[u]-3*q*(3-d)*h
                assert pos+v[pos%R]==label
                counts['inverse_rank_identities']+=1
            for g in range(1,3*R):
                target=reverse[(P[u]+g)%h]
                w=(g-P[target]+P[u])//h;e=(-pow(3*q,-1,4)*w)%4
                A=target-u+h*(w+(3*q-1)*e)
                for t in range(4):
                    pos=P[u]-3*q*t*h;label=3*h+u-t*h
                    actual=pos+g+v[(pos+g)%R]-label
                    assert actual==A-(4*(3*q-1)*h if t+e>=4 else 0)
                    counts['two_value_comparisons']+=1
        L=R.bit_length()-1;threshold=11*(R//2)**2
        request=sorted([(core*4**a*9**b,core*2**a*3**b,core,a,b)
                        for core in (1,5,11) for a in range(L) for b in range(j)
                        if 9*core*4**a*9**b>threshold],reverse=True)
        current_q=None
        for _,g,core,a,b in request:
            if core==5 and a==L-2:
                current_q=3**b
                if current_q>=3:
                    for i,x in enumerate(v):
                        label=i+x;n=label//R
                        assert (i-R*(n-(Q-1)//2))%current_q==0
                        counts['token_residue_checks']+=1
                    counts['adaptive_reference_macro_entries']+=1
            mask=[v[i]>g+v[(i+g)%R] for i in range(R)]
            main=(core==5 and a==L-2)or(core==1 and a in(L-1,L-2))
            out,fee=execute(v,[g])
            if current_q and current_q>=3 and g%current_q:
                assert fee==0
                counts['nondivisible_inert_requests']+=1
            if main or all(mask[i]==mask[(i+h)%R] for i in range(R)):
                v=out
            if core==1 and a==L-2:current_q=None
    counter=[-3,-3,17,37,1,1,-7,41,17,17,-3,17,21,21,13,21]
    R=16;q=3
    P=[]
    for label in range(12,16):
        i=next(i for i,x in enumerate(counter) if(i+x)%R==label)
        P.append(i+label-(i+counter[i]))
    assert P==[-5,16,17,22] and [p%q for p in P]==[1,1,2,1]
    return dict(status='PASS',counts=counts,
                excluded_counterexample_anchor_positions=P,required_mod3=2,
                scope='Exact lifted-anchor state and actual-prefix token congruence; sufficiency for all interleaver weak signs still unproved')


def staged_anchor_audit():
    counts=dict(actual_states_reconstructed=0,actual_key_comparisons=0,
                size_independent_sign_checks=0,wholecycle_anchor_updates=0,
                active_macros=0)
    for j in range(2,7):
        v=canonical_bulk_source(j);R=len(v);h=R//4;L=R.bit_length()-1
        cutoff=11*(R//2)**2
        requests=sorted([(c*4**a*9**b,c*2**a*3**b,c,a,b)
                         for c in (1,5,11) for a in range(L) for b in range(j)
                         if 9*c*4**a*9**b>cutoff],reverse=True)
        q=3**(j-1);stage=0
        def extract():
            inverse={ (i+x)%R:(i,x) for i,x in enumerate(v) }
            return [inverse[3*h+u][0]+(3*h+u)-(sum(inverse[3*h+u])) for u in range(h)]
        for _,g,c,a,b in requests:
            if q<3:break
            P=extract();assert anchor_state_displacements(P,q,stage)==v
            counts['actual_states_reconstructed']+=1
            rows=anchor_gap_differences(P,q,stage,g)
            offsets=ANCHOR_QUARTER_OFFSETS[stage]
            for u in range(h):
                for d in range(4):
                    physical=P[u]+q*h*offsets[d];label=u+d*h
                    assert rows[u][d]==physical+g+v[(physical+g)%R]-label
                    counts['actual_key_comparisons']+=1
            mask=[v[i]>g+v[(i+g)%R] for i in range(R)]
            main=(c==5 and a==L-2 and 3**b==q) or(c==1 and a in(L-1,L-2) and 3**b==q)
            coherent=all(all((x<0)==(row[0]<0) for x in row) for row in rows)
            assert coherent==all(mask[i]==mask[(i+h)%R] for i in range(R))
            if g%q==0:
                assert all((p-2*h)%q==0 for p in P)
                B=[(p-2*h)//q for p in P]
                for qq in (q+4,q+8):
                    newP=[2*h+qq*x for x in B]
                    other=anchor_gap_differences(newP,qq,stage,(g//q)*qq)
                    assert [[x<0 for x in row] for row in other]==[[x<0 for x in row] for row in rows]
                    counts['size_independent_sign_checks']+=R
            out,paid=execute(v,[g])
            if main:
                assert g==((5,2,1)[stage])*q*h
                v=out;newP=extract()
                shift=(-5,2,0)[stage]*q*h
                assert newP==[p+shift for p in P]
                stage+=1
                if stage==3:q//=3;stage=0;counts['active_macros']+=1
            elif coherent:
                backward=anchor_gap_differences(P,q,stage,-g)
                expected=[p+(g if rows[u][3]<0 else -g if backward[u][3]>0 else 0) for u,p in enumerate(P)]
                v=out;assert extract()==expected
                counts['wholecycle_anchor_updates']+=1
    return dict(status='PASS',counts=counts,
                scope='Exact three-stage lifted-anchor transition on adaptive uniform reference; canonical actual/reference transfer not proved')


def fixed_skip_top_column_audit():
    counts=dict(canonical_sources=0,common_passes=0,skipped_passes=0,
                skipped_inverted_pairs=0,coarse_key_identities=0,
                top_perfect_passes=0,anchor_mod3_checks=0,symbolic_sign_checks=0)
    # This finite table certifies all k in3Z via k->k+12, which adds12q.
    for S in ANCHOR_QUARTER_OFFSETS:
        for k in (0,3,6,9):
            for d in range(4):
                e=next(e for e in range(4) if(k-S[e]+S[d])%4==0)
                n=(k-S[e]+S[d])//4
                assert n>=0 and 12*n+e-d >= (1 if k else 0)
                if k==0:assert n==0 and e==d
                counts['symbolic_sign_checks']+=1
    S=ANCHOR_QUARTER_OFFSETS[2]
    exceptional=[]
    for d in range(4):
        e=next(e for e in range(4) if(1-S[e]+S[d])%4==0)
        n=(1-S[e]+S[d])//4;exceptional.append((e,n))
    assert exceptional==[(2,0),(3,0),(1,0),(0,1)]
    for j in range(2,8):
        ref=canonical_bulk_source(j);actual=ref[:];R=len(ref);h=R//4;L=R.bit_length()-1
        cutoff=11*(R//2)**2;q=3**(j-1);stage=0
        request=sorted([(c*4**a*9**b,c*2**a*3**b,c,a,b)
                        for c in (1,5,11) for a in range(L) for b in range(j)
                        if 9*c*4**a*9**b>cutoff],reverse=True)
        def flat(y):
            block,residue=divmod(y,R)
            return block*R+2*h if h<=residue<3*h else y
        for _,g,c,a,b in request:
            if q<3:break
            inverse={(i+x)%R:(i,x) for i,x in enumerate(ref)}
            anchors=[3*h+u-inverse[3*h+u][1] for u in range(h)]
            assert anchor_state_displacements(anchors,q,stage)==ref
            required=(2*h-5*q*h)% (3*q) if stage==1 else 2*h%(3*q)
            assert all(p%(3*q)==required for p in anchors)
            counts['anchor_mod3_checks']+=h
            main=(c==5 and a==L-2 and 3**b==q)or(c==1 and a in(L-1,L-2) and 3**b==q)
            mask=[ref[i]>g+ref[(i+g)%R] for i in range(R)]
            out,w=execute(ref,[g])
            skip=stage==2 and 2*g in(5*q*h,11*q*h)
            if skip:
                predecessor=g-q*h
                assert all(ref[i]<predecessor+ref[(i+predecessor)%R] for i in range(R))
                for i in range(R):
                    if mask[i]:
                        assert flat(i+ref[i])==flat(i+g+ref[(i+g)%R])
                        counts['skipped_inverted_pairs']+=1
                counts['skipped_passes']+=1
            else:
                if not main and g%(3*q)==0:
                    assert all(mask[i]==mask[(i+h)%R] for i in range(R))
                ref=out;counts['common_passes']+=1
            actual,actual_fee=execute(actual,[g])
            assert all(flat(i+ref[i])==flat(i+actual[i]) for i in range(R))
            counts['coarse_key_identities']+=R
            if main:
                assert g==(5,2,1)[stage]*q*h and w==(R//4,R//2,R//4)[stage]
                if stage==1:
                    assert actual_fee==R//2
                    counts['top_perfect_passes']+=1
                stage+=1
                if stage==3:q//=3;stage=0
        counts['canonical_sources']+=1
    return dict(status='PASS',counts=counts,
                scope='Fixed skipped two requests per macro; analytic all-parameter coupling proves only top column R(j-1)/2, not quadratic diagonal')


def complete_affine_gap(v,g):
    """Independent all-inversion destination oracle, including nonmatching passes."""
    R=len(v);bound=(max(v)-min(v))//g+1
    larger=[0]*R;smaller=[0]*R;fee=0
    for i in range(R):
        for k in range(1,bound+1):
            if v[i]>k*g+v[(i+k*g)%R]:smaller[i]+=1;fee+=1
            if -k*g+v[(i-k*g)%R]>v[i]:larger[i]+=1
    out=[None]*R
    for i in range(R):
        destination=i+g*(smaller[i]-larger[i])
        assert out[destination%R] is None
        out[destination%R]=i+v[i]-destination
    assert all(out[i]<g+out[(i+g)%R] for i in range(R))
    return out,fee


def second_column_quotient_audit():
    import random
    rng=random.Random(90263)
    counts=dict(arbitrary_nonmatching_quotients=0,inverse_dilations=0,
                chronological_sources=0,per_binary_column_fee_equalities=0,
                endpoint_inverse_keys=0,strict_surviving_pairs=0,second_column_passes=0)
    for h in (2,4,8):
        for q in (3,5):
            for stage in range(3):
                labels=list(range(h));rng.shuffle(labels)
                C=[labels[u]+h*rng.randrange(-1,2) for u in range(h)]
                small=[None]*h
                for u,p in enumerate(C):small[p%h]=u-p
                P=[2*h+3*q*x for x in C]
                big=anchor_state_displacements(P,q,stage)
                for d in (1,2,3):
                    big_out,W=complete_affine_gap(big,3*q*d)
                    small_out,w=complete_affine_gap(small,d)
                    assert W==4*w
                    newC=[None]*h
                    for i,x in enumerate(small_out):
                        u=(i+x)%h;newC[u]=u-x
                    expected=anchor_state_displacements([2*h+3*q*x for x in newC],q,stage)
                    assert expected==big_out
                    counts['arbitrary_nonmatching_quotients']+=1
                    for n in (3,5):
                        lifted=[None]*h
                        for u,p in enumerate(C):lifted[n*p%h]=u-n*p
                        lift_out,fee=complete_affine_gap(lifted,n*d)
                        answer=[None]*h
                        for u,p in enumerate(newC):answer[n*p%h]=u-n*p
                        assert fee==w and lift_out==answer
                        counts['inverse_dilations']+=1
    for j in range(3,8):
        ref=canonical_bulk_source(j);actual=ref[:];R=len(ref);h=R//4;L=R.bit_length()-1
        q=3**(j-1);stage=0;reference_fees={};actual_column=0
        request=sorted([(c*4**a*9**b,c*2**a*3**b,c,a,b)
                        for c in (1,5,11) for a in range(L) for b in range(j)],reverse=True)
        def flat(y):
            n,u=divmod(y,R);return R*n+2*h if h<=u<3*h else y
        for _,g,c,a,b in request:
            main=(c==5 and a==L-2 and 3**b==q)or(c==1 and a in(L-1,L-2) and 3**b==q)
            skip=stage==2 and 2*g in(5*q*h,11*q*h)
            old=ref[:];out,w=execute(ref,[g]);actual,wa=execute(actual,[g])
            if not skip:
                ref=out
                if not main:reference_fees[a]=reference_fees.get(a,0)+w
                if c==1 and a==L-3:
                    selected=[i for i in range(R) if old[i]>g+old[(i+g)%R]]
                    survived=sum(flat(i+old[i])>flat(i+g+old[(i+g)%R]) for i in selected)
                    assert survived>=len(selected)//2 and wa>=survived
                    counts['strict_surviving_pairs']+=survived
                    counts['second_column_passes']+=1;actual_column+=wa
            assert all(flat(i+ref[i])==flat(i+actual[i]) for i in range(R))
            if main:
                stage+=1
                if stage==3:q//=3;stage=0
            if q==1:break
        K=3**(j-1)
        small=[(K-1)//2*(h-2*((pow(K,-1,h)*i)%h)) for i in range(h)]
        small_request=sorted([(c*4**a*9**b,c*2**a*3**b,c,a,b)
                              for c in (1,5,11) for a in range(L-2) for b in range(j-1)
                              if c*4**a*9**b>h*h],reverse=True)
        small_fees={}
        for _,g,c,a,b in small_request:
            small,w=execute(small,[g]);small_fees[a]=small_fees.get(a,0)+w
        assert reference_fees.get(L-3,0)==2*h*(j-2)
        assert actual_column>=h*(j-2)
        for a in range(L-2):
            assert reference_fees.get(a,0)==4*small_fees.get(a,0)
            counts['per_binary_column_fee_equalities']+=1
        inverse={(i+x)%R:(i,x) for i,x in enumerate(ref)}
        P=[3*h+u-inverse[3*h+u][1] for u in range(h)]
        D=[(p-2*h)//3 for p in P]
        for i,x in enumerate(small):
            u=(i+x)%h
            assert D[u]==u-x+h
            counts['endpoint_inverse_keys']+=1
        counts['chronological_sources']+=1
    return dict(status='PASS',counts=counts,
                scope='Exact virtual quotient and chronological smaller-source alignment; proves a second distinct physical column only, no summed quadratic lower')


def two_exception_symbolic_audit():
    saved=json.loads(Path('scratch_root_oct28_rough_cutoff_transducer_two_exception_shuffle.json').read_text())
    counts=dict(branches=0,affine_comparisons=0,affine_parent_inequalities=0,
                common_masks=0,terminal_label_maps=0)
    expected=[]
    for core in (1,5,11):
        for a in range(5):
            for t in (-1,0,1):
                factor=Fraction(3)**t
                if core*4**a*factor**2>=80:
                    expected.append((core*4**a*factor**2,core*2**a*factor,core,a,t))
    expected.sort(reverse=True)
    assert len(expected)==21
    mapping=list(range(16));mapping[4:12]=[4,8,5,9,6,10,7,11]
    assert saved['stable_actual_to_reference_packet_map']==mapping
    for branch in saved['branches']:
        rho=branch['q_mod96'];I=pow(9*rho,-1,32)
        states=[[(Fraction(9*(16-I*i%32)),Fraction(-16+I*i%32)) for i in range(32)] for _ in range(2)]
        assert len(branch['rows'])==21
        for row,(_,g,core,a,t) in zip(branch['rows'],expected):
            assert (Fraction(*row['gap']),row['core'],row['a'],row['relative_ternary'])==(g,core,a,t)
            skip=core in(5,11) and a==2 and t in(0,1)
            assert skip==row['skip']
            allstarts=[]
            for side,field in enumerate(('actual','reference')):
                state=states[side];record=row[field];shift=int(g*rho)%32
                for parent in(2*g,3*g):
                    offset=int(parent*rho)%32
                    for i in range(32):
                        k=(i+offset)%32;A=parent+state[k][0]-state[i][0];B=state[k][1]-state[i][1]
                        assert A>=0 and A*rho+B>0
                        counts['affine_parent_inequalities']+=1
                starts=[]
                for i in range(32):
                    k=(i+shift)%32;A=state[i][0]-state[k][0]-g;B=state[i][1]-state[k][1]
                    assert record['signs'][i]==[[A.numerator,A.denominator],[B.numerator,B.denominator]]
                    assert A*rho+B!=0
                    if A*rho+B>0:assert A>=0;starts.append(i)
                    else:assert A<=0
                    counts['affine_comparisons']+=1
                assert starts==record['starts']
                old=state[:];out=state[:]
                for i in starts:
                    k=(i+shift)%32;out[i]=(old[k][0]+g,old[k][1]);out[k]=(old[i][0]-g,old[i][1])
                assert record['output']==[[[A.numerator,A.denominator],[B.numerator,B.denominator]] for A,B in out]
                if not(side==1 and skip):states[side]=out
                allstarts.append(starts)
            if not skip:assert allstarts[0]==allstarts[1];counts['common_masks']+=1
        for i,(x,y) in enumerate(zip(*states)):
            assert x[0]==y[0] and (96*x[0]).denominator==1 and int(96*x[0])%32==0
            a=int(x[0]*rho+x[1]+i);b=int(y[0]*rho+y[1]+i)
            assert b==32*(a//32)+2*mapping[(a%32)//2]+a%2
            counts['terminal_label_maps']+=1
        counts['branches']+=1
    return dict(status='PASS',counts=counts,
                scope='All q in8 residue classes modulo96 through second exception; later persistence proved separately')


def weighted_priority_stability_audit():
    saved=json.loads(Path('scratch_root_oct28_rough_cutoff_transducer_weight_stability.json').read_text())
    lo,hi=Fraction(44,45),Fraction(81,80)
    assert saved['open_interval']==[[44,45],[81,80]]
    # Independent explicit affine boundary chain, rather than generator search.
    chain=[(0,Fraction(9)),(0,Fraction(99,16)),(5,0),(0,Fraction(44,9)),
           (0,4),(Fraction(45,16),0),(0,Fraction(11,4)),(0,Fraction(9,4)),
           (Fraction(20,9),0),(0,Fraction(99,64)),(Fraction(5,4),0),
           (0,Fraction(11,9)),(0,1)]
    signs=0
    for (a,b),(c,d) in zip(chain,chain[1:]):
        assert (a-c)*lo+b-d>=0 and (a-c)*hi+b-d>=0
        assert a+b>c+d
        signs+=2
    assert Fraction(44,81)<1 and Fraction(99,256)<1
    source_certificate=json.loads(Path('scratch_root_oct28_rough_cutoff_transducer_two_exception_shuffle.json').read_text())
    firstrows=source_certificate['branches'][0]['rows']
    assert [(x['core'],x['a'],x['relative_ternary']) for x in saved['initial_packet_prefix']]==[
           (x['core'],x['a'],x['relative_ternary']) for x in firstrows]
    def pr(c,a,t,lam):return Fraction(c)*Fraction(4)**a*Fraction(9)**t*(lam if c==5 else 1)
    catalog=[(c,a,t) for c in(1,5,11) for a in range(5) for t in(-2,-1,0,1)]
    expected=[(x['core'],x['a'],x['relative_ternary']) for x in firstrows]
    for left,right in zip(expected,expected[1:]):
        assert all(pr(*left,z)>=pr(*right,z) for z in(lo,hi))
        assert pr(*left,Fraction(1))>pr(*right,Fraction(1));signs+=2
    for item in catalog:
        if item not in expected:
            assert all(pr(*item,z)<=80*z for z in(lo,hi));signs+=2
    # Full schedule order really can change inside the certified neighborhood.
    crossing=Fraction(2**34,5*3**20)
    assert lo<crossing<hi and Fraction(49,50)<crossing<1
    assert 5*Fraction(49,50)*3**20<2**34<5*3**20
    cases=0;selected=0;literal_passes=0;different_orders=0;coarse_checks=0
    for j in range(3,9):
        base=canonical_bulk_source(j);R=len(base);L=R.bit_length()-1;h=R//4
        cutoff=Fraction(11*R*R,36)
        base_order=sorted([(Fraction(c*4**a*9**b),c*2**a*3**b,c,a,b)
                          for c in(1,5,11) for a in range(L) for b in range(j)
                          if c*4**a*9**b>cutoff],reverse=True)
        for lam in(lo+Fraction(1,100000),Fraction(1),hi-Fraction(1,100000)):
            request=sorted([(pr(c,a,b,lam),c*2**a*3**b,c,a,b)
                            for c in(1,5,11) for a in range(L) for b in range(j)
                            if pr(c,a,b,lam)>cutoff],reverse=True)
            different_orders+=int([x[1] for x in request]!=[x[1] for x in base_order])
            actual=base[:];reference=base[:];q=3**(j-1);stage=0;fees={}
            def flat(y):
                n,t=divmod(y,R);return R*n+2*h if h<=t<3*h else y
            for _,g,c,a,b in request:
                mask=[actual[i]>g+actual[(i+g)%R] for i in range(R)]
                refmask=[reference[i]>g+reference[(i+g)%R] for i in range(R)]
                omit=q>=3 and stage==2 and 2*g in(5*q*h,11*q*h)
                actual,w=execute(actual,[g]);fees[a,b,c]=w;literal_passes+=1
                if not omit:
                    reference,_=execute(reference,[g])
                    if q>=3:assert mask==refmask
                if q>=3:
                    assert all(flat(i+actual[i])==flat(i+reference[i]) for i in range(R))
                    coarse_checks+=R
                main=q>=3 and 3**b==q and ((c==5 and a==L-2)or(c==1 and a in(L-1,L-2)))
                if main:
                    assert g==(5,2,1)[stage]*q*h
                    stage+=1
                    if stage==3:q//=3;stage=0
            depth=min((j-2)//4,(L-5)//2)
            for d in range(depth+1):
                for b in range(d+1,j-d):
                    assert fees[L-1-2*d,b+d,1]==R//2;selected+=1
            cases+=1
    return dict(status='PASS',open_interval=[[44,45],[81,80]],
                exact_affine_endpoint_checks=signs,literal_cases=cases,literal_passes=literal_passes,
                selected_smooth_passes=selected,coarse_key_equalities=coarse_checks,
                perturbed_orders_different_from_lambda1=different_orders,
                explicit_order_crossing=dict(smooth_gap=2**17,core5_gap=5*3**10,
                                             crossing=[crossing.numerator,crossing.denominator],
                                             comparison_parameters=[[49,50],[1,1]]),
                scope='Analytic finite critical-window certificate plus literal real-history calibration; arbitrary higher9q order not assumed equal')


def weight_two_boundary_audit():
    cert=json.loads(Path('scratch_root_oct28_rough_cutoff_transducer_weight_two_boundary.json').read_text())
    counts=dict(branches=0,strict_affine_comparisons=0,actual_parent_inequalities=0,
                canonical_comparisons=0,literal_passes=0)
    request=sorted([((2*c if c==5 else c)*4**a*Fraction(9)**t,c*2**a*Fraction(3)**t,c,a,t)
                    for c in(1,5,11) for a in range(5) for t in(-2,-1,0,1)
                    if (2*c if c==5 else c)*4**a*Fraction(9)**t>=144],reverse=True)
    assert len(request)==20
    for branch in cert['branches']:
        rho=branch['q_mod96'];I=pow(9*rho,-1,32)
        state=[(Fraction(9*(16-I*i%32)),Fraction(-16+I*i%32)) for i in range(32)]
        assert len(branch['rows'])==20
        for row,(_,g,c,a,t) in zip(branch['rows'],request):
            assert (row['core'],row['a'],row['t'],Fraction(*row['gap']))==(c,a,t,g)
            for parent in(2*g,3*g):
                off=int(parent*rho)%32
                for i in range(32):
                    k=(i+off)%32;A=parent+state[k][0]-state[i][0];B=state[k][1]-state[i][1]
                    assert A>=0 and A*rho+B>0;counts['actual_parent_inequalities']+=1
            off=int(g*rho)%32;starts=[]
            for i in range(32):
                k=(i+off)%32;A=state[i][0]-state[k][0]-g;B=state[i][1]-state[k][1]
                assert row['signs'][i]==[[A.numerator,A.denominator],[B.numerator,B.denominator]]
                assert A*rho+B!=0
                if A*rho+B>0:assert A>=0;starts.append(i)
                else:assert A<=0
                counts['strict_affine_comparisons']+=1
            assert starts==row['starts'];old=state[:]
            for i in starts:
                k=(i+off)%32;state[i]=(old[k][0]+g,old[k][1]);state[k]=(old[i][0]-g,old[i][1])
            assert row['output']==[[[A.numerator,A.denominator],[B.numerator,B.denominator]] for A,B in state]
        assert len(branch['rows'][-1]['starts'])==8
        assert next(len(row['starts']) for row in branch['rows'] if(row['core'],row['a'],row['t'])==(5,1,1))==6
        counts['branches']+=1
    summaries=[]
    for j in range(3,9):
        original=canonical_bulk_source(j);R=len(original);L=R.bit_length()-1;cutoff=Fraction(11*R*R,36)
        row=dict(j=j,R=R,measurements=[])
        for lam in(Fraction(1),Fraction(5,4),Fraction(2)):
            request=sorted([(Fraction(c)*4**a*9**b*(lam if c==5 else 1),c*2**a*3**b,c,a,b)
                            for c in(1,5,11) for a in range(L) for b in range(j)
                            if Fraction(c)*4**a*9**b*(lam if c==5 else 1)>cutoff],reverse=True)
            v=original[:];W=0;target=None;minimum=Fraction(1);core11=0
            for _,g,c,a,b in request:
                v,w=execute(v,[g]);W+=w;counts['literal_passes']+=1
                if(c,a,b)==(1,L-3,j-1):target=w
                if c==1 and(L-1-a)%2==0:minimum=min(minimum,Fraction(w,R))
                if c==11:core11+=w
            assert target==R//(4 if lam==2 else 2)
            row['measurements'].append(dict(lambda_value=[lam.numerator,lam.denominator],
                 prefix_moves=W,target_pass_moves=target,minimum_chosen_pass_density=[minimum.numerator,minimum.denominator],
                 core11_moves=core11))
            counts['canonical_comparisons']+=1
        summaries.append(row)
    return dict(status='PASS',counts=counts,finite_same_source_profiles=summaries,
                scope='All-parameter named-pass loss certified symbolically; finite total profiles neither prove a quadratic lower nor an improved upper for lambda2')


def weight_two_paid_band_audit():
    counts=dict(actual_band_histories=0,direct_original_fee_equalities=0,
                direct_original_state_equalities=0,residue_edge_inequalities=0,
                lifted_token_congruences=0)
    rows=[]
    for L in range(2,9):
        R=1<<L;P=11*(R//2)**2;band=weighted_cutoff_band(L)
        g=5*R//4;assert g in band
        v=[0]*R;prefix=0
        for j in range(1,9):
            lifted=inverse_dilation_lift(v);current=lifted[:];moved=set();fee=0;rough_fee=0
            positions=[None]*R
            for i,x in enumerate(lifted):
                y=i+x;positions[y%R]=i+y%R-y
            assert len({p%3 for p in positions})==1
            counts['lifted_token_congruences']+=R
            for hgap in band:
                starts=[i for i in range(R) if current[i]>hgap+current[(i+hgap)%R]]
                if hgap%3:
                    for i in starts:
                        moved.add((i+current[i])%R)
                        moved.add((i+hgap+current[(i+hgap)%R])%R)
                current,w=execute(current,[hgap]);fee+=w
                if hgap%3:rough_fee+=w
            v=current;prefix+=fee
            assert all(v[i]<g+v[(i+g)%R] for i in range(R))
            carry_sum=0;good=0
            for i in range(R):
                left=i+v[i];right=i+g+v[(i+g)%R]
                u=left%R;z=right%R;ell=(right-left-z+u)//R
                assert ell>=0
                if u not in moved and z not in moved:
                    assert ell%3==2 and ell>=2;good+=1
                carry_sum+=ell;counts['residue_edge_inequalities']+=1
            assert carry_sum==g and good>=R-2*len(moved)
            assert len(moved)<=2*rough_fee and 32*rough_fee>=3*R
            # Direct normalized canonical original, with all earlier priorities.
            Q=3**j;original=[None]*R
            for u in range(R):
                pos=Q*u-(Q-1)*(R-1)//2;original[pos%R]=u-pos
            request=sorted([((10 if c==5 else c)*4**a*9**b,c*2**a*3**b)
                            for c in(1,5,11) for a in range(L) for b in range(j)
                            if 9*(10 if c==5 else c)*4**a*9**b>P],reverse=True)
            direct,direct_fee=execute(original,[gap for _,gap in request])
            assert direct==v and direct_fee==prefix
            counts['direct_original_state_equalities']+=1
            counts['direct_original_fee_equalities']+=1
            counts['actual_band_histories']+=1
            rows.append(dict(L=L,j=j,R=R,band_moves=fee,cumulative_moves=prefix,
                             nonmultiple_of_three_moves=rough_fee,
                             moved_numeric_residue_classes=len(moved),untouched_endpoint_edges=good))
    return dict(status='PASS',counts=counts,rows=rows,
                scope='Exact pending-bottom paid recurrence and all-size per-band lower3R/32; no uniform quadratic-in-L,j lower proved')


def weight_two_pending_pipeline_audit():
    T=(-9,-3,-6,0)
    steps=((5,(1,2,-1,0),-5),(3,(1,-1,2,0),-5),(2,(-3,-1,-2,0),-3))
    counts=dict(affine_parent_inequalities=0,strict_comparison_signs=0,
                stage_inverse_key_equalities=0,wholecycle_translate_checks=0)
    certificate=[]
    for rho in(1,3):
        state=[None]*4
        for d,t in enumerate(T):state[rho*t%4]=(Fraction(-t),Fraction(d))
        rows=[]
        for gap,S,anchor_shift in steps:
            for parent in(2*gap,3*gap):
                for i in range(4):
                    k=(i+parent*rho)%4;A=parent+state[k][0]-state[i][0];B=state[k][1]-state[i][1]
                    assert A>=0 and A*rho+B>0
                    counts['affine_parent_inequalities']+=1
            starts=[];signs=[]
            for i in range(4):
                k=(i+gap*rho)%4;A=state[i][0]-state[k][0]-gap;B=state[i][1]-state[k][1]
                value=A*rho+B;assert value!=0
                assert A>=0 if value>0 else A<=0
                if value>0:starts.append(i)
                signs.append([[A.numerator,A.denominator],[B.numerator,B.denominator]])
                counts['strict_comparison_signs']+=1
            assert len(starts)==(2 if gap==2 else 1)
            old=state[:]
            for i in starts:
                k=(i+gap*rho)%4;state[i]=(old[k][0]+gap,old[k][1]);state[k]=(old[i][0]-gap,old[i][1])
            expected=[None]*4
            for d,t in enumerate(S):
                pos=anchor_shift+t;expected[rho*pos%4]=(Fraction(-pos),Fraction(d))
            assert state==expected
            counts['stage_inverse_key_equalities']+=4
            rows.append(dict(gap_over_rh=gap,output_offsets=S,anchor_shift_over_rh=anchor_shift,
                             starts=starts,affine_comparison_signs=signs))
        certificate.append(dict(r_mod4=rho,steps=rows))
    # SC differs essentially from old SA/SB: k3 mixes signs, k9Z never does.
    S=(1,2,-1,0)
    for r in(1,3,5,9):
        row=[]
        for d in range(4):
            e=next(e for e in range(4)if(3-S[e]+S[d])%4==0)
            n=(3-S[e]+S[d])//4;row.append(4*r*n+e-d)
        assert row==[4*r+3,4*r-1,-1,4*r-1]
        for k in(-27,-18,-9,0,9,18,27):
            values=[]
            for d in range(4):
                e=next(e for e in range(4)if(k-S[e]+S[d])%4==0)
                values.append(r*(k-S[e]+S[d])+e-d)
            assert all(x>0 for x in values)if k>0 else all(x<0 for x in values)if k<0 else values==[0]*4
            counts['wholecycle_translate_checks']+=1
    return dict(status='PASS',counts=counts,symbolic_branches=certificate,
                new_pending_stage=(1,2,-1,0),k3_comparison_vector='(4r+3,4r-1,-1,4r-1)',
                scope='Exact contiguous overlapping pipeline and conditional9r interleaver coherence; full mixed history and multiscale lower not yet proved')


def weight_two_reference_base_audit():
    certificates=[]
    for R in(16,32):
        L=R.bit_length()-1;h=R//4;band=weighted_cutoff_band(L)
        def omit(g):
            a=(g&-g).bit_length()-1;core=g>>a
            while core%3==0:core//=3
            return a==L-3 and core in(5,11)
        def flat(y):
            n,u=divmod(y,R);return R*n+2*h if h<=u<3*h else y
        actual=[0]*R;reference=actual[:];seen={};states=[];transitions=[]
        while(tuple(actual),tuple(reference))not in seen:
            assert len(states)<100
            seen[tuple(actual),tuple(reference)]=len(states)
            states.append(dict(actual=actual[:],reference=reference[:]))
            actual=inverse_dilation_lift(actual);reference=inverse_dilation_lift(reference)
            assert sum(actual)==sum(reference)==0
            assert all(flat(i+actual[i])==flat(i+reference[i]) for i in range(R))
            rows=[]
            for g in band:
                actual,w=execute(actual,[g]);ref_fee=0
                if not omit(g):reference,ref_fee=execute(reference,[g])
                assert all(flat(i+actual[i])==flat(i+reference[i]) for i in range(R))
                rows.append(dict(gap=g,omitted=omit(g),actual_moves=w,reference_moves=ref_fee,
                                 actual_output=actual[:],reference_output=reference[:]))
            transitions.append(rows)
        start=seen[tuple(actual),tuple(reference)];period=len(states)-start
        assert (start,period)==((2,2)if R==16 else(4,4))
        assert actual==states[start]['actual'] and reference==states[start]['reference']
        # Independent direct originals for every state in the finite certificate.
        for j in range(1,len(states)+2):
            Q=3**j;direct=[None]*R
            for u in range(R):
                pos=Q*u-(Q-1)*(R-1)//2;direct[pos%R]=u-pos
            direct_ref=direct[:];P=11*(R//2)**2
            request=sorted([((10 if c==5 else c)*4**a*9**b,c*2**a*3**b)
                            for c in(1,5,11) for a in range(L) for b in range(j)
                            if 9*(10 if c==5 else c)*4**a*9**b>P],reverse=True)
            for _,g in request:
                direct,_=execute(direct,[g])
                if not omit(g):direct_ref,_=execute(direct_ref,[g])
                assert all(flat(i+direct[i])==flat(i+direct_ref[i]) for i in range(R))
            index=j if j<len(states) else start+(j-start)%period
            assert direct==states[index]['actual'] and direct_ref==states[index]['reference']
        certificates.append(dict(R=R,band=band,preperiod=start,period=period,
                                 states=states,transitions=transitions))
    # First failed ordinary affine original at period8; no arbitrary entry used.
    R=8;Q=27;original=[13*(R-2*((pow(Q,-1,R)*i)%R)) for i in range(R)]
    prefix=[396,180,198,90,132,60,36,99,45,66,30,18,44,20,12,33,15]
    actual=original[:];reference=original[:];fees=[0,0]
    def flat8(y):
        n,u=divmod(y,8);return 8*n+4 if 2<=u<6 else y
    for g in prefix:
        actual,w=execute(actual,[g]);fees[0]+=w
        core=g
        while core%3==0:core//=3
        omit=core in(5,11)
        if not omit:reference,w=execute(reference,[g]);fees[1]+=w
        if g!=15:assert all(flat8(i+actual[i])==flat8(i+reference[i]) for i in range(R))
    assert fees==[19,14]
    assert actual==[12,5,19,7,21,14,9,17]
    assert reference==[32,4,20,6,22,-6,30,-4]
    assert flat8(actual[0])==12 and flat8(reference[0])==32
    return dict(status='PASS',full_integer_pair_cycle_certificates=certificates,
                actual_R8_counterexample=dict(original=original,prefix=prefix,actual=actual,reference=reference,
                                             prefix_moves=fees,first_failure_gap=15),
                scope='Full paired state cycles certify all-height coarse coupling only at R16/32; R8 fails; larger-period induction remains a separate proof obligation')


def weight_two_safe_coarse_audit():
    counts=dict(sources=0,actual_passes=0,coarse_key_equalities=0,
                exact_reference_stage_keys=0,omitted_core11_inert=0,
                omitted_core5_central_pairs=0,actual_top_perfect_passes=0)
    profiles=[]
    for L in range(4,9):
        R=1<<L;h=R//4
        for j in range(1,7):
            Q=3**j;original=[(Q-1)//2*(R-2*((pow(Q,-1,R)*i)%R)) for i in range(R)]
            actual=original[:];reference=original[:];q=Q//3;stage='initial'
            requests=sorted([((10 if c==5 else c)*4**a*9**b,c*2**a*3**b,c,a,b)
                            for c in(1,5,11) for a in range(L) for b in range(j)
                            if (10 if c==5 else c)*4**a*9**b>10*h*h],reverse=True)
            W=Wref=0;topfee=0
            def flat(y):
                n,u=divmod(y,R);return n*R+2*h if h<=u<3*h else y
            for priority,g,c,a,b in requests:
                offsets={'initial':(-9,-6,-3,0),'A':(1,-1,2,0),
                         'B':(-3,-1,-2,0),'C':(1,2,-1,0)}[stage]
                inverse={(i+x)%R:(i,x) for i,x in enumerate(reference)}
                anchors=[3*h+u-inverse[3*h+u][1] for u in range(h)]
                reconstructed=[None]*R
                for u,p in enumerate(anchors):
                    for d,t in enumerate(offsets):
                        pos=p+q*h*t;assert reconstructed[pos%R] is None
                        reconstructed[pos%R]=u+d*h-pos
                assert reconstructed==reference
                counts['exact_reference_stage_keys']+=R
                required=9*q if stage=='C' else 3*q
                assert len({p%required for p in anchors})==1
                out,fee=execute(reference,[g])
                omit=c in(5,11) and a==L-3
                if omit:
                    assert stage=='B' and q==3**b
                    if c==11:
                        assert fee==0;counts['omitted_core11_inert']+=1
                    else:
                        for i in range(R):
                            if reference[i]>g+reference[(i+g)%R]:
                                assert flat(i+reference[i])==flat(i+g+reference[(i+g)%R])
                                counts['omitted_core5_central_pairs']+=1
                else:reference=out;Wref+=fee
                actual,paid=execute(actual,[g]);W+=paid
                assert all(flat(i+actual[i])==flat(i+reference[i]) for i in range(R))
                counts['coarse_key_equalities']+=R;counts['actual_passes']+=1
                if c==5 and a==L-2:
                    if stage=='initial':assert 3**b==q;stage='A'
                    else:assert stage=='B' and 3**b*3==q;q//=3;stage='C'
                    assert fee==R//4
                elif c==1 and a==L-2:
                    assert stage=='C' and 3**b==3*q;stage='A';assert fee==R//4
                elif c==1 and a==L-1:
                    assert stage=='A' and 3**b==q;stage='B';assert fee==R//2
                    assert paid==R//2;counts['actual_top_perfect_passes']+=1;topfee+=paid
            assert topfee==R*max(0,j-1)//2
            profiles.append(dict(L=L,j=j,R=R,actual_moves=W,reference_moves=Wref,top_column_moves=topfee))
            counts['sources']+=1
    return dict(status='PASS',counts=counts,profiles=profiles,
                scope='Literal checkpoint verification of safe-prefix period induction; confirms top column only, no lossless multicolumn claim')


def weight_two_signed_savings_audit():
    """Same original, actual entries, and reverse deletion of only later omissions."""
    j=6;original=canonical_bulk_source(j);R=len(original);L=R.bit_length()-1;h=R//4
    requests=sorted([((10 if c==5 else c)*4**a*9**b,c*2**a*3**b,c,a,b)
                     for c in(1,5,11) for a in range(L) for b in range(j)
                     if (10 if c==5 else c)*4**a*9**b>10*h*h],reverse=True)
    def omitted(item):return item[2] in(5,11) and item[3]==L-3
    state=original[:];actual_fee=0;omission_fee=0;ledger=[]
    for t,item in enumerate(requests):
        _,g,c,a,b=item;out,fee=execute(state,[g]);actual_fee+=fee
        if omitted(item):
            tail=[row[1] for row in requests[t+1:] if not omitted(row)]
            _,left=execute(state,tail);_,right=execute(out,tail)
            saving=left-right-fee;omission_fee+=fee
            ledger.append(dict(core=c,binary_exponent=a,ternary_exponent=b,gap=g,
                               actual_pass_moves=fee,retained_suffix_moves_before=left,
                               retained_suffix_moves_after=right,net_saving=saving,
                               retained_suffix=tail))
        state=out
    reference_word=[item[1] for item in requests if not omitted(item)]
    _,reference_fee=execute(original,reference_word)
    assert reference_fee-actual_fee==sum(row['net_saving'] for row in ledger)
    witness=next(row for row in ledger if(row['core'],row['ternary_exponent'])==(5,3))
    assert (witness['actual_pass_moves'],witness['net_saving'])==(128,464)
    assert witness['net_saving']*8==29*witness['actual_pass_moves']
    assert actual_fee==10320 and reference_fee==11584 and omission_fee==640
    assert reference_fee-actual_fee==1264
    return dict(status='PASS',j=j,R=R,safe_cutoff=10*h*h,actual_moves=actual_fee,
                reference_moves=reference_fee,actual_omitted_moves=omission_fee,
                total_signed_saving=reference_fee-actual_fee,reverse_deletion_ledger=ledger,
                disproved_local_coefficient=3,witness_ternary_exponent=3,
                scope='Exact periodic same-source accounting; local saving<=3*pass_moves is false, aggregate constant4 conjecture not proved')


def central_reciprocal_potential_audit():
    R=16;h=4;Q=27
    original=[13*(R-2*((pow(Q,-1,R)*i)%R)) for i in range(R)]
    prefix=[792,360,396,180,264,120,72,198,90,132,60,36,99,45,88,40,24,66,30]
    actual=original[:];reference=original[:]
    for g in prefix:
        actual,_=execute(actual,[g])
        core=g
        while core%2==0:core//=2
        while core%3==0:core//=3
        a=(g&-g).bit_length()-1
        if not(core in(5,11) and a==1):reference,_=execute(reference,[g])
    assert actual==[24,-5,8,18,31,2,12,29,7,16,-12,38,10,19,-3,14]
    assert reference==[27,-5,8,18,31,-1,12,34,7,15,-12,38,11,19,-8,14]
    def pairs(a,b):
        rho=[None]*R
        for i in range(R):
            x=i+a[i];y=i+b[i];assert x//R==y//R
            rho[x%R]=y%R
        assert all(rho[u]==u for u in list(range(h))+list(range(3*h,R)))
        weights={(u,v):Fraction(1,max(v-u,rho[u]-rho[v]))
                 for u in range(h,3*h) for v in range(u+1,3*h) if rho[u]>rho[v]}
        return rho,weights
    before_rho,before=pairs(actual,reference)
    aa,wa=execute(actual,[18]);rr,wr=execute(reference,[18])
    after_rho,after=pairs(aa,rr)
    assert (wa,wr)==(4,8) and (len(before),len(after))==(13,9)
    assert set(after)<=set(before)
    removed=set(before)-set(after)
    cancelled=sum((before[p] for p in removed),Fraction(0))
    repriced=sum((after[p]-before[p] for p in after),Fraction(0))
    assert cancelled==Fraction(7,5) and repriced==Fraction(8,5)
    assert sum(before.values())==Fraction(863,210) and sum(after.values())==Fraction(181,42)
    block_checks=[]
    for s in range(1,33):
        perm=list(range(s,2*s))+list(range(s))
        value=sum((Fraction(1,max(v-u,perm[u]-perm[v]))
                   for u in range(2*s) for v in range(u+1,2*s) if perm[u]>perm[v]),Fraction(0))
        formula=1+2*sum((Fraction(t,2*s-t) for t in range(1,s)),Fraction(0))
        assert value==formula and Fraction(s,2)<=value<=s
        block_checks.append(dict(s=s,potential=[value.numerator,value.denominator]))
    return dict(status='PASS',R=R,Q=Q,actual_prefix=prefix,target_gap=18,
                actual_entry=actual,reference_entry=reference,actual_moves=wa,reference_moves=wr,
                before_relative_permutation=before_rho,after_relative_permutation=after_rho,
                ordinary_discord_count=[len(before),len(after)],
                reciprocal_potential_before=[863,210],reciprocal_potential_after=[181,42],
                cancelled_pairs=[list(p) for p in sorted(removed)],cancelled_weight=[7,5],
                surviving_pair_repricing=[8,5],block_birth_formula_checks=block_checks,
                scope='The proposed central reciprocal-span potential has linear block-swap birth but increases on a real common pass saving4 moves; no aggregate lower or upper proved')


def paired_rectangle_refund_audit():
    def inversion_count(p):
        tree=[0]*(len(p)+1);answer=0
        for i,x in enumerate(p):
            k=x+1;count=0
            while k:count+=tree[k];k-=k&-k
            answer+=i-count;k=x+1
            while k<len(tree):tree[k]+=1;k+=k&-k
        return answer
    def relative(a,b):
        R=len(a);h=R//4;p=[None]*R
        for i in range(R):
            x=i+a[i];y=i+b[i]
            assert x//R==y//R
            assert x==y or (h<=x%R<3*h and h<=y%R<3*h)
            p[x%R]=y%R
        assert sorted(p)==list(range(R))
        return p
    results=[];checked_rectangles=0;physical_period_crossings=0
    for j in(4,6):
        actual=canonical_bulk_source(j);reference=actual[:];R=len(actual);L=R.bit_length()-1;h=R//4
        request=sorted([((10 if c==5 else c)*4**a*9**b,c*2**a*3**b,c,a,b)
                        for c in(1,5,11) for a in range(L) for b in range(j)
                        if (10 if c==5 else c)*4**a*9**b>10*h*h],reverse=True)
        birth=rectangles=actual_only=omitted_moves=delta=discordances=0;ledger=[]
        for _,g,c,a,b in request:
            oldD=inversion_count(relative(actual,reference));afterA,wA=execute(actual,[g])
            omit=c in(5,11)and a==L-3
            if omit:
                newD=inversion_count(relative(afterA,reference));birth+=newD-oldD
                omitted_moves+=wA;delta-=wA;actual=afterA
                ledger.append(dict(gap=g,omitted=True,actual_moves=wA,signed_birth=newD-oldD))
                continue
            afterF,wF=execute(reference,[g]);onlyA=onlyF=0;aligned=reference[:]
            assert all(afterA[i]<g+afterA[(i+g)%R] for i in range(R))
            for i in range(R):
                x=actual[i]>g+actual[(i+g)%R];y=reference[i]>g+reference[(i+g)%R]
                onlyA+=int(x and not y);onlyF+=int(y and not x)
                if x:
                    k=(i+g)%R;aligned[i]=reference[k]+g;aligned[k]=reference[i]-g
            assert relative(afterA,aligned)==relative(actual,reference)
            localR=localJ=0
            while True:
                i=next((i for i in range(R)if aligned[i]>g+aligned[(i+g)%R]),None)
                if i is None:break
                u=i+afterA[i];v=i+g+afterA[(i+g)%R]
                akey=i+aligned[i];bkey=i+g+aligned[(i+g)%R]
                assert u<v and akey>bkey and u//R==v//R==akey//R==bkey//R
                shift=(u//R)*R;u-=shift;v-=shift;akey-=shift;bkey-=shift
                assert h<=u<v<3*h and h<=bkey<akey<3*h
                physical_period_crossings+=int(i+g>=R)
                rho=relative(afterA,aligned)
                occupied=sum(bkey<rho[z]<akey for z in range(u+1,v))
                before=inversion_count(rho);k=(i+g)%R
                left,right=aligned[i],aligned[k];aligned[i]=right+g;aligned[k]=left-g
                assert before-inversion_count(relative(afterA,aligned))==1+2*occupied
                localR+=occupied;localJ+=1;checked_rectangles+=1
            newD=inversion_count(relative(afterA,afterF))
            assert aligned==afterF and localJ==onlyA+onlyF
            assert oldD-newD==localJ+2*localR
            assert wF-wA==oldD-newD-2*localR-2*onlyA
            rectangles+=localR;actual_only+=onlyA;discordances+=localJ;delta+=wF-wA
            ledger.append(dict(gap=g,omitted=False,actual_moves=wA,reference_moves=wF,
                               discordances=localJ,rectangle_occupation=localR,
                               actual_only_inversions=onlyA,discord_potential_drop=oldD-newD))
            actual,reference=afterA,afterF
        finalD=inversion_count(relative(actual,reference))
        assert delta==birth-finalD-2*rectangles-2*actual_only-omitted_moves
        results.append(dict(j=j,R=R,signed_birth=birth,final_discord_potential=finalD,
                            rectangle_occupation=rectangles,actual_only_inversions=actual_only,
                            actual_omitted_moves=omitted_moves,total_discordances=discordances,
                            net_saving=delta,per_pass_ledger=ledger))
    assert [(x['signed_birth'],x['final_discord_potential'],x['rectangle_occupation'],x['net_saving'])
            for x in results]==[(1664,648,430,68),(196608,42160,75632,1264)]
    return dict(status='PASS',checked_uncrossing_rectangles=checked_rectangles,
                physical_period_crossings=physical_period_crossings,results=results,
                scope='Exact same-history signed saving with all joint-rectangle refunds; no bound on the remaining net credit is inferred')


def root_weight_interval_transport_audit():
    counts=dict(histories=0,direct_state_fee_checks=0,token_checks=0,carry_checks=0)
    parameters=(Fraction(49,50),Fraction(81,80),Fraction(5,4),Fraction(9,5),Fraction(2),Fraction(11,5))
    for lam in parameters:
        assert 5*lam>Fraction(44,9) and 5*lam<=11
        for L in range(2,8):
            R=1<<L;P=Fraction(11*R*R,4);band=weighted_cutoff_band(L,lam)
            g=5*R//4;assert g in band
            state=[0]*R;total=0
            for j in range(1,7):
                current=inverse_dilation_lift(state);moved=set();rough=0;fee=0
                pos=[None]*R
                for i,x in enumerate(current):pos[(i+x)%R]=(i+x)%R-x
                assert len({x%3 for x in pos})==1;counts['token_checks']+=R
                for a in band:
                    starts=[i for i in range(R) if current[i]>a+current[(i+a)%R]]
                    if a%3:
                        for i in starts:
                            moved.add((i+current[i])%R)
                            moved.add((i+a+current[(i+a)%R])%R)
                    current,w=execute(current,[a]);fee+=w
                    if a%3:rough+=w
                state=current;total+=fee;carries=0;good=0
                for i in range(R):
                    x=i+state[i];y=i+g+state[(i+g)%R];u=x%R;v=y%R
                    ell=(y-x-v+u)//R
                    assert y>x and ell>=0
                    if u not in moved and v not in moved:
                        assert ell%3==2 and ell>=2;good+=1
                    carries+=ell;counts['carry_checks']+=1
                assert carries==g and good>=R-2*len(moved)
                assert len(moved)<=2*rough and 32*rough>=3*R
                Q=3**j;original=[None]*R
                for u in range(R):
                    p=Q*u-(Q-1)*(R-1)//2;original[p%R]=u-p
                requests=sorted([(Fraction(c)*(lam if c==5 else 1)*4**a*9**b,c*2**a*3**b)
                                 for c in (1,5,11) for a in range(L) for b in range(j)
                                 if 9*Fraction(c)*(lam if c==5 else 1)*4**a*9**b>P],reverse=True)
                direct,paid=execute(original,[a for _,a in requests])
                assert direct==state and paid==total
                counts['histories']+=1;counts['direct_state_fee_checks']+=1
    return dict(status='PASS',interval=dict(lower=[44,45],lower_open=True,upper=[11,5],upper_open=False),
                counts=counts,scope='Analytic uniform Omega(R*j) residue-transport bound, not a quadratic bound on this larger interval.')


def root_common_mask_audit():
    """Finite history diagnostic plus exact packet-sign lemma certificates."""
    rectangles=common=mask_sites=packet_pairs=sign_cases=0
    selected_passes=0;selected_rectangles=0
    for L in range(3,11):
        for j in range(2,9):
            R=1<<L;h=R//4;Q=3**j;q=Q//3;stage=0
            ref=[(Q-1)//2*(R-2*(pow(Q,-1,R)*i%R)) for i in range(R)]
            actual=ref[:]
            depth_bound=min((j-2)//4,(L-5)//2)
            selected={(L-1-2*d,b+d) for d in range(depth_bound+1)
                      for b in range(d+1,j-d)} if L>=5 and j>=3 else set()
            selected_seen=set()
            request=sorted([(c*4**a*9**b,c*2**a*3**b,c,a,b)
                            for c in (1,5,11) for a in range(L) for b in range(j)],reverse=True)
            for _,g,c,a,b in request:
                main=(c==5 and a==L-2 and 3**b==q)or(c==1 and a in(L-1,L-2) and 3**b==q)
                skip=stage==2 and 2*g in (5*q*h,11*q*h)
                rm=[ref[i]>g+ref[(i+g)%R] for i in range(R)]
                am=[actual[i]>g+actual[(i+g)%R] for i in range(R)]
                if not skip:
                    assert rm==am,(L,j,g,stage)
                    common+=1;mask_sites+=R
                    ref,_=execute(ref,[g])
                actual,actual_fee=execute(actual,[g])
                if c==1 and (a,b) in selected:
                    assert actual_fee==R//2
                    selected_seen.add((a,b));selected_passes+=1
                if main:
                    stage+=1
                    if stage==3:q//=3;stage=0
                if q==1:break
            rectangles+=1
            if selected:
                assert selected_seen==selected
                assert len(selected)==(depth_bound+1)*(j-1-depth_bound)
                selected_rectangles+=1
    # The only nontrivial order reversals of the inverse eight-packet
    # shuffle are central cross-quarter pairs in the same numeric period.
    for h in (4,8,16,32):
        m=h//4
        for u in range(h):
            for v in range(h):
                difference=(2*(v//m-u//m)+1)*m+v%m-u%m
                assert (difference<0)==(v//m<u//m)
                packet_pairs+=1
    # Solve the EXACT integer equations giving central, same-period pairs:
    # e,d = (2,1) or (1,2), and n=0 => k=S[e]-S[d].
    for stage,S in enumerate(ANCHOR_QUARTER_OFFSETS):
        central=[(d,e,S[e]-S[d]) for d,e in ((1,2),(2,1))]
        assert all(abs(k)==(1 if stage==2 else 3) for d,e,k in central)
        if stage==2:assert all(k%3 for d,e,k in central)
        sign_cases+=len(central)
    cutoff_checks=0
    for j in range(2,129):
        L=(2*3**j).bit_length()-1;R=1<<L
        D=min((j-2)//4,(L-3)//2);count=0
        for d in range(D+1):
            for b in range(d+1,j-d):
                g=2**(L-1-2*d)*3**(b+d)
                assert 36*g*g>11*R*R
                for ell in range(d):
                    rr=R//4**ell;gg=g//3**ell
                    assert 16*gg*gg>9*rr*rr;cutoff_checks+=1
                count+=1
        assert count==(D+1)*(j-1-D)
    return dict(status='PASS',rectangles=rectangles,common_passes=common,
                common_mask_sites=mask_sites,packet_pairs=packet_pairs,
                exact_central_sign_cases=sign_cases,
                conditional_integer_cutoff_checks=cutoff_checks,
                selected_column_passes=selected_passes,selected_rectangles=selected_rectangles,
                scope='Finite regression for CT30--33 symbolic/chronological proofs; direct named-column fees and exact cutoff arithmetic, not an unrestricted optimum.')


def main():
    counts=dict(direct_prefix_states=0,whole_fee_identities=0,
                certified_fixed_points=0,cycle_replay_steps=0,
                truncated_band_equalities=0,actual_inert_band_passes=0,
                compressed_children=0,nonzero_child_charges=0,
                vector_scalar_states_and_fees=0,split_original_key_equalities=0)
    square=[]
    for m in range(1,9):
        R=1<<m;P=11*(R//2)**2;band,tail=words(m)
        assert len(band)<=3*(m+3)
        v=[0]*R;cumulative=0
        for k in range(1,13):
            old=v.copy();inv3=pow(3,-1,R)
            lifted=[3*old[(inv3*i)%R]+R-1-
                    2*((inv3*i+old[(inv3*i)%R])%R) for i in range(R)]
            assert all(3**k+lifted[(i+3**k)%R]>lifted[i] for i in range(R))
            v,b=transition(v,band);cumulative+=b
            effective,D=effective_band(m,k)
            truncated,fee=execute(lifted,effective)
            assert truncated==v and fee==b and b<=3*R*k
            counts['truncated_band_equalities']+=1
            diagnostic=lifted.copy()
            for g in band:
                diagnostic,paid=execute(diagnostic,[g])
                if g not in effective:
                    assert paid==0
                    counts['actual_inert_band_passes']+=1
            assert diagnostic==v
            # Retain the true raw label residue and every child's mean charge.
            reconstructed=[None]*R;child_fee=0
            for c in range(D):
                residue=(c+lifted[c])%D
                assert all((c+lifted[c+D*t])%D==residue for t in range(R//D))
                child=[(c+lifted[c+D*t]-residue)//D for t in range(R//D)]
                counts['nonzero_child_charges']+=int(sum(child)!=0)
                result,paid=execute(child,[g//D for g in effective])
                child_fee+=paid
                for t,w in enumerate(result):reconstructed[c+D*t]=D*w+residue-c
                counts['compressed_children']+=1
            assert reconstructed==v and child_fee==b
            original=source_displacements(m,k)
            r=R//D
            assert r<=2*3**k
            for c in range(D):
                child=list(range(r));residue=c;charge=0
                for b_row in range(k-1,-1,-1):
                    q=3**b_row;I=pow(3*q,-1,R);eta=I*residue%D
                    next_residue=(residue+q*(R-1)-2*q*eta)%D
                    phi=((I*residue-eta)//D)%r
                    drift=(residue-next_residue+q*(D-1)-2*q*eta)//D
                    assert abs(drift)<=q
                    charge+=drift
                    child=[z+drift+q*(r-1)-2*q*((I*z+phi)%r) for z in child]
                    residue=next_residue
                displacements=[z-t for t,z in enumerate(child)]
                assert sum(displacements)==r*charge
                assert max(map(abs,displacements))<=r*(3**k-1)//2
                for t,z in enumerate(child):
                    assert D*z+residue==D*t+c+original[D*t+c]
                    counts['split_original_key_equalities']+=1
            direct=original.copy();direct_fee=0
            U=2*max(map(abs,original))+2
            for g,r in requests(U,[1,5,11]):
                if 9*r*(g//r)**2>P:
                    direct,e=execute(direct,[g]);direct_fee+=e
            assert direct==v and direct_fee==cumulative
            counts['direct_prefix_states']+=1
            out,fee=execute(v,tail)
            assert out==[0]*R
            whole=periodic(original,[1,5,11])['moves_per_period']
            assert whole==cumulative+fee
            counts['whole_fee_identities']+=1
            if k==m:
                square.append(dict(m=m,k=k,prefix=cumulative,tail=fee,total=whole))
    cycles=[]
    for m in range(1,11):
        fast=diagonal_probe(m);state=[0]*(1<<m);band,_=words(m)
        for j in range(m):
            state,paid=transition(state,band)
            digest=hashlib.sha256(b''.join(x.to_bytes(8,'little',signed=True) for x in state)).hexdigest()
            assert paid==fast['band_fees'][j] and digest==fast['state_sha256_le_i64'][j]
            counts['vector_scalar_states_and_fees']+=1
        certificate=orbit(m)
        assert certificate['status']=='CYCLE_CERTIFIED' and certificate['period']==1
        R=1<<m;v=certificate['cycle_entry'];band,tail=words(m)
        assert certificate['cycle_fee']==R*m//2
        for j in range(3):
            out,fee=transition(v,band)
            assert out==v and fee==certificate['cycle_fee']
            counts['cycle_replay_steps']+=1
        counts['certified_fixed_points']+=1
        cycles.append(dict(m=m,preperiod=certificate['preperiod'],
                           reward=certificate['cycle_fee'],tail=certificate['cycle_tail_fee']))
    phase_counts=verify_phase_certificates()
    masks=canonical_mask_diagnostic()
    four_runner=canonical_four_runner_audit()
    cone=four_cycle_cone_audit()
    closure_mask=full_closure_mask_counterexample()
    first_exception=first_exception_audit()
    coarse_counter=uniform_coarse_state_counterexample()
    anchors=anchor_lift_audit()
    staged_anchors=staged_anchor_audit()
    fixed_top=fixed_skip_top_column_audit()
    second_column=second_column_quotient_audit()
    root_common=root_common_mask_audit()
    weight_transport=root_weight_interval_transport_audit()
    two_exception=two_exception_symbolic_audit()
    weight_stability=weighted_priority_stability_audit()
    weight_two=weight_two_boundary_audit()
    weight_two_bands=weight_two_paid_band_audit()
    weight_two_pipeline=weight_two_pending_pipeline_audit()
    weight_two_reference_base=weight_two_reference_base_audit()
    weight_two_safe_coarse=weight_two_safe_coarse_audit()
    weight_two_savings=weight_two_signed_savings_audit()
    central_reciprocal=central_reciprocal_potential_audit()
    rectangle_refund=paired_rectangle_refund_audit()
    result=dict(status='PASS',counts=counts,phase_distribution_counts=phase_counts,
                canonical_mask_diagnostic=masks,canonical_four_runner_audit=four_runner,
                four_cycle_cone_audit=cone,
                full_closure_mask_counterexample=closure_mask,
                first_exception_audit=first_exception,
                uniform_coarse_state_counterexample=coarse_counter,
                anchor_lift_audit=anchors,
                staged_anchor_audit=staged_anchors,
                fixed_skip_top_column_audit=fixed_top,
                second_column_quotient_audit=second_column,
                root_common_mask_audit=root_common,
                root_weight_interval_transport_audit=weight_transport,
                two_exception_symbolic_audit=two_exception,
                weighted_priority_stability_audit=weight_stability,
                weight_two_boundary_audit=weight_two,
                weight_two_paid_band_audit=weight_two_bands,
                weight_two_pending_pipeline_audit=weight_two_pipeline,
                weight_two_reference_base_audit=weight_two_reference_base,
                weight_two_safe_coarse_audit=weight_two_safe_coarse,
                weight_two_signed_savings_audit=weight_two_savings,
                central_reciprocal_potential_audit=central_reciprocal,
                paired_rectangle_refund_audit=rectangle_refund,
                cycles=cycles,square_fee_split=square,
                scope='Independent finite and symbolic checks for CT proofs, including canonical lossless columns and an open priority-weight interval; unrestricted optimum remains open')
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result))


if __name__=='__main__':
    main()
