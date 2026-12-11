"""Exact manageable passes and analytic central-placement cost certificates."""
import json
import math
from fractions import Fraction
from pathlib import Path


def ceildiv(a,b):return (a+b-1)//b
def choose2(x):return x*(x-1)//2
def rank_source(g,N):
    layers,rem=divmod(N,g)
    return [(i%g)*layers+min(i%g,rem)+i//g for i in range(N)]


def merge_inv(a):
    if len(a)<2:return a[:],0
    mid=len(a)//2;l,x=merge_inv(a[:mid]);r,y=merge_inv(a[mid:]);count=x+y
    if l[-1]<=r[0]:return l+r,count
    out=[];i=j=0
    while i<len(l) and j<len(r):
        if l[i]<=r[j]:out.append(l[i]);i+=1
        else:out.append(r[j]);j+=1;count+=len(l)-i
    out.extend(l[i:]);out.extend(r[j:]);return out,count
def Id(a,d):return sum(merge_inv(a[r::d])[1] for r in range(min(d,len(a))))


def insertion(a,q):
    b=a[:];moves=0
    for i in range(q,len(b)):
        key=b[i];j=i
        while j>=q and b[j-q]>key:
            b[j]=b[j-q];j-=q;moves+=1
        b[j]=key
    return b,moves


def r_value(M):return math.ceil(max(128,16*math.log(M)/math.log(math.log(M))))
def parameters(m,k):
    g=(1<<m)-1;b=(1<<k)-3;M=1<<(m+k);d=8;R=m
    p,h,q=(b+2)*g,b*g,b*g-2;N=q*R;a=3*q-h;B=2*(R-1)
    H=2*B*ceildiv(N,g)*ceildiv(N,d)+N*(4*B+1)*ceildiv(N,d*g)
    W=q*choose2(R)-b*R*(R*R-1)//3
    r=r_value(M);ell=M-q
    assert 2*R<g and b%8==5 and g%8==7
    assert p%8==q%8==1 and h%8==3
    assert a>=2*(p-q)
    assert M//2<q<h<p<M
    assert ell==3*(1<<m)+(1<<k)-1 and p-q==1<<(m+1)
    # Independent finite two-segment sum, not a loop over enormous q roots.
    cycle=(g-2*(R-1))*choose2(R)+2*sum(choose2(t)+choose2(R-t) for t in range(1,R))
    assert b*cycle-2*choose2(R)==W
    return dict(m=m,k=k,g=g,b=b,M=M,d=d,R=R,p=p,h=h,q=q,N=N,a=a,r=r,
        W_exact=W,Id_change_abs_bound=H,
        scaled_abs_drop_per_N_bound=float(Fraction(d*H,a*N)),
        coefficient3_residual_per_N_certified_lower=float(Fraction(a*W-3*d*H,a*N)),
        cost_per_N=float(Fraction(W,N)),
        fit_M_ge_16rd=M>=16*r*d,mesh_delta_le_2M_over_r=(p-q)*r<=2*M,
        first_central_window=M<=8*r*ell<=3*M)


def actual_case(m):
    rec=parameters(m,m);g,N,d,q=rec['g'],rec['N'],8,rec['q']
    a=rank_source(g,N)
    assert sorted(a)==list(range(N))
    assert all(a[i]<a[i+gap] for gap in (rec['p'],rec['h']) for i in range(N-gap))
    before=Id(a,d);b,moves=insertion(a,q);after=Id(b,d)
    assert moves==rec['W_exact'] and abs(before-after)<=rec['Id_change_abs_bound']
    colors=[0]*N
    for i,x in enumerate(a):colors[x]=i%g
    B=2*(m-1)
    assert all(min((colors[b[i]]-i%g)%g,(i%g-colors[b[i]])%g)<=B for i in range(N))
    if m<=4:
        changed=0
        for i in range(N):
            for j in range(i+d,N,d):
                if (a[i]>a[j])!=(b[i]>b[j]):
                    ci,cj=i%g,j%g
                    bad=lambda c:c<B or c>=g-B
                    assert bad(ci) or bad(cj) or abs(ci-cj)<=2*B
                    changed+=1
        assert abs(before-after)<=changed<=rec['Id_change_abs_bound']
        rec['direct_changed_site_pairs']=changed
    rec.update(Id_before=before,Id_after=after,Id_drop=before-after,
        coefficient3_actual_residual_per_N=float(Fraction(rec['a']*moves-3*d*(before-after),rec['a']*N)))
    return rec


def central_case(m):
    k=3
    while (1<<k)<=8*r_value(1<<(m+k)):k+=1
    rec=parameters(m,k)
    assert 8*rec['r']<(1<<k)<=16*rec['r']
    assert rec['first_central_window'] and rec['fit_M_ge_16rd'] and rec['mesh_delta_le_2M_over_r']
    rec['evaluation']='Analytic finite certificate; no rank array or actual Id value allocated.'
    return rec


def main():
    actual=[actual_case(m) for m in range(3,9)]
    central=[central_case(m) for m in (10,12,16,24,32,48,64)]
    assert central[1]['coefficient3_residual_per_N_certified_lower']>2.5
    out=dict(all_checks_passed=True,actual_manageable_complete_passes=actual,
        central_analytic_certificates=central,
        scope='Generic retained-fine input class and generic central/mesh placement only; h differs aligned M-5, full-prefix not asserted.')
    Path('scratch-agent-unweighted-fine-charge-counterfamily-audit-61.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(dict(all_checks_passed=True,actual_rows=len(actual),largest_actual=actual[-1],
        central_rows=len(central),first_C2_5_c3_certificate=central[1]),indent=2))


if __name__=='__main__':main()
