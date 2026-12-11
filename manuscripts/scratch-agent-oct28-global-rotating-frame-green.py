"""Actual physical recent-frame semigroups, exact Apéry/Green stocks.

Independent construction.  No old main or frozen verifier import.
"""
import heapq,json,math,sys


def apery(H,gens):
    infinity=H*max(gens)+1;w=[0]+[infinity]*(H-1);pq=[(0,0)]
    while pq:
        val,r=heapq.heappop(pq)
        if val!=w[r]:continue
        for g in gens:
            s=(r+g)%H;new=val+g
            if new<w[s]:w[s]=new;heapq.heappush(pq,(new,s))
    assert max(w)<infinity
    return w


def frame(H,B,R,depth,cnew=1):
    rho=2*R+3;lam=rho-B
    modulus=H*R**depth
    cold=cnew*pow(lam,depth,modulus)%modulus
    assert cold%2==1
    generators=[modulus];d=1
    while d<modulus:
        generators.append(modulus+cold*d%modulus);d*=B
    return generators


def stock(H,w):
    # Full AP proxy V_AP=2 old Green; also exact genus/Apéry sum.
    green12=6*sum(w[r]*w[-r%H] for r in range(H))-H*(H*H-1)
    assert green12>=0
    genus=(sum(w)-H*(H-1)//2)//H
    return dict(conductor=max(w)-H+1,genus=genus,
                full_ap_variance_num=green12,full_ap_variance_den=12*H,
                normalized_variance=green12/(12*H**3),
                max_lift=max(w)//H)


def case(B,R,m,maxdepth=3,cnew=1):
    H=B**m;gens=[H];rows=[]
    for depth in range(1,maxdepth+1):
        old=frame(H,B,R,depth,cnew);gens+=old
        w=apery(H,list(set(gens)))
        item=stock(H,w);item.update(depth=depth,generator_count=len(set(gens)),
                                   max_physical_generator=max(gens))
        M=depth*m;L=0
        while 4*math.comb(L+1+M,M)<=H:L+=1
        lower_num=3*L*L*R*R*H**3-H*(H*H-1)
        assert item['full_ap_variance_num']>=lower_num
        assert sum(val<=L*R*H for val in w)<=math.comb(L+M,M)
        item.update(capacity_M=M,capacity_L=L,capacity_lower_num=lower_num,
                    capacity_lower_den=12*H)
        rows.append(item)
    return dict(B=B,R=R,m=m,H=H,cnew=cnew,rows=rows)


def main():
    cases=[]
    parameters=[(4,2,m) for m in (2,3,4,5,6)]+[(8,2,m) for m in (2,3,4)]
    parameters +=[(16,2,2),(16,4,2),(16,4,3),(32,2,2),(32,4,2)]
    for B,R,m in parameters:
        result=case(B,R,m);cases.append(result)
        print(json.dumps(dict(B=B,R=R,m=m,H=B**m,
              stocks=[(r['depth'],r['normalized_variance'],r['conductor']/B**m)
                      for r in result['rows']])),flush=True)
    symbolic=[]
    for T in (1,2,3,7,71):
        for A in (24,32,64):
            B=A**T
            for m in (1,2,7,32):
                H=B**m;M=T*m;L=M*A//12
                if M<2:continue
                assert 4*math.comb(L+M,M)<=H
                assert 48*L>=M*A
                symbolic.append((T,A,m,L))
    out=dict(cases=cases,symbolic_capacity_cases=len(symbolic),
             status='exact Apéry stocks and capacity checks passed')
    with open('scratch-agent-oct28-global-rotating-frame-green-audit.json','w') as f:
        json.dump(out,f,indent=2)


if __name__=='__main__':main()
