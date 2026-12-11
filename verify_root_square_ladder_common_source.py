"""Independent window algebra and literal finite histories for square ladders."""
from pathlib import Path
import hashlib,json


def value(x,i):
    K=len(x)
    return x[i%K]+K*(i//K)


def position_map(r,q,i,which):
    K=r*r;t=(pow(q,-1,K)*i)%K
    a,s=divmod(t,r)
    if which=='A':return i+q*(r-1-2*s)
    return i+r*q*(r-1-2*((a-s)%r))


def stable(x,gap):return all(value(x,i+gap)>x[i] for i in range(len(x)))


def build(r,R):
    K=r*r;b=r+1;x=tuple(range(K));history={}
    for j in range(R):
        q=b**j
        assert stable(x,q)
        u=tuple(value(x,position_map(r,q,i,'A')) for i in range(K))
        v=tuple(value(u,position_map(r,q,i,'B')) for i in range(K))
        assert stable(u,r*q) and stable(u,b*q) and stable(v,b*q)
        assert len({z%K for z in v})==K and sum(v)==K*(K-1)//2
        assert tuple(value(v,position_map(r,q,i,'B')) for i in range(K))==u
        assert tuple(value(u,position_map(r,q,i,'A')) for i in range(K))==x
        history[r*q]=(v,u)
        history[q]=(u,x)
        x=v
    return x,history


def insertion(x,q):
    a=list(x);w=c=0
    for i in range(q,len(a)):
        v=a[i];j=i
        while j>=q:
            c+=1
            if a[j-q]<v:break
            a[j]=a[j-q];j-=q;w+=1
        a[j]=v
    return a,w,c


def ladder(n,r):
    q=1;g=[]
    while q<n:
        g.append(q)
        if r*q<n:g.append(r*q)
        q*=r+1
    return sorted(g,reverse=True)


def main():
    checks=dict(algebra_levels=0,carry_identities=0,finite_histories=0,
                finite_passes=0,core_equalities=0,actual_moves=0)
    for r in range(2,26):
        K=r*r;b=r+1
        build(r,18)
        checks['algebra_levels']+=18
        for j in (0,1,2,5,17):
            q=b**j
            for i in range(-K,2*K):
                A=position_map(r,q,i,'A');B=position_map(r,q,i,'B')
                assert position_map(r,q,A,'A')==i
                assert position_map(r,q,B,'B')==i
                H=position_map(r,q,B,'A')
                Hp=position_map(r,q,position_map(r,q,i+b*q,'B'),'A')
                assert Hp-H in (q*(r-1),q*(2*K+r-1))
                checks['carry_identities']+=1
    rows=[]
    for r in range(2,6):
        for R in range(1,4):
            K=r*r;b=r+1;P=b**R;F=r*(r-1)
            n=20*K*P+7
            x,hist=build(r,R)
            finite=[value(x,i) for i in range(n)]
            assert all(finite[i]<finite[i+P] for i in range(n-P))
            B=0;spent=prefix_spent=0
            for h in ladder(n,r):
                old=finite
                finite,w,c=insertion(finite,h)
                checks['finite_passes']+=1
                assert c>=w
                if h>=P:
                    assert finite==old and w==0
                    continue
                before,after=hist[h]
                assert all(old[i]==value(before,i) for i in range(B,n-B))
                assert 2*w>=(r-1)*(n-2*B-2*(r-1)*h)
                B+=2*(F-1)*h
                for i in range(B,n-B):
                    assert finite[i]==value(after,i)
                    checks['core_equalities']+=1
                spent+=w
                if h>r:prefix_spent+=w
            assert finite==sorted(old)
            assert spent>=R*(r-1)*(n-8*r*r*P)
            assert 2*spent>=R*(r-1)*n
            assert 2*prefix_spent>=(R-1)*(r-1)*n
            checks['finite_histories']+=1
            checks['actual_moves']+=spent
            rows.append(dict(r=r,R=R,n=n,moves=spent,prefix_moves=prefix_spent,
                             proved_lower=R*(r-1)*(n-8*r*r*P)))
    root=Path(__file__).resolve().parent
    names=['scratch-root-square-ladder-common-source.md',
           'verify_root_square_ladder_common_source.py']
    result=dict(all_checks_passed=True,checks=checks,finite_rows=rows,
                parameter_proof='explicit two-case carry identity plus finite locality lemma',
                unrestricted_optimality_claimed=False,lean_verified=False,
                hashes={n:hashlib.sha256((root/n).read_bytes()).hexdigest() for n in names})
    (root/'scratch-root-square-ladder-common-source-audit.json').write_text(
        json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({k:v for k,v in result.items() if k!='finite_rows'}))


if __name__=='__main__':main()
