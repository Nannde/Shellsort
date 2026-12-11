"""Full-support macro source with a highly connected imbalanced active graph.

No writes. Explicit ternary marker and ordinary distinct-key realization.
The random WORD lower is proved by one first-active-color conditioning
event. It is not a whole-input superlinear expected-move lower.
"""
from fractions import Fraction


def connected_macro_core_source(m,J,*,max_positions=200000):
    if type(m) is not int or type(J) is not int or m<2 or J<2*m*m+2:
        raise ValueError('Require integers m>=2, J>=2m²+2')
    H=J+m
    if 2*H>max_positions:
        return dict(status='UNKNOWN',reason='explicit source position limit')
    sources=list(range(m))+list(range(m*m+1,J+1))
    sinks=[m*j for j in range(1,m+1)]+list(range(J,J+m))
    code=[0]*H+[2]*H
    for i in sources:code[i]=2
    for j in sinks:code[H+j]=0
    code[0]=1
    lows=[i for i,v in enumerate(code) if v==0]
    highs=[i for i,v in enumerate(code) if v==2]
    x=[None]*(2*H)
    for rank,i in enumerate(lows):x[i]=rank
    marker=len(lows);x[0]=marker
    for rank,i in enumerate(highs,marker+1):x[i]=rank
    P=J-m*m+m;Q=2*m
    active=list(range(J+m-m*m-1))+list(range(J-m+1,J+m))
    good=list(range(m*m+1,J-m*m))
    assert len(set(active))==J-m*m+3*m-2
    assert len(good)==J-2*m*m-1
    p=Fraction(len(good),len(active))
    harmonic=sum((Fraction(1,j) for j in range(1,m+1)),Fraction(0))
    return dict(status='exact',m=m,J=J,H=H,input=tuple(x),code=tuple(code),
                markerRank=marker,sources=sources,sinks=sinks,
                activeSourceCount=P,activeSinkCount=Q,
                activeColors=active,goodFirstActiveColors=good,
                goodProbability=p,conditionalMarkerMean=(1+harmonic)/2,
                markerMeanLower=p*(1+harmonic)/2,
                vertexConnectivity=m,maximumMatchingSize=2*m,
                scope='One fixed ordinary input, uniform permutation of ALL H macro colors')
