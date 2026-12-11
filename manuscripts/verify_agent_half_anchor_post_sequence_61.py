"""Independent local [3M/2,M,M-1,M-5] profile and inert-chain audit."""
from pathlib import Path
from functools import lru_cache
from fractions import Fraction
import hashlib,json,math,random


def cd(a,b):return (a+b-1)//b

def badroot(c,g,D):return min(2*c,2*(g-c),abs(2*c-g))<=2*D

def inv(v):return sum(v[i]>v[j] for i in range(len(v)) for j in range(i+1,len(v)))


class ExactLocal:
    def __init__(self,g,H,K,R):
        self.g=g;self.M=H*g+5;self.T=3*self.M//2;self.k=self.M-1
        self.q=K*g-2;self.R=R;self.N=self.q*R;self.D=60*R
        assert self.M%2==0 and 2*self.q>=self.T and self.q<self.M-5
        assert g>240*R+30
    @lru_cache(maxsize=64)
    def tc(self,a):
        return sorted(((a+j*self.T)%self.g,a+j*self.T) for j in range(cd(self.N-a,self.T)))
    def y(self,i):return self.tc(i%self.T)[i//self.T]
    def good(self,i):
        u=(2*i+15*(i//self.T))%self.g
        return not badroot((i%self.T)%self.g,self.g,self.D) and min(u,self.g-u)>self.D
    @lru_cache(maxsize=64)
    def mc(self,a):
        sites=list(range(a,self.N,self.M));raw=[self.y(i) for i in sites]
        good=all(self.good(i) for i in sites)
        ordered=sorted(zip(raw,sites))
        if good:
            for j in range(len(raw)):
                for r in range(j+7,len(raw)):assert raw[j]<raw[r]
            assert all(site==sites[rank] for rank,(_,site) in enumerate(ordered))
        return ordered,good
    def after_m(self,i):
        vals,good=self.mc(i%self.M)
        value,ysite=vals[i//self.M]
        return value,ysite,good
    @lru_cache(maxsize=64)
    def kc(self,a):
        sites=list(range(a,self.N,self.k));data=[self.after_m(i) for i in sites]
        raw=[v for v,ysite,good in data];good=all(flag for v,ysite,flag in data)
        ordered=sorted((v,site,ysite) for site,(v,ysite,_) in zip(sites,data))
        if good:
            for j in range(len(raw)):
                for r in range(j+25,len(raw)):assert raw[j]<raw[r]
            assert all(site==sites[rank] and ysite==site for rank,(_,site,ysite) in enumerate(ordered))
        return ordered,good
    def final(self,i):
        vals,good=self.kc(i%self.k);value,site,ysite=vals[i//self.k]
        lm=(ysite-site)//self.M;lk=(site-i)//self.k
        if good:
            assert lm==lk==0 and ysite==i and value==self.y(i)
            assert self.good(ysite)
        return value,good,lm,lk


def exact_selected():
    A=ExactLocal(65531,33,25,40);rng=random.Random(202610110621)
    mgood=kgood=0;max_m=max_k=0
    for root in [0,A.M-1]+[rng.randrange(A.M) for _ in range(12)]:
        vals,good=A.mc(root);mgood+=good
        if good:max_m=max(max_m,max(abs(j-(site-root)//A.M) for j,(_,site) in enumerate(vals)))
    for root in [0,A.k-1]+[rng.randrange(A.k) for _ in range(8)]:
        vals,good=A.kc(root);kgood+=good
        if good:max_k=max(max_k,max(abs(j-(site-root)//A.k) for j,(_,site,_) in enumerate(vals)))
    qrows=[]
    for root in [A.q//2,rng.randrange(A.q)]:
        data=[A.final(root+j*A.q) for j in range(A.R)]
        qrows.append(dict(root=root,cost=inv([r[0] for r in data]),
            good_output_sites=sum(r[1] for r in data),
            maximum_lm=max(abs(r[2]) for r in data if r[1]) if any(r[1] for r in data) else None,
            maximum_lk=max(abs(r[3]) for r in data if r[1]) if any(r[1] for r in data) else None))
    assert mgood>0 and kgood>0
    return dict(g=A.g,M=A.M,T=A.T,q=A.q,R=A.R,N=A.N,dyadic_high_fit=False,
        good_M_chains=mgood,good_k_chains=kgood,maximum_M_displacement=max_m,
        maximum_k_displacement=max_k,q_rows=qrows,
        scope='Exact selected chains, supporting diagnostics only.')


def good_edge_certificates():
    rng=random.Random(202610110622);records=[]
    for R,trials in [(80,600),(1000,1000)]:
        A=ExactLocal(1048571,33,25,R);checked=0;cases={}
        for _ in range(trials):
            alpha=rng.randrange(1,6);G=A.M-5+alpha
            i=rng.randrange(A.N-G);ip=i+G
            if not(A.good(i) and A.good(ip)):continue
            a=i%A.T;ap=ip%A.T;b=i//A.T;bp=ip//A.T;d=bp-b
            c=a%A.g;cp=ap%A.g
            e=int(c>=(A.g-15)//2);ep=int(cp>=(A.g-15)//2)
            L=cd(A.N-a,A.T);Lp=cd(A.N-ap,A.T)
            n=(L+1-e)//2;np=(Lp+1-ep)//2
            assert d in [0,1]
            if d==0:
                assert ep==e and ap>a and Lp<=L and np<=n
            else:
                assert ep==1-e and ap<a and Lp>=L
                assert np-n in ([-1,0] if e==0 else [0,1])
            u=(2*i+15*b)%A.g;up=(2*ip+15*bp)%A.g
            assert up-u==2*alpha+15*d
            oldlower=b<n;newlower=bp<np
            assert oldlower or not newlower
            v=A.y(i);vp=A.y(ip)
            assert v<vp
            if oldlower==newlower:assert 2*(vp[0]-v[0])>=2*alpha
            label=str((d,e,oldlower,newlower));cases[label]=cases.get(label,0)+1
            checked+=1
        assert checked>0
        records.append(dict(R=R,random_valid_good_edges=checked,case_counts=cases,
            scope='Exact half-profile good-edge equality and order checks; sampling does not supply the theorem proof.'))
    return records


def pass_sort(v,t):
    y=v.copy()
    for a in range(min(t,len(v))):y[a::t]=sorted(v[a::t])
    return y


def perturbation_checks():
    rng=random.Random(202610110623)
    for _ in range(100):
        N=rng.randrange(8,80);ts=[rng.randrange(1,N) for _ in range(3)];q=rng.randrange(1,N)
        v=list(range(N));rng.shuffle(v);w=v.copy();a,b=rng.sample(range(N),2);w[a],w[b]=w[b],w[a]
        bound=2
        for t in ts:v=pass_sort(v,t);w=pass_sort(w,t);bound*=cd(N,t)
        assert sum(x!=y for x,y in zip(v,w))<=bound
        iv=sum(inv(v[a::q]) for a in range(q));iw=sum(inv(w[a::q]) for a in range(q))
        assert abs(iv-iw)<=bound*(cd(N,q)-1)
    return 100


def dyadic_certificates():
    previous=json.loads(Path('scratch-agent-half-anchor-fold-cost-audit-61.json').read_text(encoding='utf-8'))
    out=[]
    for row in previous['dyadic_symbolic_certificates']:
        m=row['m'];g=(1<<m)-5;n=row['n'];M=1<<n;r=row['r'];R=m
        t=cd(M-28*r,32*r*g);K=(M-5)//g-8*t;q=K*g-2;N=q*R;T=3*M//2;k=M-1
        assert 2*q>=T and q<M-5 and g>240*R+30
        Astar=(360*R+8)*cd(T,g)*cd(N,T);Lm=cd(N,M);Lk=cd(N,k)
        upper=Fraction(25*N+2*R+Astar*R+Astar*Lm*Lk*(R-1),N)
        out.append(dict(m=m,g=g,n=n,R=R,LM=Lm,Lk=Lk,
            q_cost_over_N_certified_upper=float(upper),
            post_half_chain_hull_error_over_N_certified=float(Fraction(Astar*Lm*Lk*(R-1),N))))
    return out


def main():
    stability=perturbation_checks();selected=exact_selected();print(json.dumps(selected),flush=True)
    edges=good_edge_certificates();print(json.dumps(edges),flush=True)
    certificates=dyadic_certificates();print(json.dumps(certificates),flush=True)
    note='scratch-agent-half-anchor-post-sequence-61.md'
    audit=dict(all_checks_passed=True,three_pass_sparse_perturbation_cases=stability,
        exact_selected_chain_diagnostics=selected,good_small_positive_phase_edge_checks=edges,
        dyadic_analytic_certificates=certificates,proof=note,
        proof_hash=hashlib.sha256(Path(note).read_bytes()).hexdigest(),
        scope='Proved O(N) after exact [3M/2,M,M-1,M-5] on lex source; good M/k chains inert, controlled prehalf perturbations allowed, optional g-multiple p inert, no arbitrary full-prefix gate.')
    Path('scratch-agent-half-anchor-post-sequence-audit-61.json').write_text(json.dumps(audit,indent=2),encoding='utf-8')

if __name__=='__main__':main()
