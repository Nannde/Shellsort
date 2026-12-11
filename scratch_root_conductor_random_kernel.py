"""A finite pre-INPUT random sorting kernel indexed by a true span barrier.

The temperature list depends on c, not N. Delete only known vacuous gaps
when applying it to an N-array. No INPUT-based stopping or gap selection.
Expected-field cycle certificates concern E f, never E max or a fixed word.
No registered artifact is modified or written.
"""
from fractions import Fraction as F
from math import lcm
from scratch_root_logarithmic_mean_shellsort import STOP,ENERGY_MULTIPLIER,FEE_MULTIPLIER
from scratch_root_uniform_annealed_word_constructor import Bits,WorkLimit
from scratch_root_binary_large_sieve_drift import BINARY_DELTA,NUMERIC_NOISE
from scratch_root_general_joint_rank_energy import marked_joint_trace,intrinsic_joint_certificate


def conductor_temperature_plan(c,*,max_passes=1000000):
    if type(c) is not int or c<1:raise ValueError('positive proven inversion-span barrier required')
    if c==1:return dict(status='SORTED_ENTRY',temperatures=(),base=())
    if c<STOP:return dict(status='BOUNDED_ENTRY',temperatures=(),base=(1,))
    temperatures=[];h=c
    while h>=STOP:
        if max_passes is not None and len(temperatures)+1>=max_passes:
            return dict(status='UNKNOWN',temperatures=None,base=None,reason='conductor kernel pass budget')
        temperatures.append(h);next_h=(8191*h+8191)//8192
        assert 8192*next_h>=8191*h and (1<<14)*next_h<=((1<<14)-1)*h
        h=next_h
    return dict(status='CONDUCTOR_ANNEAL',temperatures=tuple(temperatures),base=None)


def sample_conductor_kernel(c,n,*,source=None,max_passes=1000000,draw_limit=None):
    if type(n) is not int or n<1:raise ValueError('positive physical input length required')
    plan=conductor_temperature_plan(c,max_passes=max_passes)
    if plan['status']=='UNKNOWN':return dict(status='UNKNOWN',word=None,reason=plan['reason'])
    bits=source if isinstance(source,Bits) else Bits(source,draw_limit)
    initial_draws=bits.draws;initial_bits=bits.bits
    try:
        if plan['base'] is not None:formal=plan['base']
        else:
            formal=tuple((h|1)+2*bits.below((h+1)//2) for h in plan['temperatures'])+(1,)
    except WorkLimit as exc:return dict(status='UNKNOWN',word=None,reason=str(exc))
    word=tuple(g for g in formal if g<n)
    return dict(status='PRE_INPUT_CONDUCTOR_KERNEL',word=word,formal_word=formal,n=n,c=c,
                formal_passes=len(formal),actual_passes=len(word),
                random_draws=bits.draws-initial_draws,random_bits=bits.bits-initial_bits,
                expected_total_upper=0 if c==1 else FEE_MULTIPLIER*n*c.bit_length(),
                scope='for EACH entry holding every gap>=c; expectation only over WORD; '
                      'the formal random list is common to ALL physical lengths')


def conductor_parameter_certificate(c,n):
    if type(c) is not int or c<1 or type(n) is not int or n<1:
        raise ValueError('positive c and N required')
    alpha=F(8191,8192);A=ENERGY_MULTIPLIER
    assert A*(alpha*alpha-(1-BINARY_DELTA))>=NUMERIC_NOISE
    assert 4/(alpha*alpha)<=A
    # The jump from a temperature with 2h>N into the legal whole band
    # is paid by Q<=N(N-1)^2, NOT by an inapplicable band drift.
    max_initial_energy=n*min(c-1,n-1)**2
    b=c.bit_length();high=(1<<34)+2;last=(1<<49)+2
    assert high*(1<<14)*b+last<=FEE_MULTIPLIER*b
    return dict(status='PROVED_CONDUCTOR_ALL_N_KERNEL_PARAMETERS',c=c,n=n,
                initial_energy_upper=max_initial_energy,
                max_formal_passes=0 if c==1 else (1<<14)*b+1,
                energy_multiplier=A,large_to_legal_ratio=4/(alpha*alpha),
                expected_2W_plus_2Np_upper=0 if c==1 else FEE_MULTIPLIER*n*b,
                scope='ALL entry ordinary inputs; no INPUT distribution or input-based adaptation')


def expected_word_field(graph,words,probabilities,*,max_work=3000000,max_window=4096):
    """Exact E_WORD[2*W_edge+2*formal_pass_count] on ONE common rank graph.

    Generic finite PROVIDED lottery calibration. This does not assert the
    supplied lottery is the production annealing law or select a fixed word.
    """
    if graph.get('status')!='exact':return dict(status='UNKNOWN',graph=None,reason='entry graph unavailable')
    words=tuple(tuple(w) for w in words);ps=tuple(F(p) for p in probabilities)
    if not words or len(words)!=len(ps) or any(p<=0 for p in ps) or sum(ps)!=1:
        raise ValueError('finite positive rational probability law required')
    if any(type(g) is not int or g<1 for w in words for g in w):
        raise ValueError('positive formal gap words required')
    values=[F(0)]*len(graph['edges']);work=0
    for w,p in zip(words,ps):
        for j,(u,v,r,_) in enumerate(graph['edges']):
            trace=marked_joint_trace(graph['states'][u],r,w,max_window=max_window,max_work=max_work)
            if trace['status']=='UNKNOWN':return dict(status='UNKNOWN',graph=None,reason=trace['reason'])
            work+=trace['work']
            if max_work is not None and work>max_work:
                return dict(status='UNKNOWN',graph=None,reason='finite expected-field work budget')
            values[j]+=p*(2*trace['moves']+2*len(w))
    D=lcm(*(f.denominator for f in values));weighted=dict(graph)
    weighted.update(edges=[(u,v,r,int(D*f)) for (u,v,r,_),f in zip(graph['edges'],values)],
                    comparison_coefficient=0,objective_denominator=D,objective='expected_word_envelope')
    return dict(status='EXACT_PROVIDED_EXPECTED_WORD_FIELD',graph=weighted,fields=tuple(values),
                work=work,scope='cycle price of E fields, NOT E cycle price and NOT one fixed-word bound')


def expected_field_certificate(graph,words,probabilities,**budgets):
    field=expected_word_field(graph,words,probabilities,**budgets)
    if field['status']=='UNKNOWN':return dict(status='UNKNOWN',density=None,reason=field['reason'])
    result=intrinsic_joint_certificate(field['graph'])
    if result['status']=='UNKNOWN':return result
    return dict(status='EXACT_EXPECTED_FIELD_INTRINSIC_SUPPORT',density=result['density'],
                potential=result['potential'],field=field,
                scope='sup ALL finite retained inputs of EXPECTED envelope/N; no deterministic word chosen')
