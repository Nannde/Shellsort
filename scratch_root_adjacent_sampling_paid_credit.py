"""Actual adjacent acquisition, monotone sampling and composable skip credits."""
from fractions import Fraction


def inversions(x):
    return sum(a>b for i,a in enumerate(x) for b in x[i+1:])


def held(x,q):
    return all(x[i]<x[i+q] for i in range(len(x)-q))


def acquisition_inventory(x,q):
    N=len(x);p=q+1
    if not (2<=q and p<N and held(x,q)):
        raise ValueError("require legal adjacent gap and actual q-held entry")
    I=inversions(x)
    W=sum(x[i]>x[i+d] for d in range(p,N,p) for i in range(N-d))
    E=sum((q-a)*sum(x[i]>x[i+a*p] for i in range(max(0,N-a*p)))
          for a in range(1,q))
    T=sum(min(a,q)*sum(x[i]>x[i+a*p] for i in range(N-a*p))
          for a in range(1,(N-1)//p+1))
    assert T==q*W-E
    R=I-p*W+E
    assert R>=0
    Z=sum((q-a)*max(0,N-a*p) for a in range(1,q))
    J=min(Fraction(N*(N-1),2),Fraction(N*q*(q-1),4))
    return dict(I=I,W=W,E=E,T=T,samplingSlack=R,Z=Z,J=J)


def literal_pass(x,g):
    """Insertion via adjacent-in-g-chain conceptual swaps; count every middle key."""
    a=list(x);W=C=B=0;N=len(a)
    if not 0<g<N:raise ValueError("illegal gap")
    for i in range(g,N):
        j=i
        while j>=g:
            C+=1
            if a[j-g]<a[j]:break
            lo=a[j];hi=a[j-g]
            B+=sum(lo<a[k]<hi for k in range(j-g+1,j))
            a[j-g],a[j]=a[j],a[j-g]
            W+=1;j-=g
    return tuple(a),W,C,B


def whole_word_certificate(x,word):
    """Use only constraints acquired by the fixed actual prefix to select events."""
    N=len(x);current=tuple(x);I0=inversions(x)
    acquired=[];rows=[];Wtotal=Ctotal=Btotal=scan=0
    for j,g in enumerate(word):
        yes=[False]*N;yes[0]=True
        for d in range(1,N):
            yes[d]=any(d>=h and yes[d-h] for h in acquired)
        selected=g>=3 and yes[g-1]
        info=acquisition_inventory(current,g-1) if selected else None
        before=inversions(current)
        y,W,C,B=literal_pass(current,g)
        after=inversions(y)
        assert before-after==W+2*B
        if selected:
            q=g-1
            assert W==info["W"] and after<=info["J"]
            assert 2*B==q*W-info["E"]-after+info["samplingSlack"]
            assert 2*B+after==info["T"]+info["samplingSlack"]
            joint=[False]*N;joint[0]=True
            for d in range(1,N):
                joint[d]=any(d>=h and joint[d-h] for h in acquired+[g])
            jointJ=min(info["J"],Fraction(N*sum(not v for v in joint[1:]),2))
            assert after<=jointJ
            info.update(q=q,index=j,Wactual=W,Iafter=after,B=B,jointJ=jointJ)
        rows.append(info)
        current=y;acquired.append(g)
        Wtotal+=W;Ctotal+=C;Btotal+=B;scan+=N-g
    selected=[r for r in rows if r is not None]
    Ifinal=inversions(current)
    left=Wtotal+sum(r["q"]*r["Wactual"]+r["samplingSlack"] for r in selected)
    right=(I0-Ifinal+sum(r["E"]+r["Iafter"] for r in selected)
           -2*(Btotal-sum(r["B"] for r in selected)))
    assert left==right
    assert (Wtotal+sum(r["T"]+r["samplingSlack"] for r in selected)
            ==I0-Ifinal+sum(r["Iafter"] for r in selected)
              -2*(Btotal-sum(r["B"] for r in selected)))
    assert (Wtotal+sum(r["T"] for r in selected)
            <=I0-Ifinal+sum(r["jointJ"] for r in selected))
    ceiling=I0-Ifinal+sum(r["Z"]+r["J"] for r in selected)
    assert Wtotal+sum(r["q"]*r["Wactual"] for r in selected)<=ceiling
    assert Ctotal+sum(r["q"]*r["Wactual"] for r in selected)<=ceiling+scan
    expensive=[r for r in selected if 2*r["Wactual"]>=3*N*(r["q"]-1)]
    assert (2*Wtotal+sum(r["q"]*r["Wactual"] for r in expensive)
            <=2*(I0-Ifinal))
    clearing=[r for r in selected if r["T"]>0 and 2*r["Iafter"]<=r["T"]]
    assert 2*Wtotal+sum(r["T"] for r in clearing)<=2*(I0-Ifinal)
    return dict(W=Wtotal,C=Ctotal,B=Btotal,I0=I0,Ifinal=Ifinal,
                selected=selected,expensive=expensive,clearing=clearing,
                scan=scan,ceiling=ceiling,output=current)
