"""Mutable analytic-potential laboratory; no theorem asserted by a grid."""
import itertools
import importlib.util
import numpy as np
from scipy.optimize import linprog
spec=importlib.util.spec_from_file_location('flagged','scratch-root-flagged-boundary-count-relaxation.py')
flagged=importlib.util.module_from_spec(spec);spec.loader.exec_module(flagged)

def base2(a,b,c,d):
    if a+b<c+d:
        return base2(c,d,a,b)
    if a<c:
        return 2*a*b-b*b+c*c+2*c*d-d*d
    if b<d:
        return 2*a*c+2*a*d-2*b*b+2*b*c+2*b*d-c*c-2*d*d
    return 2*a*c+2*a*d-b*b+2*b*c-c*c-d*d

def pot2(s):
    a,b,c,d=s[:4]
    return base2(a,b,c,d)+a+b-d

def test_symmetric(k):
    fails=[];edges=0
    for s in itertools.product(range(k+1),repeat=4):
        a,b,c,d=s
        if max(b,d)>min(a,c):continue
        for j in range(4):
            z=list(s);z[j]+=1
            if max(z)>k or max(z[1],z[3])>min(z[0],z[2]):continue
            fee=max(c+d-a-b,0) if j<2 else max(a+b-c-d-1,0)
            fee+=b if j==0 else d if j==2 else 0
            slack=pot2(z)-pot2(s)-2*fee;edges+=1
            if slack<0:fails.append((s,j,slack))
    print('symmetric',k,'edges',edges,'fails',len(fails),'examples',fails[:8])

def features(s):
    a,b,c,d=s[:4]
    return np.array([a,b,c,d,abs(a+b-c-d),abs(a-c),abs(b-d)],float)

def fit_symmetric(k):
    rows=[];rhs=[]
    for s in itertools.product(range(k+1),repeat=4):
        a,b,c,d=s
        if max(b,d)>min(a,c):continue
        for j in range(4):
            z=list(s);z[j]+=1
            if max(z)>k or max(z[1],z[3])>min(z[0],z[2]):continue
            fee=max(c+d-a-b,0) if j<2 else max(a+b-c-d-1,0)
            fee+=b if j==0 else d if j==2 else 0
            rows.append(features(s)-features(z))
            rhs.append(base2(*z)-base2(*s)-2*fee)
    res=linprog(np.zeros(7),A_ub=rows,b_ub=rhs,A_eq=[[1,1,1,1,0,0,0]],b_eq=[1],bounds=[(None,None)]*7,method='highs')
    print('fit',res.message,'coefficients',res.x)

def shiftedbase(s):
    a,b,c,d,A,B=s
    return base2(a,b,c,d)

def flagfeatures(s,k):
    a,b,c,d,A,B=s;phase=A+B
    v=np.zeros(27)
    v[9*phase:9*(phase+1)]=[a,b,c,d,k,1,abs(a-c),abs(b-d),abs(a+b-c-d)]
    return v

def fit_flagged(maxk):
    rows=[];rhs=[];eq=[];eqrhs=[]
    for k in range(1,maxk+1):
        start=(0,0,0,0,0,0);end=(k,k,k,k,1,1)
        eq.append(flagfeatures(start,k));eqrhs.append(0)
        eq.append(flagfeatures(end,k));eqrhs.append(3*k*k+k-shiftedbase(end))
        for counts in itertools.product(range(k+1),repeat=4):
            for A,B in [(0,0),(1,0),(1,1)]:
                s=(*counts,A,B)
                if not flagged.admissible(s,k):continue
                for z,fee,j,anchor in flagged.transitions(s,k):
                    rows.append(flagfeatures(s,k)-flagfeatures(z,k))
                    rhs.append(shiftedbase(z)-shiftedbase(s)-2*fee)
    res=linprog(np.zeros(27),A_ub=rows,b_ub=rhs,A_eq=eq,b_eq=eqrhs,bounds=[(None,None)]*27,method='highs')
    print('flag fit',res.message,'coefficients',None if res.x is None else res.x.reshape(3,9))

def finalpot2(s,k):
    a,b,c,d,A,B=s;delta=a+b-c-d
    if not B:
        h=(a+c-abs(b-d)-abs(delta))//2
    else:
        h=(4*k-a-c-3*abs(b-d)+abs(delta))//2
    return base2(a,b,c,d)+h

def table():
    import sympy as sp
    a,b,c,d,k,A,B=sp.symbols('a b c d k A B')
    vs=[2*a*c+2*a*d-b*b+2*b*c-c*c-d*d,
        2*a*b-b*b+c*c+2*c*d-d*d,
        2*a*c+2*a*d-2*b*b+2*b*c+2*b*d-c*c-2*d*d]
    hs0=[c-b+d,c-b+d,c]
    hs1=[2*k-c-b+d,2*k-c-b+d,2*k-c+2*b-2*d]
    for sign in [1,-1]:
        subs={a:c,b:d,c:a,d:b}
        for r in range(3):
            v=vs[r] if sign==1 else vs[r].subs(subs,simultaneous=True)
            for beta in [0,1]:
                h=(hs0 if beta==0 else hs1)[r]
                if sign==-1:h=h.subs(subs,simultaneous=True)
                delta=a+b-c-d
                fees=[b,b*0,d,d*0]
                fees=[fees[j]+(0 if j<2 else delta-1) if sign==1 else fees[j]+(-delta if j<2 else 0) for j in range(4)]
                fees[0]-=A;fees[1]-=beta
                residual=[]
                for j,x in enumerate([a,b,c,d]):
                    residual.append(sp.expand((v+h).subs(x,x+1)-(v+h)-2*fees[j]))
                print('sign',sign,'branch',r,'beta',beta,':',residual)

def check_final(k):
    edges=0;fails=[]
    for counts in itertools.product(range(k+1),repeat=4):
        for A,B in [(0,0),(1,0),(1,1)]:
            s=(*counts,A,B)
            if not flagged.admissible(s,k):continue
            for z,fee,j,anchor in flagged.transitions(s,k):
                slack=finalpot2(z,k)-finalpot2(s,k)-2*fee;edges+=1
                if slack<0:fails.append((s,j,anchor,slack))
    print('final',k,'edges',edges,'fails',len(fails),fails[:5])

if __name__=='__main__':
    test_symmetric(12)
    fit_symmetric(10)
    fit_flagged(8)
    table()
    check_final(20)
