"""Actual three-pass prefix and independent site-edit/drop certificates."""
from pathlib import Path
import hashlib,json,math,random
from verify_root_fixed_mixer_unweighted_drop import lex_ranks,complete_sort,Id,ceildiv,order2


def check(g,K,R,k):
    q=K*g-2;p=(K+2)*g;N=q*R
    h=k-4
    assert k%g==4 and h%g==0 and k>h>p>q and 4*(R-1)<g
    x=lex_ranks(N,g);y,anchor_moves=complete_sort(x,k)
    A=sum(a!=b for a,b in zip(x,y));Astar=8*R*ceildiv(N,g)
    assert A<=Astar
    assert all(a==b or i%g<4*(R-1) or i%g>=g-4*(R-1) for i,(a,b) in enumerate(zip(x,y)))
    assert all(y[i]<y[i+gap] for gap in [p,h] for i in range(N-gap))
    yh,Wh=complete_sort(y,h);yp,Wp=complete_sort(yh,p)
    assert yp==y and Wh==Wp==0
    zx,Wx=complete_sort(x,q);zy,Wy=complete_sort(y,q)
    assert Wy>=Wx-A*(R-1) and sum(a!=b for a,b in zip(zx,zy))<=A*R
    B=2*(R-1);H=2*B*ceildiv(N,g)*ceildiv(N,8)+N*(4*B+1)*ceildiv(N,8*g)
    before=Id(y,8);after=Id(zy,8)
    assert abs(before-after)<=H+A*(R+1)*ceildiv(N,8)
    return dict(g=g,K=K,R=R,N=N,k=k,h=h,p=p,q=q,anchor_moves=anchor_moves,
        changed_sites=A,changed_sites_bound=Astar,W_before_anchor=Wx,W_after_anchor=Wy,
        Id_entry=before,Id_exit=after)


def main():
    rows=[]
    for g in range(19,76,8):
        for K in [5,9,13]:
            for R in range(3,min(9,(g-1)//4+1)+1):
                if 4*(R-1)>=g:continue
                # k=(K+8)g+4, h=(K+8)g preserve required order and color step.
                rows.append(check(g,K,R,(K+8)*g+4))
    exact=check(19,3441,4,65535)
    assert exact['h']==65536-5 and exact['p']%8==exact['q']%8==1
    rng=random.Random(20261011);retention=0
    for _ in range(600):
        N=rng.randrange(4,80);s=rng.randrange(1,N);t=rng.randrange(1,N)
        x=list(range(N));rng.shuffle(x);x,_=complete_sort(x,s);y,_=complete_sort(x,t)
        assert all(y[i]<y[i+s] for i in range(N-s));retention+=1
    certificates=[]
    for m in range(5,25):
        g=(1<<m)-5;P=order2(g);n=m+ceildiv(m*m-m,P)*P;M=1<<n
        r=math.ceil(max(128,16*n*math.log(2)/math.log(n*math.log(2))))
        t=ceildiv(M-28*r,32*r*g);K=(M-5)//g-8*t;q=K*g-2;R=m;N=q*R
        k=M-1;h=M-5;p=(K+2)*g;a=3*q-h;B=2*(R-1)
        assert k%g==4 and k>h>p>q and 4*(R-1)<g
        Astar=8*R*ceildiv(N,g)
        H=2*B*ceildiv(N,g)*ceildiv(N,8)+N*(4*B+1)*ceildiv(N,8*g)
        cost6=3*q*R*(R-1)-2*K*R*(R*R-1)
        lower=(cost6-6*Astar*(R-1))/(6*N)
        scaled=8*(H+Astar*(R+1)*ceildiv(N,8))/(a*N)
        certificates.append(dict(m=m,g=g,n=n,W_over_N_certified_lower=lower,
            scaled_absolute_drop_over_N_certified_upper=scaled,
            C2_5_c3_certified_residual=lower-3*scaled))
    assert certificates[-1]['C2_5_c3_certified_residual']>2.5
    note='scratch-root-negative-anchor-drop-counterfamily.md'
    result=dict(all_checks_passed=True,actual_prefix_cases=len(rows),materialized_rows=rows,
        materialized_exact_mixer_prefix=exact,retained_sortedness_checks=retention,
        analytic_prefix_certificates=certificates,proof=note,
        proof_hash=hashlib.sha256(Path(note).read_bytes()).hexdigest(),
        scope='Actual prefix [M-1,M-5,p] only; not full older prefix or full-word complexity.')
    Path('scratch-root-negative-anchor-drop-counterfamily-audit.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(dict(all_checks_passed=True,prefix_cases=len(rows),exact_mixer=exact,
        retained_sortedness_checks=retention,last_certificate=certificates[-1])))

if __name__=='__main__':main()
