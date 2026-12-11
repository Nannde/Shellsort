"""Explicit binary endpoint/Abel gauge and an all-arity cubic target dual.

No writes or graph optimization. Reuses the proved287 formula (larger
endpoint); its smaller-endpoint dual adds the explicit binary action.
Positive integer gaps, ordinary finite LOW masks. Exact Fraction math.
"""
from fractions import Fraction


def binary_abel_action(low_positions,word):
    B=frozenset(low_positions);word=tuple(word)
    if any(type(i) is not int or i<0 for i in B):
        raise ValueError('LOW positions must be nonnegative integers')
    if any(type(g) is not int or g<=0 for g in word):
        raise ValueError('Gaps must be positive integers')
    out=B;mass=[sum(out)];fees=[];outputs=[out]
    for g in word:
        counts={}
        for i in out:counts[i%g]=counts.get(i%g,0)+1
        nxt=frozenset(r+g*k for r,c in counts.items() for k in range(c))
        drop=sum(out)-sum(nxt)
        assert drop>=0 and drop%g==0
        fees.append(drop//g);out=nxt;mass.append(sum(out));outputs.append(out)
    action=sum(fees)
    if word:
        abel=Fraction(mass[0],word[0])-Fraction(mass[-1],word[-1])
        abel+=sum((Fraction(1,word[j+1])-Fraction(1,word[j]))*mass[j+1]
                  for j in range(len(word)-1))
    else:abel=Fraction(0)
    assert abel==action
    return dict(action=action,output=out,mass=mass,passFees=fees,
                outputs=outputs,abelValue=abel)


def marked_endpoint_fees(low_positions,marker,word):
    B=frozenset(low_positions);word=tuple(word)
    if type(marker) is not int or marker<0 or marker in B:
        raise ValueError('Marker must be a nonnegative position outside LOW')
    # Run validation and preserve exact BEFORE positions/masks for all stages.
    binary_abel_action(B,word)
    z=marker;small=large=0
    for g in word:
        before=sum(i<z and (z-i)%g==0 for i in B)
        after=sum(i>z and (i-z)%g==0 for i in B)
        small+=z//g-before;large+=after
        total=before+after
        zz=z%g+g*total
        B=binary_abel_action(B,(g,))['output'];z=zz
    return dict(smaller=small,larger=large,outputMarker=z,outputLow=B)


def binary_inversion_area(low_positions):
    B=frozenset(low_positions);K=len(B)
    return sum(B)-K*(K-1)//2


def cubic_larger_potential(counts):
    """Registered287 UC1, evaluated exactly; no old verifier imported."""
    a=tuple(counts);k=len(a)
    if k<2 or any(type(v) is not int or v<0 for v in a):
        raise ValueError('At least two nonnegative integer chain counts required')
    b=[k*a[i]+i for i in range(k)];sb=sum(b);U2=U3=0
    for d in range(1,k):
        dif=[b[i]-b[(i+d)%k] for i in range(k)]
        U2+=d*(k-d)*sum(v*v for v in dif)
        U3+=(k-2*d)*sum(v**3 for v in dif)
    V3=sum((k*v-sb)**3 for v in b)
    return (-Fraction(U2,2*k**4)-Fraction(U3,12*k**4*(k+1))
            +Fraction(V3,6*(k-1)*k**5))


def consecutive_cubic_smaller_dual(low_positions,k):
    """Explicit dual for a final1 on ANY retained k/(k+1)-ideal.

    Returns the registered287 coefficient and gauge-converted potential.
    The representation can use another old graph modulus; no fit/oracle.
    """
    B=frozenset(low_positions)
    if type(k) is not int or k<2:
        raise ValueError('Consecutive anchor k must be at least two')
    if any(type(i) is not int or i<0 for i in B):
        raise ValueError('LOW positions must be nonnegative integers')
    if any(i-h>=0 and i-h not in B for i in B for h in (k,k+1)):
        raise ValueError('LOW set must be a retained k/(k+1)-ideal')
    a=tuple(sum(i%k==r for i in B) for r in range(k))
    assert B==frozenset(r+k*j for r in range(k) for j in range(a[r]))
    return dict(price=Fraction(k*k-1,6),
                potential=cubic_larger_potential(a)+binary_inversion_area(B),
                largerPotential=cubic_larger_potential(a),
                action=binary_inversion_area(B),counts=a,
                scope='All-arity registered287 dual transported to actual smaller-endpoint fees')
