"""Exact, first-table-free odd-parent root package; standalone fresh audit."""
import heapq
import itertools
import json
from random import Random


def ceildiv(x,d):
    return -((-x)//d)


def held(x,g):
    return all(x[i]<x[i+g] for i in range(max(0,len(x)-g)))


def rawpass(x,g):
    w=c=0
    for i in range(g,len(x)):
        value=x[i]
        j=i
        while j>=g:
            c+=1
            if x[j-g]<value:
                break
            x[j]=x[j-g]
            j-=g
            w+=1
        x[j]=value
    return w,c,max(0,len(x)-g)


def apery(H,gaps):
    inf=max(gaps)*H+1
    distances=[inf]*H
    distances[0]=0
    queue=[(0,0)]
    while queue:
        value,r=heapq.heappop(queue)
        if value!=distances[r]:
            continue
        for g in gaps:
            s=(r+g)%H
            candidate=value+g
            if candidate<distances[s]:
                distances[s]=candidate
                heapq.heappush(queue,(candidate,s))
    assert max(distances)<inf
    return distances


def construct(h,t):
    H=1<<h
    B=1<<t
    p,ell=B-3,B+3
    J=0
    power=1
    while power<H:
        power*=p
        J+=1
    a=0
    power=1
    while power<ell:
        power*=3
        a+=1
    old=[1<<v for v in range(h)]
    c=1
    modules=[]
    roots=[H+1]
    envelope=[(1<<v)*(1<<ceildiv(h-v,t)) for v in range(h)]
    for j in range(1,J+1):
        cn=c*pow(-p,-1,H)%H
        new=[0]*h
        for v in range(h-1,-1,-1):
            r=cn*(1<<v)%H
            rn=cn*(1<<(v+1))%H
            rf=cn*(1<<(v+t))%H
            ro=c*(1<<v)%H
            qn=new[v+1] if v+1<h else 0
            qf=new[v+t] if v+t<h else 0
            k2=(2*r-rn)//H
            kell=(ell*r-ro-2*rf)//H
            assert 2*r-rn==k2*H and ell*r-ro-2*rf==kell*H
            assert k2>=0 and kell>=-1
            q=max(1,ceildiv(qn-k2,2),ceildiv(old[v]+2*qf-kell,ell))
            new[v]=q
            g=H*q+r
            nextgap=H*qn+rn
            fargap=H*qf+rf
            oldgap=H*old[v]+ro
            assert q<=envelope[v]
            assert 2*g>=nextgap and (2*g-nextgap)%H==0
            assert ell*g>=oldgap+2*fargap
            assert (ell*g-oldgap-2*fargap)%H==0
            word=[g*3**b for b in range(a-1,-1,-1)]
            modules.append((g,nextgap,oldgap,fargap,word))
        roots.append(H*new[0]+cn)
        old=new
        c=cn
    bound=H*((1<<ceildiv(h,t))+1)*(p-1)*(J+1)-H+1
    return dict(H=H,h=h,t=t,J=J,a=a,ell=ell,modules=modules,roots=roots,bound=bound)


def verify(source,program,stats):
    H=program['H']
    x=source[:]
    entryfees=[0,0,0]
    for gap in (H,H+1):
        fee=rawpass(x,gap)
        entryfees=[a+b for a,b in zip(entryfees,fee)]
    assert held(x,H) and held(x,H+1)
    direct=x[:]
    hybrid=x[:]
    n=len(x)
    actualfee=[0,0,0]
    hybridfee=[0,0,0]
    latermoves=0
    for index,(g,nxt,old,far,word) in enumerate(program['modules']):
        for ancestor in (H,nxt,old,far):
            assert ancestor==0 or held(x,ancestor)
        assert held(x,2*g) and held(x,program['ell']*g)
        assert held(direct,2*g) and held(direct,program['ell']*g)
        directfee=rawpass(direct,g)
        assert 4*directfee[0]<=n*(program['ell']-1)
        if index<program['h']:
            for z in word:
                fee=rawpass(hybrid,z)
                hybridfee=[a+b for a,b in zip(hybridfee,fee)]
        else:
            fee=rawpass(hybrid,g)
            hybridfee=[a+b for a,b in zip(hybridfee,fee)]
            latermoves+=fee[0]
        modulemoves=0
        for z in word:
            assert held(x,2*z) and held(x,3*z)
            before=x[:]
            fee=rawpass(x,z)
            assert fee[0]==sum(before[i]>before[i+z] for i in range(max(0,n-z)))
            assert fee[0]<=n//2 and fee[1]<=fee[0]+fee[2]
            actualfee=[a+b for a,b in zip(actualfee,fee)]
            modulemoves+=fee[0]
            stats['real_parent_checks']+=1
        assert x==direct==hybrid and held(x,g)
        assert modulemoves<=directfee[0]
        stats['exact_macro_exits']+=1
        if directfee[0]>n//2:
            stats['direct_macros_above_half_n']+=1
    assert sum(actualfee)<=3*n*program['h']*program['J']*program['a']
    assert sum(hybridfee)<=3*n*program['h']*program['a']+2*latermoves+2*n*program['h']*(program['J']-1)
    assert held(x,H) and all(held(x,g) for g in program['roots'])
    assert all(held(x,g) for g in range(program['bound'],n))
    stats['ordinary_histories']+=1
    stats['actual_moves']+=actualfee[0]
    stats['actual_comparisons']+=actualfee[1]
    stats['actual_scans']+=actualfee[2]
    stats['separately_paid_entry_total']+=sum(entryfees)
    stats['nonidentity_outputs']+=x!=sorted(source)
    stats['hybrid_histories']+=1
    stats['hybrid_moves']+=hybridfee[0]
    stats['hybrid_comparisons']+=hybridfee[1]
    stats['hybrid_scans']+=hybridfee[2]
    stats['later_direct_moves']+=latermoves


def main():
    stats=dict(arithmetic_packages=0,ordinary_histories=0,real_parent_checks=0,
               exact_macro_exits=0,actual_moves=0,actual_comparisons=0,
               actual_scans=0,separately_paid_entry_total=0,
               direct_macros_above_half_n=0,nonidentity_outputs=0,
               exact_apery_bounds=0,exact_partial_row_checkpoints=0,
               hybrid_histories=0,hybrid_moves=0,hybrid_comparisons=0,
               hybrid_scans=0,later_direct_moves=0)
    for h in range(3,129):
        for t in sorted(set((3,min(h,5),min(h,max(3,h.bit_length()-1)),h))):
            program=construct(h,t)
            stats['arithmetic_packages']+=1
            assert len(program['modules'])==h*program['J']
            if h<=10:
                ap=apery(1<<h,program['roots'])
                assert max(ap)-(1<<h)+1<=program['bound']
                stats['exact_apery_bounds']+=1
                H=1<<h
                p=(1<<t)-3
                for j in range(program['J']+1):
                    Q=max(0,ceildiv(H,p**j)-p)
                    M=Q*program['roots'][0]+(p-1)*sum(program['roots'][:j+1])
                    stageap=apery(H,program['roots'][:j+1])
                    assert max(stageap)<=M
                    stats['exact_partial_row_checkpoints']+=1
    for n in range(1,8):
        program=construct(3,3)
        for source in itertools.permutations(range(n)):
            verify(list(source),program,stats)
    rng=Random(20261027211)
    for h in range(3,8):
        for t in sorted(set((3,min(5,h),h))):
            program=construct(h,t)
            for n in (2*(1<<h)+1,(1<<h)**2+1):
                for repetition in range(3):
                    source=list(range(n))
                    rng.shuffle(source)
                    verify(source,program,stats)
    with open('scratch-agent-oct27-global-build-odd-parent-geometric-package-audit.json','w',encoding='utf8') as f:
        json.dump(stats,f,indent=2)
    print(json.dumps(stats,indent=2))


if __name__=='__main__':
    main()
