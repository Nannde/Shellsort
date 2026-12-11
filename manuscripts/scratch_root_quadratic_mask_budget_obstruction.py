"""Fixed quadratic LOW-mask certificate arithmetic, no writes.

Nonnegative affine drift is necessary, NOT sufficient for Shellsort.
The all-H lower is a CERTIFICATE-CLASS lower, not an actual cost lower.
"""
from fractions import Fraction as F


def quadratic_drift_budget(price,linear,pairs):
    """Exact row extrema/mean and fully paid endpoint budget.

    Phi(I)=sum a_i b_i+sum_(i<j) b_ij b_i b_j +constant.
    A single constant price and ONE global quadratic are required.
    """
    a=tuple(map(F,linear));N=len(a)
    if not N:raise ValueError('At least one position required')
    c=F(price);b={}
    for key,value in pairs.items():
        if len(key)!=2 or any(type(i) is not int for i in key):
            raise ValueError('Integer pair indices required')
        i,j=key
        if not 0<=i<j<N:raise ValueError('Ordered distinct valid pair indices required')
        b[i,j]=F(value)
    rows=[]
    for z in range(N):
        incident=[v for (i,j),v in b.items() if z in (i,j)]
        low=c+a[z]+sum((v for v in incident if v<0),F(0))
        high=c+a[z]+sum((v for v in incident if v>0),F(0))
        mean=c+a[z]+sum(incident,F(0))/2
        assert low+high==2*mean
        rows.append(dict(position=z,minimum=low,maximum=high,uniformMean=mean))
    endpoint=sum(a,F(0))+sum(b.values(),F(0))
    L=N*c+endpoint;variation=sum(map(abs,b.values()),F(0))
    assert sum((r['minimum'] for r in rows),F(0))==L-variation
    assert sum((r['maximum'] for r in rows),F(0))==L+variation
    assert sum((r['uniformMean'] for r in rows),F(0))==L
    nonnegative=all(r['minimum']>=0 for r in rows)
    if nonnegative:assert variation<=L and sum(r['maximum'] for r in rows)<=2*L
    return dict(status='nonnegative_drift_only' if nonnegative else 'NEGATIVE_DRIFT',
                totalCertificateBudget=L,endpointDifference=endpoint,
                absolutePairVariation=variation,rows=rows,
                premise='A Shellsort certificate additionally needs f(I,z)<=price+Delta_z Phi for EVERY exact actual marginal; nonnegative drift alone does not establish it',
                scope='ONE fixed quadratic function of the initial LOW mask; not rank-dependent/history-dependent/piecewise potentials')


def check_supplied_fee_table(price,linear,pairs,fees,*,max_cells=1000000):
    """Exact algebraic check against a COMPLETE supplied nonnegative field.

    Caller must separately prove that the table is actual Shellsort
    expected rank fees. No synthetic table is promoted to cost evidence.
    """
    N=len(linear);needed=N*(1<<(N-1)) if N else 0
    if needed>max_cells:return dict(status='UNKNOWN',reason='complete fee-table cell limit')
    if len(fees)!=needed:return dict(status='UNKNOWN',reason='incomplete fee table')
    a=tuple(map(F,linear));b={key:F(v) for key,v in pairs.items()};c=F(price)
    info=quadratic_drift_budget(c,a,b)
    envelopes=[F(0)]*N
    for low in range(1<<N):
        for z in range(N):
            if low>>z&1:continue
            if (low,z) not in fees:return dict(status='UNKNOWN',reason='missing fee-table cell')
            f=F(fees[low,z])
            if f<0:raise ValueError('Nonnegative fee field required')
            q=c+a[z]+sum((v for (i,j),v in b.items()
                           if (i==z and low>>j&1) or (j==z and low>>i&1)),F(0))
            if q<f:return dict(status='VIOLATED',lowMask=low,marker=z,fee=f,drift=q)
            envelopes[z]=max(envelopes[z],f)
    assert info['status']=='nonnegative_drift_only'
    M=sum(envelopes,F(0));L=info['totalCertificateBudget']
    assert M<=2*L
    return dict(status='exact_relative_to_supplied_fee_table',totalCertificateBudget=L,
                positionEnvelopes=envelopes,sumPositionEnvelopes=M,
                halfEnvelopeLower=M/2,
                premise='The supplied COMPLETE table must independently equal actual FULL-macro marginal expectations',
                scope='Certificate-class obstruction, not a lower bound on ONE actual input')


def translated_position_envelope_floor(H,m):
    if any(type(v) is not int for v in (H,m)) or m<1 or H<m*m+1:
        raise ValueError('Integers m>=1,H>=m^2+1 required')
    harmonic=sum((F(1,k) for k in range(1,m+1)),F(0))
    envelope=(H-m*m)*harmonic
    return dict(status='exact_arithmetic',positionsPerSide=H-m*m,harmonic=harmonic,
                sumPositionEnvelopeLower=envelope,
                quadraticTotalBudgetLower=envelope/2,
                normalizedPriceLower=envelope/(4*H),
                premise='Uses393/394 translated and reflected ACTUAL FULL-word harmonic witnesses, one DIFFERENT input per covered position',
                scope='Lower for ALL fixed quadratic LOW-mask certificates only; not actual worst-input moves')


def translated_source(H,m,k,*,reflect=False):
    if any(type(v) is not int for v in (H,m,k)) or m<1 or H<m*m+1 or not 0<=k<=H-1-m*m:
        raise ValueError('Valid393/394 translated source parameters required')
    x=[None]*(2*H)
    for i in range(m):x[k+i]=H+k+i
    for j in range(m):x[H+k+m*(j+1)]=H-m+k+j
    dummy=iter(range(H-m))
    for i in range(H):
        if x[i] is None:x[i]=next(dummy)
    for j in range(k):x[H+j]=H-m+j
    high=iter(range(H+k+m,2*H))
    for j in range(H):
        if x[H+j] is None:x[H+j]=next(high)
    assert sorted(x)==list(range(2*H))
    marker_position=k;marker_rank=H+k
    if reflect:
        x=[2*H-1-v for v in reversed(x)]
        marker_position=2*H-1-k;marker_rank=H-1-k
    return dict(input=tuple(x),markerPosition=marker_position,markerRank=marker_rank,
                scope='ONE ordinary FULL-macro input; different translations/reflections are not one common input')
