"""Fresh one-hop edge-debt and signed hierarchical actual-history audit."""
import itertools,json,math
from random import Random


def edges(x,g):return [(x[i],x[j]) for i in range(len(x)) for j in range(i+g,len(x),g) if x[i]>x[j]]
def psi(S):return sum(math.log2(v.bit_count()) for v in S.values())
def make(I):return {k:1<<k for k in I}


def advance(S,EE,U,stats):
    old=S.copy();I=set(old);E=[(a,b) for a,b in EE if a in I and b in I]
    before=psi(S);debt=0.0
    degree={k:0 for k in I}
    for a,b in E:
        S[a]|=old[b];S[b]|=old[a];degree[a]+=1;degree[b]+=1
        sa,sb=old[a].bit_count(),old[b].bit_count();union=(old[a]|old[b]).bit_count()
        assert 0<=math.log2((sa+sb)/union)<=1+1e-12
        debt+=math.log2((sa+sb)/union)
    for a,b in E:
        # Exact integer form of l_a+l_b>=2-2eta.
        sa,sb=old[a].bit_count(),old[b].bit_count();union=(old[a]|old[b]).bit_count()
        assert S[a].bit_count()*S[b].bit_count()*(sa+sb)**2>=4*sa*sb*union**2
    inc=psi(S)-before
    D=2*debt/U if U else 0.0
    surplus=inc+D-2*len(E)/U if U else 0.0
    assert inc>=-1e-9 and surplus>=-1e-8
    assert all(S[k]>>k&1 for k in S)
    stats['local_edge_checks']+=len(E);stats['positive_edge_overlap']+=sum(bool(old[a]&old[b]) for a,b in E)
    return len(E),inc,D,surplus


def rawpass(x,g):
    w=c=0
    for i in range(g,len(x)):
        val=x[i];z=i
        while z>=g:
            c+=1
            if x[z-g]<val:break
            x[z]=x[z-g];z-=g;w+=1
        x[z]=val
    return w,c,max(0,len(x)-g)


def history(source,word,stats):
    n=len(source);x=list(source);ledgers={tuple(range(n)):make(range(n))}
    weighted=refund=debt=surplus=G=0.0
    for t,g in enumerate(word):
        if t%3==1:
            before=psi_all(ledgers);new={}
            for I,S in ledgers.items():
                if len(I)==1:new[I]=S;continue
                mid=len(I)//2
                for child in (I[:mid],I[mid:]):
                    mask=sum(1<<k for k in child)
                    new[child]={k:S[k]&mask for k in child}
            ledgers=new;refund+=before-psi_all(ledgers);stats['refinements']+=1
        EE=edges(x,g);deg=[0]*n
        for a,b in EE:deg[a]+=1;deg[b]+=1
        U=max(deg,default=0);chosen=t%4!=2
        for I,S in ledgers.items():
            e,inc,D,slack=advance(S,EE,U,stats)
            if chosen and U:
                weighted+=e/U;debt+=D;surplus+=slack
            elif not chosen:G+=inc
        fee=rawpass(x,g);assert fee[0]==len(EE)
        assert abs(weighted-.5*(psi_all(ledgers)+refund+debt-surplus-G))<1e-8
        for key,value in zip(('moves','comparisons','scans'),fee):stats[key]+=value
        stats['passes']+=1
    stats['histories']+=1


def psi_all(ledgers):return sum(psi(S) for S in ledgers.values())


def immediate(source,g,stats):
    n=len(source);I=list(range(n));mid=n//2;childmap={k:int(k>=mid) for k in I}
    EE=edges(source,g);deg=[0]*n
    for a,b in EE:deg[a]+=1;deg[b]+=1
    U=max(deg,default=0);S=make(I);advance(S,EE,U,stats)
    refund=0.0
    for k in I:
        mask=sum(1<<a for a in I if childmap[a]==childmap[k])
        refund+=math.log2(S[k].bit_count()/(S[k]&mask).bit_count())
    cross=sum(childmap[a]!=childmap[b] for a,b in EE)
    bound=2*cross
    assert refund<=bound+1e-8
    stats['immediate_split_checks']+=1


def parallel(source,word,stats):
    n=len(source);I=list(range(n));mid=n//2;children=(I[:mid],I[mid:])
    P=make(I);C=[make(ch) for ch in children];x=list(source);F=0.0
    for g in word:
        EE=edges(x,g);deg=[0]*n
        for a,b in EE:deg[a]+=1;deg[b]+=1
        U=max(deg,default=0)
        ep,ip,dp,sp=advance(P,EE,U,stats)
        cs=[advance(S,EE,U,stats) for S in C]
        Fnext=psi(P)-sum(psi(S) for S in C)
        assert Fnext>=-1e-8
        for S in C:assert all(S[k]&~P[k]==0 for k in S)
        if U:
            assert abs(2*(ep-sum(c[0] for c in cs))/U
                       -(Fnext-F+dp-sum(c[2] for c in cs)-sp+sum(c[3] for c in cs)))<1e-8
        F=Fnext;rawpass(x,g);stats['parallel_commutators']+=1


def main():
    rng=Random(2810283)
    stats=dict(histories=0,passes=0,moves=0,comparisons=0,scans=0,refinements=0,
               local_edge_checks=0,positive_edge_overlap=0,immediate_split_checks=0,
               parallel_commutators=0)
    for n in range(2,7):
        for x in itertools.permutations(range(n)):
            word=[rng.randrange(1,n) for _ in range(10)]+[1]
            history(x,word,stats);immediate(x,max(1,n//3),stats);parallel(x,word,stats)
    for n in (8,16,32):
        for _ in range(20):
            x=list(range(n));rng.shuffle(x);word=[rng.randrange(1,n) for _ in range(16)]+[1]
            history(x,word,stats);immediate(x,rng.randrange(1,n),stats);parallel(x,word,stats)
    out=dict(stats=stats,status='all local-neighbourhood signed-history checks passed')
    with open('scratch-agent-oct28-global-local-overlap-ledger-audit.json','w') as f:json.dump(out,f,indent=2)
    print(json.dumps(out,indent=2))


if __name__=='__main__':main()
