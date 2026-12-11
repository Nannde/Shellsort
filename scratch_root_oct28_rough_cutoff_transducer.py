"""Exact reachable-state transducer; bounded orbit search never claims a general cycle bound."""
from pathlib import Path
from fractions import Fraction
import hashlib
import json
from scratch_root_oct28_rough_core_history_probe import requests


def words(m):
    R=1<<m
    P=11*(R//2)**2
    all_requests=requests(11*R//2+1,[1,5,11])
    band=[g for g,r in all_requests if P < 9*r*(g//r)**2 <= 9*P]
    tail=[g for g,r in all_requests if 9*r*(g//r)**2 <= P]
    return band,tail


def execute(v,word):
    v=list(v);R=len(v);fee=0
    for g in word:
        assert all(2*g+v[(i+2*g)%R]>v[i] and 3*g+v[(i+3*g)%R]>v[i] for i in range(R))
        starts=[i for i in range(R) if v[i]>g+v[(i+g)%R]]
        marked=set(starts)
        assert all((i+g)%R not in marked for i in starts)
        out=v.copy()
        for i in starts:
            j=(i+g)%R
            out[i]=v[j]+g;out[j]=v[i]-g
        v=out;fee+=len(starts)
    return v,fee


def transition(v,band):
    R=len(v);inv3=pow(3,-1,R)
    lifted=[]
    for i in range(R):
        z=i+3*v[(inv3*i)%R]
        lifted.append(z+(R-1)-2*((inv3*z)%R)-i)
    return execute(lifted,band)


def effective_band(m,k):
    """Exact omission using the actual R- and 3**k-orders, not a fitted cutoff."""
    assert m>=1 and k>=1
    R=1<<m;band,_=words(m)
    effective=[g for g in band if g%R and g%(3**k)]
    depth=(6*3**(k-1)).bit_length()-1
    divisor=1<<max(0,m-depth)
    assert all(g%divisor==0 for g in effective)
    assert len(effective)<=6*k
    return effective,divisor


def phase_distribution_certificate(j):
    """Symbolic interval lengths, not a fit to two large-period experiments.

    For D >= (j+1)*3**j, breakpoint order is fixed. Each residue class
    supplies exact affine interval lengths and constant actual child states.
    """
    assert j>=1
    Q=3**j;L=(2*Q).bit_length()-1;r=1<<L;P=11*(r//2)**2
    pairs=sorted([(core*4**a*9**b,core*2**a*3**b)
                  for core in (1,5,11) for a in range(L) for b in range(j)
                  if 9*core*4**a*9**b>P],reverse=True)
    word=[g for _,g in pairs]
    # (h,u) denotes ceil(h*D/Q)-u. Outside endpoints are removed uniformly.
    boundaries={(0,0),(Q,0)}
    for b in range(j):
        q=3**b
        for den,u in ((3*q,b+1),(q,b),(1,b+1)):
            for h in range(1,den+1):boundaries.add((h*(Q//den),u))
    boundaries=sorted(boundaries,key=lambda z:(z[0],-z[1]))
    cache={};rows=[]
    for residue in range(1,Q):
        if residue%3==0:continue
        D=(j+1)*Q+residue
        affine=[(Fraction(h,Q),Fraction((h*residue+Q-1)//Q-u)-Fraction(h*residue,Q))
                for h,u in boundaries]
        points=[int(a*D+b) for a,b in affine]
        assert points[0]==0 and points[-1]==D
        assert all(a<b for a,b in zip(points,points[1:]))
        slope=Fraction(0);intercept=Fraction(0);intervals=[]
        for t,(lo,hi) in enumerate(zip(points,points[1:])):
            descriptors=[]
            for b in range(j-1,-1,-1):
                q=3**b;I=pow(3*q,-1,r);s=lo+b+1
                A=3*q*s//D;B=q*(s-1)//D;E=s//D
                descriptors.append((q,(E-I*A)%r,q-A+B+2*q*E))
            key=tuple(descriptors)
            if key not in cache:
                raw=list(range(r))
                for q,phase,charge in key:
                    I=pow(3*q,-1,r)
                    raw=[x+charge+q*(r-1)-2*q*((I*x+phase)%r) for x in raw]
                _,fee=execute([raw[i]-i for i in range(r)],word)
                cache[key]=fee
            fee=cache[key]
            da=affine[t+1][0]-affine[t][0];db=affine[t+1][1]-affine[t][1]
            slope+=fee*da;intercept+=fee*db
            intervals.append(dict(left=boundaries[t],right=boundaries[t+1],
                                  descriptors=descriptors,fee=fee))
        rows.append(dict(residue=residue,slope=[slope.numerator,slope.denominator],
                         intercept=[intercept.numerator,intercept.denominator],intervals=intervals))
    return dict(status='SYMBOLIC_DISTRIBUTION_CERTIFICATE',j=j,Q=Q,L=L,r=r,
                minimum_D=(j+1)*Q,word=word,distinct_child_descriptors=len(cache),
                residue_classes=rows,
                scope='fixed j, all sufficiently large m; uniform growing-j diagonal lower unproved')


def canonical_bulk_source(j):
    Q=3**j;r=1<<((2*Q).bit_length()-1);inv=pow(Q,-1,r)
    return [((Q-1)//2)*(r-2*((inv*i)%r)) for i in range(r)]


ANCHOR_QUARTER_OFFSETS=((-9,-6,-3,0),(1,-1,2,0),(-3,-1,-2,0))


def anchor_state_displacements(positions,q,stage):
    h=len(positions);R=4*h;offsets=ANCHOR_QUARTER_OFFSETS[stage]
    output=[None]*R
    for u,p in enumerate(positions):
        for d in range(4):
            label=u+d*h;physical=p+q*h*offsets[d]
            assert output[physical%R] is None
            output[physical%R]=label-physical
    return output


def anchor_gap_differences(positions,q,stage,g):
    """Exact right-minus-left raw differences on the four anchor quarters."""
    h=len(positions);offsets=ANCHOR_QUARTER_OFFSETS[stage]
    by_residue={p%h:u for u,p in enumerate(positions)}
    assert len(by_residue)==h
    rows=[]
    for u,p in enumerate(positions):
        v=by_residue[(p+g)%h];w=(g-positions[v]+p)//h;values=[]
        for d in range(4):
            e=next(e for e in range(4) if (w-q*(offsets[e]-offsets[d]))%4==0)
            n=(w-q*(offsets[e]-offsets[d]))//4
            values.append(v-u+h*(e-d+4*n))
        rows.append(values)
    return rows


def first_exception_certificate():
    """Affine-in-q packet proof, for all q=3 or9 mod24, q>=3."""
    branches=[]
    for residue in (3,9):
        inverse=pow(3*residue,-1,8)
        state=[(Fraction(-3*((inverse*i)%8)),Fraction((inverse*i)%8)) for i in range(8)]
        rows=[]
        for coefficient in (Fraction(44),Fraction(20),Fraction(22),Fraction(10),
                            Fraction(44,3),Fraction(4),Fraction(11),Fraction(20,3),Fraction(5)):
            shift=int(coefficient*residue)%8;starts=[];comparisons=[]
            for i in range(8):
                t=(i+shift)%8
                A=state[i][0]-state[t][0]-coefficient;B=state[i][1]-state[t][1]
                at_start=A*residue+B
                if at_start>0:
                    assert A>=0;starts.append(i)
                else:assert A<=0
                comparisons.append([[A.numerator,A.denominator],[B.numerator,B.denominator]])
            assert not(set(starts)&{(i+shift)%8 for i in starts})
            old=state[:]
            for i in starts:
                t=(i+shift)%8
                state[i]=(old[t][0]+coefficient,old[t][1])
                state[t]=(old[i][0]-coefficient,old[i][1])
            rows.append(dict(gap_coefficient=[coefficient.numerator,coefficient.denominator],
                             starts=starts,comparison_affine=comparisons,
                             output=[[[a.numerator,a.denominator],[b.numerator,b.denominator]] for a,b in state]))
        branches.append(dict(q_mod24=residue,rows=rows))
    return dict(status='SYMBOLIC_FIRST_EXCEPTION',branches=branches,
                numeric_rank_block_swap=dict(period_in_s=8,lower_block=[3,4],upper_block=[4,5],
                                             moves='s',kendall='s^2',L1='2*s^2',quadratic='2*s^3'),
                scope='One actual first exception; rejects small generic rank-distance injection, not a move lower')


def two_exception_shuffle_certificate():
    """R=32 packets, Q=9q; every comparison is affine on q modulo96."""
    request=[]
    for core in (1,5,11):
        for a in range(5):
            for t in (-1,0,1):
                factor=Fraction(3)**t
                priority=core*4**a*factor*factor
                if priority>=80:request.append((priority,core*2**a*factor,core,a,t))
    request.sort(reverse=True)
    branches=[]
    for residue in (3,9,27,33,51,57,75,81):
        inv=pow(9*residue,-1,32)
        actual=[(Fraction(9*(16-(inv*i)%32)),Fraction(-16+(inv*i)%32)) for i in range(32)]
        reference=actual[:];rows=[]
        for _,coefficient,core,a,t in request:
            skip=core in (5,11) and a==2 and t in (0,1)
            records=[]
            for state in (actual,reference):
                shift=int(coefficient*residue)%32;starts=[];signs=[]
                for i in range(32):
                    k=(i+shift)%32
                    A=state[i][0]-state[k][0]-coefficient;B=state[i][1]-state[k][1]
                    value=A*residue+B
                    if value>0:assert A>=0;starts.append(i)
                    else:assert A<=0
                    signs.append([[A.numerator,A.denominator],[B.numerator,B.denominator]])
                assert not(set(starts)&{(i+shift)%32 for i in starts})
                out=state[:]
                for i in starts:
                    k=(i+shift)%32;out[i]=(state[k][0]+coefficient,state[k][1]);out[k]=(state[i][0]-coefficient,state[i][1])
                records.append(dict(starts=starts,signs=signs,
                                    output=[[[A.numerator,A.denominator],[B.numerator,B.denominator]] for A,B in out]))
            actual=[(Fraction(*A),Fraction(*B)) for A,B in records[0]['output']]
            if not skip:reference=[(Fraction(*A),Fraction(*B)) for A,B in records[1]['output']]
            if not skip:assert records[0]['starts']==records[1]['starts']
            rows.append(dict(gap=[coefficient.numerator,coefficient.denominator],core=core,a=a,
                             relative_ternary=t,skip=skip,actual=records[0],reference=records[1]))
        mapping=list(range(16));mapping[4:12]=[4,8,5,9,6,10,7,11]
        for i in range(32):
            assert actual[i][0]==reference[i][0]
            assert (96*actual[i][0]).denominator==1 and int(96*actual[i][0])%32==0
            x=int(actual[i][0]*residue+actual[i][1]+i)
            y=int(reference[i][0]*residue+reference[i][1]+i)
            assert y==32*(x//32)+2*mapping[(x%32)//2]+x%2
        branches.append(dict(q_mod96=residue,rows=rows))
    return dict(status='SYMBOLIC_TWO_EXCEPTION_SHUFFLE',packet_period=32,
                request_count=len(request),branches=branches,
                stable_actual_to_reference_packet_map=mapping,
                scope='All L>=5,j>=3 through second exception only; later shuffle persistence needs separate proof')


def weighted_priority_stability_certificate():
    """Exact affine priority inequalities on an open real parameter interval."""
    lower=Fraction(44,45);upper=Fraction(81,80)
    def encode(x):return [x.numerator,x.denominator]
    def priority(c,a,t,lam):
        return Fraction(c)*Fraction(4)**a*Fraction(9)**t*(lam if c==5 else 1)
    universe=[(c,a,t) for c in(1,5,11) for a in range(-4,2) for t in(-1,0,1)]
    window=sorted([item for item in universe if 1<=priority(*item,Fraction(1))<=9],
                  key=lambda item:priority(*item,Fraction(1)),reverse=True)
    assert len(window)==13
    for left,right in zip(window,window[1:]):
        assert priority(*left,lower)>=priority(*right,lower)
        assert priority(*left,upper)>=priority(*right,upper)
        assert priority(*left,Fraction(1))>priority(*right,Fraction(1))
    for item in universe:
        if item not in window:
            lo=priority(*item,lower);hi=priority(*item,upper)
            assert max(lo,hi)<1 or min(lo,hi)>9
    initial_universe=[(c,a,t) for c in(1,5,11) for a in range(5) for t in(-2,-1,0,1)]
    initial=sorted([item for item in initial_universe if priority(*item,Fraction(1))>=80],
                   key=lambda item:priority(*item,Fraction(1)),reverse=True)
    assert len(initial)==21
    for left,right in zip(initial,initial[1:]):
        assert priority(*left,lower)>=priority(*right,lower)
        assert priority(*left,upper)>=priority(*right,upper)
    for item in initial_universe:
        if item not in initial:
            assert priority(*item,lower)<=80*lower
            assert priority(*item,upper)<=80*upper
    assert initial[-1]==(5,2,0)
    return dict(status='OPEN_INTERVAL_CHRONOLOGY_CERTIFICATE',parameter='weight5=5*lambda; weight1=1; weight11=11',
                open_interval=[encode(lower),encode(upper)],
                macro_exceptional_window=[dict(core=c,binary_offset=a,ternary_offset=t,
                                               coefficient=encode(Fraction(c)*Fraction(4)**a*Fraction(9)**t),
                                               lambda_factor=c==5) for c,a,t in window],
                initial_packet_prefix=[dict(core=c,a=a,relative_ternary=t) for c,a,t in initial],
                higher_ternary_clause='t>=2 requests divisible by9q; no assumed relative ordering',
                scope='Finite critical slots fixed throughout open interval; global full word is not asserted unchanged')


def weight_two_boundary_certificate():
    """Exact same-source weight2 prefix through first lower-column smooth pass."""
    request=[]
    for c in (1,5,11):
        for a in range(5):
            for t in (-2,-1,0,1):
                f=Fraction(3)**t;weight=2*c if c==5 else c
                if weight*4**a*f*f>=144:request.append((weight*4**a*f*f,c*2**a*f,c,a,t))
    request.sort(reverse=True)
    assert len(request)==20 and request[-1][2:]==(1,2,1)
    branches=[]
    for rho in (3,9,27,33,51,57,75,81):
        I=pow(9*rho,-1,32)
        state=[(Fraction(9*(16-I*i%32)),Fraction(-16+I*i%32)) for i in range(32)]
        rows=[]
        for _,g,c,a,t in request:
            off=int(g*rho)%32;starts=[];signs=[]
            for i in range(32):
                k=(i+off)%32;A=state[i][0]-state[k][0]-g;B=state[i][1]-state[k][1]
                assert A*rho+B!=0
                if A*rho+B>0:assert A>=0;starts.append(i)
                else:assert A<=0
                signs.append([[A.numerator,A.denominator],[B.numerator,B.denominator]])
            assert not(set(starts)&{(i+off)%32 for i in starts})
            old=state[:]
            for i in starts:
                k=(i+off)%32;state[i]=(old[k][0]+g,old[k][1]);state[k]=(old[i][0]-g,old[i][1])
            rows.append(dict(core=c,a=a,t=t,gap=[g.numerator,g.denominator],starts=starts,
                             signs=signs,output=[[[A.numerator,A.denominator],[B.numerator,B.denominator]] for A,B in state]))
        assert len(rows[-1]['starts'])==8
        branches.append(dict(q_mod96=rho,rows=rows))
    return dict(status='SYMBOLIC_WEIGHT_TWO_BOUNDARY',lambda_value=[2,1],packet_period=32,
                source_Q='9q',request_count=20,branches=branches,
                target=dict(core=1,binary_offset_from_L=-3,ternary_offset_from_j=-1,moves='R/4'),
                scope='Actual named pass changes from R/2 to R/4 for all L>=5,j>=3; does not determine asymptotic whole-word order')


def inverse_dilation_lift(v):
    """Normalized inverse dilation3; preserves the full evolved state."""
    R=len(v);positions=[None]*R
    for i,x in enumerate(v):
        label=i+x;positions[label%R]=i+label%R-label
    out=[None]*R
    for label,p in enumerate(positions):
        destination=3*p-(R-1)
        assert out[destination%R] is None
        out[destination%R]=label-destination
    return out


def weighted_cutoff_band(L,lam=Fraction(2)):
    R=1<<L;P=11*(R//2)**2;rows=[]
    for c in (1,5,11):
        weight=Fraction(c)*(lam if c==5 else 1)
        for a in range(L):
            b=0
            while weight*4**a*9**b<=P:
                priority=weight*4**a*9**b
                if P<9*priority:rows.append((priority,c*2**a*3**b,c))
                b+=1
    rows.sort(reverse=True)
    return [g for _,g,_ in rows]


def orbit(m,limit=4096):
    R=1<<m;band,tail=words(m)
    v=[0]*R;seen={};states=[];fees=[]
    while tuple(v) not in seen and len(fees)<limit:
        seen[tuple(v)]=len(fees);states.append(v)
        v,fee=transition(v,band)
        assert sum(v)==0 and len({(i+v[i])%R for i in range(R)})==R
        assert max(map(abs,v))<3*R*R
        fees.append(fee)
    if tuple(v) not in seen:
        return dict(status='UNKNOWN',m=m,steps=len(fees))
    start=seen[tuple(v)];period=len(fees)-start
    done,tail_fee=execute(v,tail)
    assert done==[0]*R
    return dict(status='CYCLE_CERTIFIED',m=m,R=R,preperiod=start,period=period,
                band_word=band,band_fees=fees,cycle_fee=sum(fees[start:]),
                cycle_entry=v,cycle_tail_fee=tail_fee,
                square_prefix_fee=sum(fees[:m]) if len(fees)>=m else None,
                state_sha256=hashlib.sha256(json.dumps(v).encode()).hexdigest())


def diagonal_probe(m):
    """Bounded exact-integer diagnostic; this is not a uniform lower certificate.

    int64 is safe for m<=24 by CT4: state magnitudes are below3R^2,
    and the intermediate lift magnitudes below9R^2+3R<2^63.
    """
    import numpy as np
    assert 1<=m<=24
    R=1<<m;idx=np.arange(R,dtype=np.int64)
    inv=(idx+((-idx*pow(R,-1,3))%3)*R)//3
    v=np.zeros(R,dtype=np.int64);fees=[];hashes=[]
    for k in range(1,m+1):
        u=v[inv];v=3*u+R-1-2*((inv+u)%R)
        effective,_=effective_band(m,k);fee=0
        for g in effective:
            right=np.roll(v,-g);hit=v>g+right;count=int(hit.sum())
            if count:
                ends=np.roll(hit,g)
                assert not np.any(hit & ends)
                left=np.roll(v,g)
                v=np.where(hit,right+g,np.where(ends,left-g,v))
            fee+=count
        assert int(v.sum())==0
        assert int(np.max(np.abs(v)))<3*R*R
        fees.append(fee)
        hashes.append(hashlib.sha256(v.astype('<i8',copy=False).tobytes()).hexdigest())
    return dict(status='FINITE_DIAGNOSTIC',m=m,R=R,band_fees=fees,
                state_sha256_le_i64=hashes,prefix_fee=sum(fees),
                diagonal_half_linear_slack=2*fees[-1]-R*(m-1),
                scope='one finite diagonal; neither proves nor refutes a uniform positive quadratic lower')


if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser()
    parser.add_argument('--diagonal',type=int)
    parser.add_argument('--phase-distribution',type=int)
    parser.add_argument('--first-exception',action='store_true')
    parser.add_argument('--two-exception-shuffle',action='store_true')
    parser.add_argument('--weight-stability',action='store_true')
    parser.add_argument('--weight-two-boundary',action='store_true')
    args=parser.parse_args()
    if args.weight_two_boundary:
        result=weight_two_boundary_certificate()
        output=Path(__file__).with_name(Path(__file__).stem+'_weight_two_boundary.json')
        output.write_text(json.dumps(result,indent=2)+'\n')
        print(json.dumps({k:v for k,v in result.items() if k!='branches'}))
    elif args.weight_stability:
        result=weighted_priority_stability_certificate()
        output=Path(__file__).with_name(Path(__file__).stem+'_weight_stability.json')
        output.write_text(json.dumps(result,indent=2)+'\n')
        print(json.dumps(result))
    elif args.two_exception_shuffle:
        result=two_exception_shuffle_certificate()
        output=Path(__file__).with_name(Path(__file__).stem+'_two_exception_shuffle.json')
        output.write_text(json.dumps(result,indent=2)+'\n')
        print(json.dumps({k:v for k,v in result.items() if k!='branches'}))
    elif args.first_exception:
        result=first_exception_certificate()
        output=Path(__file__).with_name(Path(__file__).stem+'_first_exception.json')
        output.write_text(json.dumps(result,indent=2)+'\n')
        print(json.dumps({k:v for k,v in result.items() if k!='branches'}))
    elif args.phase_distribution is not None:
        result=phase_distribution_certificate(args.phase_distribution)
        output=Path(__file__).with_name(Path(__file__).stem+f'_phase_j{args.phase_distribution}.json')
        output.write_text(json.dumps(result,indent=2)+'\n')
        print(json.dumps({k:v for k,v in result.items() if k!='residue_classes'}))
        print(json.dumps(sorted({tuple(row['slope']+row['intercept']) for row in result['residue_classes']})))
    elif args.diagonal is not None:
        result=diagonal_probe(args.diagonal)
        output=Path(__file__).with_name(Path(__file__).stem+f'_diagonal_m{args.diagonal}.json')
        output.write_text(json.dumps(result,indent=2)+'\n')
        print(json.dumps({k:v for k,v in result.items() if k!='state_sha256_le_i64'}))
    else:
        result=dict(scope='fixed-m exact orbit certificates only; no uniform-in-m lower',
                    orbits=[orbit(m) for m in range(1,11)])
        Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
        print(json.dumps([{k:r[k] for k in ['m','status','preperiod','period','cycle_fee']} for r in result['orbits']]))
