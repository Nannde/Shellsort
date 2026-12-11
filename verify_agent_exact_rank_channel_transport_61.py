"""Finite exact occupation, trace-channel, mask, and mixed transport checks."""
import itertools
import json
from pathlib import Path
from verify_agent_rank_normalized_large_birth_61 import source


def K(i,j,d):return int(i<j and (j-i)%d==0)
def F(x,d):return int(x>0 and x%d==0)
def bil(x,y,d):return sum(x[i]*y[j] for i in range(len(x)) for j in range(i+d,len(x),d))
def diff(x,y):return [a-b for a,b in zip(x,y)]
def lca(x,y):
    width=1<<(x^y).bit_length()
    return width,(x//width)*width
def inside(x,J):return J[1]<=x<J[1]+J[0]
def upper(x,J):return J[1]+J[0]//2<=x<J[1]+J[0]
def lower(x,J):return J[1]<=x<J[1]+J[0]//2
def contained(J,H):return H[1]<=J[1] and J[1]+J[0]<=H[1]+H[0]


def fields(a,J):
    R=[int(upper(x,J)) for x in a];L=[int(lower(x,J)) for x in a]
    return R,L,[x*r for x,r in zip(a,R)],[x*l for x,l in zip(a,L)]
def values(a,J,d):
    R,L,R1,L1=fields(a,J)
    return bil(R,L,d),bil(R1,L,d)-bil(R,L1,d)


def trace(a,q):
    b=list(a);out=[]
    for i in range(q,len(b)):
        j=i
        while j>=q and b[j-q]>b[j]:
            before=b[:];u,v=j-q,j;x,y=b[u],b[v]
            b[u],b[v]=y,x
            out.append((before,b[:],u,v,x,y));j-=q
    return b,out


def check(a,q,d):
    n=len(a);P=1<<(n-1).bit_length()
    nodes=[(w,base) for w in (1<<m for m in range(1,P.bit_length())) for base in range(0,P,w)]
    b,events=trace(a,q)
    initial={(a[i],a[j]) for i in range(n) for j in range(i+q,n,q) if a[i]>a[j]}
    paid={(x,y) for _,_,_,_,x,y in events}
    assert len(paid)==len(events) and paid==initial
    oldpos={x:i for i,x in enumerate(a)};newpos={x:i for i,x in enumerate(b)}
    assert all((newpos[x]-oldpos[x])%q==0 for x in a)
    atom_checks=0
    for J in nodes:
        R,L,R1,L1=fields(a,J);Rt,Lt,R1t,L1t=fields(b,J)
        dR,dL,dR1,dL1=diff(Rt,R),diff(Lt,L),diff(R1t,R1),diff(L1t,L1)
        c,s=values(a,J,d);ct,st=values(b,J,d)
        mixed=bil(dR,dL,d)
        assert ct-c==bil(dR,L,d)+bil(R,dL,d)+mixed
        weighted_mixed=bil(dR1,dL,d)-bil(dR,dL1,d)
        assert st-s==bil(dR1,L,d)+bil(R1,dL,d)-bil(dR,L1,d)-bil(R,dL1,d)+weighted_mixed
        M=[x+y for x,y in zip(R,L)];Mt=[x+y for x,y in zip(Rt,Lt)]
        counts=[sum(R[r::d]) for r in range(d)]
        assert c==bil(R,M,d)-sum(z*(z-1)//2 for z in counts)
        assert bil(Rt,Mt,d)-bil(R,M,d)==bil(dR,M,d)+bil(R,diff(Mt,M),d)+bil(dR,diff(Mt,M),d)
        eps=[]
        for before,after,u,v,x,y in events:
            oldc,olds=values(before,J,d);newc,news=values(after,J,d)
            atom=-int(q%d==0 and lca(x,y)==J)
            spanatom=atom*(x-y)
            for w,z in enumerate(before):
                if z in (x,y):continue
                def h(key,t):return K(t,w,d) if key>z else K(w,t,d)
                for key,fr,to in ((x,u,v),(y,v,u)):
                    if lca(key,z)==J:
                        delta=h(key,to)-h(key,fr)
                        atom+=delta;spanatom+=abs(key-z)*delta
            assert newc-oldc==atom and news-olds==spanatom
            H=lca(x,y)
            if not contained(J,H):assert newc==oldc
            if contained(H,J) and H!=J:
                r,l,_,_=fields(before,J)
                if upper(x,J):
                    export=(x-y)*sum((K(v,w,d)-K(u,w,d))*l[w] for w in range(n))
                else:
                    export=-(x-y)*sum(r[w]*(K(w,v,d)-K(w,u,d)) for w in range(n))
                assert news-olds==export
            eps.append((u,int(upper(x,J))-int(upper(y,J)),int(lower(x,J))-int(lower(y,J)),
                x*int(upper(x,J))-y*int(upper(y,J)),x*int(lower(x,J))-y*int(lower(y,J))))
            atom_checks+=1
        four=mixed_four=0
        for us,er,el,er1,el1 in eps:
            for ut,tr,tl,tr1,tl1 in eps:
                D=ut-us;psi=2*F(D,d)-F(D-q,d)-F(D+q,d)
                assert psi==K(us+q,ut+q,d)-K(us+q,ut,d)-K(us,ut+q,d)+K(us,ut,d)
                four+=er*tl*psi
                mixed_four+=(er1*tl-er*tl1)*psi
        assert four==mixed and mixed_four==weighted_mixed
        # Net birth/death and four-corner route multiplicity-one identity.
        births=deaths=rectangles=0
        for x in range(n):
            if not upper(x,J):continue
            for y in range(n):
                if not lower(y,J):continue
                old=K(oldpos[x],oldpos[y],d);new=K(newpos[x],newpos[y],d)
                births+=max(new-old,0);deaths+=max(old-new,0)
                rectangles+=new-K(newpos[x],oldpos[y],d)-K(oldpos[x],newpos[y],d)+old
        assert ct-c==births-deaths and rectangles==mixed
    return len(events),len(nodes),atom_checks


def main():
    passes=swaps=channels=atoms=0
    for n in range(2,6):
        for a in itertools.permutations(range(n)):
            for q in range(1,n):
                for d in range(1,n+1):
                    x,y,z=check(a,q,d)
                    passes+=1;swaps+=x;channels+=y;atoms+=z
    for n in (16,32):
        a,_=source(n)
        for d in (1,2,4,8):
            x,y,z=check(a,n//2,d)
            passes+=1;swaps+=x;channels+=y;atoms+=z
    retained=[0,1,5,7,4,8,2,6,9,10,11,3]+list(range(12,28))
    x,y,z=check(retained,9,4)
    passes+=1;swaps+=x;channels+=y;atoms+=z
    audit=dict(all_checks_passed=True,complete_passes=passes,paid_swaps=swaps,
        whole_pass_channel_checks=channels,atomic_channel_checks=atoms,
        scope='Exact finite identities and route multiplicities only; no temporal packing or rank upper.')
    Path('scratch-agent-exact-rank-channel-transport-audit-61.json').write_text(json.dumps(audit,indent=2)+'\n')
    print(json.dumps(audit,indent=2))


if __name__=='__main__':main()
