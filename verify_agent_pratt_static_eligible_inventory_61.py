"""Independent static inventory and birth-gap checks, not a rate benchmark."""

def pratt_word(B):
    out=set()
    two=1
    while two<B:
        q=two
        while q<B:
            out.add(q)
            q*=3
        two*=2
    return sorted(out,reverse=True)


def birth(B):
    word=pratt_word(B)
    semigroup=bytearray(B)
    semigroup[0]=1
    beta=[-1]*B
    beta[0]=0
    gap=[0]*B
    for j,h in enumerate(word,1):
        for u in range(h,B):
            if semigroup[u-h] and not semigroup[u]:
                semigroup[u]=1
                beta[u]=j
                gap[u]=h
    assert all(x>=0 for x in beta)
    return word,beta,gap


def floor_log(n,base):
    power=1
    exponent=0
    while power*base<=n:
        power*=base
        exponent+=1
    return exponent


def check(B):
    word,beta,H=birth(B)
    LB=max(3,3*(floor_log(B-1,2)+1))
    NB=(floor_log(B-1,2)+1)*(floor_log(LB,3)+1)
    incoming=[0]*B
    bandmass={}
    bandedges={}
    edges=[]
    for u in range(1,B):
        h=H[u]
        assert u<LB*h
        bandmass[h]=bandmass.get(h,0)+1
    for j,q in enumerate(word,1):
        for u in range(q,B):
            v=u-q
            if beta[u]==beta[v]>j:
                assert H[u]==H[v] and q>H[u]
                assert q<LB*H[u]
                incoming[u]+=1
                bandedges[H[u]]=bandedges.get(H[u],0)+1
                edges.append((v,u,q,H[u]))
    assert all(count<=NB for count in incoming)
    assert len(edges)<=(B-1)*NB
    for h,mass in bandmass.items():
        assert mass<=h
        same=[u for u in range(1,B)if H[u]==h]
        assert len({u%h for u in same})==mass
        assert bandedges.get(h,0)<=min(mass*NB,mass*(mass-1)//2)
    for p in (2,3):
        assert all(H[p*u]==p*H[u] for u in range(1,(B-1)//p+1))
    for v,u,q,h in edges:
        for p in (2,3):
            if p*u<B:
                assert H[p*u]==H[p*v]==p*h
                assert p*q>p*h
    return len(edges),sum(incoming)


def main():
    cases=edges=0
    for B in list(range(2,129))+[256,512,1024,2048,4096]:
        ee,ii=check(B)
        assert ee==ii
        edges+=ee
        cases+=1
    _,beta,H=birth(64)
    assert H[8]==H[26]==H[35]==8
    assert 35-8==27 and 35-26==9
    assert beta[35]>pratt_word(64).index(27)+1
    assert beta[35]>pratt_word(64).index(9)+1
    print(f"passed {cases} full truncated Pratt instances and {edges} "
          "eligible edges; analytic locality/inventory bounds, band residue "
          "uniqueness, exact smooth birth scaling and local-count counterexample")
    print("no rate extrapolation or actual total-cost claim")


if __name__=='__main__':
    main()
