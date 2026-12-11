"""Fresh I-induced witness, strict-colour and parent/child commutator checks."""
import itertools,json,math
from random import Random


def held(x,g):return all(x[i]<x[i+g] for i in range(max(0,len(x)-g)))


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


def edges(x,g):
    return [(x[i],x[j]) for i in range(len(x))
            for j in range(i+g,len(x),g) if x[i]>x[j]]


def make(I):return {k:1<<k for k in I}
def psi(S):return sum(math.log2(s.bit_count()) for s in S.values())


def advance(S,EE,colour,U,stats):
    I=set(S);E=[(a,b) for a,b in EE if a in I and b in I]
    adj={k:[] for k in I}
    for a,b in E:adj[a].append(b);adj[b].append(a)
    before=psi(S);debt=0.0;seen=set()
    for key in I:
        if key in seen or not adj[key]:continue
        todo=[key];seen.add(key);C=[]
        while todo:
            a=todo.pop();C.append(a)
            for b in adj[a]:
                if b not in seen:seen.add(b);todo.append(b)
        unions={};nc={};union=0
        for k in C:
            c=colour[k];unions[c]=unions.get(c,0)|S[k];nc[c]=nc.get(c,0)+1;union|=S[k]
        n=len(C);A=union.bit_count();Z=sum(a.bit_count() for a in unions.values())
        oldprod=math.prod(S[k].bit_count() for k in C)
        ec=sum(a in C for a,b in E)
        assert Z**n*math.prod(c**c for c in nc.values())>=n**n*oldprod
        assert (1<<(2*ec))*oldprod**U<=Z**(n*U)
        debt+=n*math.log2(Z/A)
        for k in C:S[k]=union
        stats['induced_components']+=1
        stats['overlapping_induced_components']+=Z>A
    inc=psi(S)-before
    surplus=inc+debt-2*len(E)/U if U else 0.0
    assert surplus>=-1e-8
    assert all(S[k]>>k&1 for k in I)
    return len(E),inc,debt,surplus


def actual(x,g,stats):
    EE=edges(x,g);degree=[0]*len(x)
    for a,b in EE:degree[a]+=1;degree[b]+=1
    U=max(degree,default=0)
    B=next((b for b in range(2,len(x)+1) if held(x,b*g)),max(2,len(x)))
    position={k:i for i,k in enumerate(x)}
    colour={k:(i//g)%B for k,i in position.items()}
    assert all(colour[a]!=colour[b] for a,b in EE)
    y=x[:];fee=rawpass(y,g);assert fee[0]==len(EE)
    for name,value in zip(('moves','comparisons','scans'),fee):stats[name]+=value
    stats['actual_passes']+=1
    return y,EE,colour,U


def general(source,word,rng,stats):
    x=list(source);n=len(x)
    lo=rng.randrange(max(1,n//3));hi=rng.randrange(max(lo+2,2*n//3),n+1)
    I=list(range(lo,hi));mid=len(I)//2;children=(I[:mid],I[mid:])
    parent=make(I);child=[make(a) for a in children]
    oldF=0.0;crossweighted=debt_difference=surplus_difference=0.0
    for g in word:
        y,EE,colours,U=actual(x,g,stats)
        P=advance(parent,EE,colours,U,stats)
        C=[advance(S,EE,colours,U,stats) for S in child]
        for S in child:
            mask=sum(1<<k for k in S)
            assert all(S[k]&~parent[k]==0 and S[k]&~mask==0 for k in S)
        F=psi(parent)-sum(psi(S) for S in child);assert F>=-1e-8
        cross=P[0]-sum(c[0] for c in C)
        if U:
            assert abs(2*cross/U-(F-oldF+P[2]-sum(c[2] for c in C)
                                  -P[3]+sum(c[3] for c in C)))<1e-8
            crossweighted+=2*cross/U
            debt_difference+=P[2]-sum(c[2] for c in C)
            surplus_difference+=P[3]-sum(c[3] for c in C)
        assert abs(crossweighted-F-debt_difference+surplus_difference)<1e-8
        oldF=F;x=y;stats['commutator_checks']+=1
    stats['arbitrary_histories']+=1


def strict(B,m,R,rng,stats):
    H=B**m;n=4*H+7;x=list(range(n));rng.shuffle(x)
    for g in [R*H]+[R*H+B**j for j in range(m-1,-1,-1)]+[H]:
        fee=rawpass(x,g);stats['paid_entry_total']+=sum(fee)
    originpos={key:i for i,key in enumerate(x)}
    I=list(range(n//4,3*n//4));S=make(I);weighted=0.0
    for j in range(m-1,-1,-1):
        d=B**j;g=H+d
        assert held(x,B*g) and held(x,(B+1)*g)
        positions={key:i for i,key in enumerate(x)}
        for key,support in S.items():
            for origin in I:
                if support>>origin&1:
                    assert originpos[origin]%(B*d)==positions[key]%(B*d)
                    stats['strict_residue_incidences']+=1
        y,EE,colours,U=actual(x,g,stats)
        assert U<=B*(B-1)
        e,inc,debt,surplus=advance(S,EE,colours,U,stats)
        assert abs(debt)<1e-8
        if U:weighted+=e/U
        assert weighted<=len(I)*math.log2(len(I))/2+1e-8
        x=y
    stats['strict_rows']+=1


def main():
    rng=Random(2810282)
    stats=dict(arbitrary_histories=0,strict_rows=0,actual_passes=0,moves=0,
               comparisons=0,scans=0,paid_entry_total=0,induced_components=0,
               overlapping_induced_components=0,commutator_checks=0,
               strict_residue_incidences=0)
    for n in range(3,7):
        for x in itertools.permutations(range(n)):
            general(x,[rng.randrange(1,n) for _ in range(7)]+[1],rng,stats)
    for n in (8,16,32):
        for _ in range(20):
            x=list(range(n));rng.shuffle(x)
            general(x,[rng.randrange(1,n) for _ in range(11)]+[1],rng,stats)
    for B,m,R in ((2,4,2),(4,2,2),(4,3,2),(4,3,4),(8,2,2),(8,2,8)):
        for _ in range(4):strict(B,m,R,rng,stats)
    result=dict(stats=stats,status='all induced and parallel-history checks passed')
    with open('scratch-agent-oct28-global-induced-packet-witness-audit.json','w') as f:
        json.dump(result,f,indent=2)
    print(json.dumps(result,indent=2))


if __name__=='__main__':main()
