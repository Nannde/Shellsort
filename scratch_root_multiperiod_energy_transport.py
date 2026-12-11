"""Exact real-valued periodic sorting and retained divisor energy transport.

Generalized real periodic arrays are analytic comparison states. The actual
Shellsort input remains an ordinary distinct-key permutation. No INPUT law
is reset, and no claim that low-period tail energy is small is implicit.
"""
from fractions import Fraction as F
from math import gcd


def project(v,d):
    k=len(v)
    if k%d:raise ValueError('divisor period required')
    means=[sum((F(v[i]) for i in range(r,k,d)),F(0))/ (k//d) for r in range(d)]
    return tuple(means[i%d] for i in range(k))


def energy(v):return sum((F(x)**2 for x in v),F(0))


def distance(v,w):
    if len(v)!=len(w):raise ValueError('matching periods required')
    return energy([F(x)-F(y) for x,y in zip(v,w)])


def real_step(v,q):
    """Canonical complete periodic chain sort, allowing rational value ties."""
    if q<1:raise ValueError('positive gap required')
    v=tuple(map(F,v));k=len(v);d=gcd(k,q);T=k//d;P=T*q;out=[None]*k
    for r in range(d):
        indices=[(r+j*q)%k for j in range(T)]
        values=[v[i]+j*q for j,i in enumerate(indices)]
        residues=sorted(x%P for x in values)
        shift=(sum(values)-sum(residues))/P
        assert shift.denominator==1
        turns,rotation=divmod(int(shift),T)
        ordered=residues[rotation:]+[x+P for x in residues[:rotation]]
        for j,i in enumerate(indices):out[i]=ordered[j]+turns*P-j*q
        assert sum(out[i] for i in indices)==sum(v[i] for i in indices)
    assert all(x is not None for x in out)
    assert all(q+out[(i+q)%k]-out[i]>=0 for i in range(k))
    assert energy(out)<=energy(v)
    return tuple(out)


def independent_rank_span(v,q):
    v=tuple(map(F,v));k=len(v);span=max(v)-min(v);maxlag=int(span//q)
    return sum((max(F(0),v[i]-v[(i+a*q)%k]-a*q)
                for i in range(k) for a in range(1,maxlag+1)),F(0))


def atom_energies(v):
    k=len(v)
    if k<2 or k&(k-1):raise ValueError('power-two period required')
    U={};d=1
    while d<=k:U[d]=energy(project(v,d));d*=2
    atoms={d:U[2*d]-U[d] for d in U if d<k}
    assert all(x>=0 for x in atoms.values())
    assert sum(atoms.values(),F(0))==energy(v)-U[1]
    return dict(projection=U,atoms=atoms)


def divisor_drift_upper(v,d,h):
    k=len(v)
    if k<2 or k&(k-1) or k%d or d>=k or h<2*(k//d):
        raise ValueError('proper power-two divisor and h>=2k/d required')
    data=atom_energies(v);V=energy(v)-data['projection'][d];A=data['atoms'][d]
    return energy(v)-(V+A)/16+F(k*(d*h)**2,4)


def robust_drift_upper(v,d,h):
    k=len(v)
    if k<2 or k&(k-1) or d<2 or k%d or h<2*d or sum(v)!=0:
        raise ValueError('zero charge; power-two divisor >=2; h>=2d required')
    U=energy(project(v,d));V=energy(v)-U
    return dict(sharp=F(495,512)*U+33*V+F(33*k*h*h,128),
                coarse=F(31,32)*energy(v)+33*V+F(k*h*h,3),
                low_energy=U,tail_energy=V)


def swap_orbit(v,i,g):
    """One orbit of actual inverted conceptual g-adjacent exchanges."""
    k=len(v);i%=k;j=(i+g)%k;delta=F(v[i])-F(v[j])-g
    if i==j or delta<=0:raise ValueError('a distinct-residue inverted pair required')
    out=list(map(F,v));out[i]-=delta;out[j]+=delta
    assert energy(v)-energy(out)==2*g*delta
    return tuple(out),delta


def predicted_projection_increment(v,d,i,g,delta):
    k=len(v);r=i%d;s=(i+g)%d
    if r==s:return F(0)
    z=[sum((F(v[j]) for j in range(a,k,d)),F(0)) for a in range(d)]
    return F(d,k)*(2*delta*(z[s]-z[r])+2*delta*delta)


def conditional_cooling_budget(k,d,h0,H,initial_mean_Q,initial_mean_tail):
    """A proved tail moment is a PREMISE, never inferred from a sample."""
    if k<2 or k&(k-1) or d<2 or k%d or H<max(256,2*d) or h0<1:
        raise ValueError('valid power-two periods and temperatures required')
    if initial_mean_Q<0 or initial_mean_tail<0:
        raise ValueError('nonnegative certified moments required')
    if initial_mean_Q>64*k*h0*h0 or 99*initial_mean_tail>k*H*H:
        return dict(status='NOT_APPLICABLE',reason='unproved/insufficient moment premise')
    ts=[];h=h0
    while h>=H:
        ts.append(h);h=(127*h+127)//128
    return dict(status='CONDITIONAL_COOLING_BOUND',temperatures=tuple(ts),
                W=16*k*len(ts)+17*k*H,passes=len(ts)+1,
                premise='whole ensemble actual Q/tail moments must be proved; then final gap1 sorts')
