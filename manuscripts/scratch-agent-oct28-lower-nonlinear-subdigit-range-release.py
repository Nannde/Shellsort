"""Fresh exact conditional-digit and actual whole-row NR checks."""
from math import gcd
from itertools import product
from random import Random
from collections import Counter,defaultdict
from pathlib import Path
import json


def layout(H,B):
    ds=[]; bs=[]; d=1
    while d<H: ds.append(d); bs.append(min(B,H//d)); d*=B
    return ds,bs


def complete(values,ids,g):
    """Independent sorted actual periodic runners with exact inversion fees."""
    H=len(values); d=gcd(H,g); L=H//d; T=L*g
    out=[None]*H; tags=[None]*H; W=0
    for start in range(d):
        positions=[start+k*g for k in range(L)]
        z=[values[i%H]+H*(i//H) for i in positions]
        ident=[ids[i%H]+H*(i//H) for i in positions]
        quotient=[a//T for a in z]
        pair=[(a%T,ident[k]-T*quotient[k],k) for k,a in enumerate(z)]
        ordered=sorted(pair); rank=[None]*L
        assert len({(a,b) for a,b,k in pair})==L
        for k,(a,b,source) in enumerate(ordered): rank[source]=k
        K=sum(quotient)
        for k in range(L):
            dest=start+g*(L*quotient[k]+rank[k]-K)
            assert out[dest%H] is None
            out[dest%H]=z[k]-H*(dest//H); tags[dest%H]=ident[k]-H*(dest//H)
            W+=sum(abs(quotient[j]-quotient[k]-(rank[j]<rank[k])) for j in range(k+1,L))
    assert all(a is not None for a in out)
    assert sum(out)==sum(values)
    return out,tags,W


def literal(a,g):
    a=list(a); W=C=0
    for root in range(g,len(a)):
        at=root; key=a[at]
        while at>=g:
            C+=1
            if a[at-g]<key: break
            a[at]=a[at-g]; at-=g; W+=1
        a[at]=key
    return a,W,C,max(0,len(a)-g)


def convex_order_exact(actual,dominator,totals):
    """Uniform finite convex order via every exact call-function breakpoint."""
    assert sum(actual)*len(dominator)==sum(dominator)*len(actual)
    for threshold in set(actual+dominator):
        left=sum(max(0,a-threshold) for a in actual)
        right=sum(max(0,a-threshold) for a in dominator)
        assert left*len(dominator)<=right*len(actual)
        totals['exact_conditional_call_thresholds']+=1
    totals['conditional_convex_order_cells']+=1


def history(H,B,M,cold,c,rng,totals):
    ds,bs=layout(H,B); qs=[min(M,b) for b in bs]; m=len(ds)
    F={z:H*rng.randrange(-4096,4097) for z in product(*(range(q) for q in qs))}
    oldinv=pow(cold,-1,H)
    heights=[F[tuple((oldinv*i%H//d)%q for d,q in zip(ds,qs))] for i in range(H)]
    # Compute full lower-new-digit conditional means as exact integers.
    physical=[(c*u)%H for u in range(H)]
    byu=[heights[i] for i in physical]
    mu=sum(byu)//H; assert mu*H==sum(byu)
    pieces=[]; averages=[]; previous=[mu]*H
    for j,(d,b,q) in enumerate(zip(ds,bs,qs)):
        modulus=d*b; sums=[0]*modulus; count=H//modulus
        for u,value in enumerate(byu): sums[u%modulus]+=value
        A=[sums[u%modulus]//count for u in range(H)]
        assert all(sums[k]%count==0 for k in range(modulus))
        f=[A[u]-previous[u] for u in range(H)]
        for lo in range(d):
            assert sum(f[lo+d*x] for x in range(b))==0
            assert all(f[lo+d*x]==f[lo+d*(x%q)] for x in range(b))
            totals['conditional_profile_identities']+=b
        pieces.append([f[pow(c,-1,H)*i%H] for i in range(H)])
        averages.append([A[pow(c,-1,H)*i%H] for i in range(H)])
        previous=A
    assert all(mu+sum(f[i] for f in pieces)==heights[i] for i in range(H))
    values=[i+heights[i] for i in range(H)]; ids=list(range(H))
    residual=[0]*H; bound=0; W=0; row=[]; variance_bound=0; certificate=[0]
    for j in range(m-1,-1,-1):
        g=H+(c*ds[j])%H
        lower=[mu+sum(pieces[l][i] for l in range(j)) for i in range(H)]
        comparison=[i+lower[i]+pieces[j][i] for i in range(H)]
        assert values==[comparison[i]+residual[i] for i in range(H)]
        # The ACTUAL higher passes preserve each full lower-new-digit fiber mean.
        modulus=ds[j]*bs[j]
        grouped=defaultdict(int)
        for i,e in enumerate(residual): grouped[pow(c,-1,H)*i%modulus]+=e
        assert all(a==0 for a in grouped.values())
        compout,compids,cw=complete(comparison,list(range(H)),g)
        pureheight=[compout[i]-i-lower[i] for i in range(H)]
        assert max(pureheight)<=g*(qs[j]-1)
        assert min(pureheight)>=-g*(qs[j]-1)
        lo=min(residual); hi=max(residual)
        out,ids,w=complete(values,ids,g)
        assert all(compout[i]+lo<=out[i]<=compout[i]+hi for i in range(H))
        newres=[out[i]-i-lower[i] for i in range(H)]
        assert max(newres)-min(newres)<=hi-lo+2*g*(qs[j]-1)
        bound+=2*g*(qs[j]-1)
        transported_error=[residual[tag%H] for tag in compids]
        # Original IDs in the comparison sort are exactly its real source sites.
        assert sum(pureheight[i]*transported_error[i] for i in range(H))==0
        assert sum(e*e for e in transported_error)==sum(e*e for e in residual)
        pure_energy=sum(v*v for v in pureheight)
        assert 4*pure_energy<=H*g*g*(qs[j]-1)**2
        competitor_energy=sum((pureheight[i]+transported_error[i])**2 for i in range(H))
        actual_energy=sum(e*e for e in newres)
        assert actual_energy<=competitor_energy
        assert actual_energy<=sum(e*e for e in residual)+pure_energy
        variance_bound+=H*g*g*(qs[j]-1)**2
        assert 4*actual_energy<=variance_bound
        certificate=[old+g*(2*k-(qs[j]-1)) for old in certificate for k in range(qs[j])]
        lower_mod=ds[j]
        groups=defaultdict(list)
        for i,e in enumerate(newres): groups[pow(c,-1,H)*i%lower_mod].append(2*e)
        for cell in groups.values(): convex_order_exact(cell,certificate,totals)
        totals.update(variance_competitor_passes=1,exact_zero_cross_terms=1,variance_fiber_mean_checks=len(grouped))
        values=out; residual=newres; W+=w
        totals.update(actual_periodic_passes=1,actual_periodic_moves=w,sandwich_endpoint_checks=H)
        row.append(dict(gap=g,moves=w,residual_range=max(newres)-min(newres)))
    final=[values[i]-i for i in range(H)]
    assert max(final)-min(final)<=bound
    assert 4*sum((v-mu)**2 for v in final)<=variance_bound
    totals.update(nonlinear_histories=1,nonlinear_original_patterns=len(F),field_values=H)
    return dict(H=H,B=B,M=M,c_old=cold,c_new=c,input_range=max(heights)-min(heights),output_range=max(final)-min(final),proved_bound=bound,output_variance=sum((v-mu)**2 for v in final)/H,proved_variance_bound=variance_bound/(4*H),moves=W,passes=row)


def main():
    rng=Random(281036); totals=Counter(); rows=[]
    for H,B,M in [(16,4,2),(64,4,2),(64,8,4),(32,8,4),(128,8,4),(256,16,4),(512,8,2)]:
        for trial in range(8):
            cold=rng.randrange(1,H,2); c=rng.randrange(1,H,2)
            rows.append(history(H,B,M,cold,c,rng,totals))
    # Cross-check the quantile output and its original IDs against a finite
    # literal runner sort in a common raw bulk, with a true final gap one.
    H=16; B=4; M=2; cold=3; c=5; ds,bs=layout(H,B); inv=pow(cold,-1,H)
    pattern={(0,0):-12,(0,1):17,(1,0):4,(1,1):-8}
    v=[i+pattern[tuple((inv*i%H//d)%M for d in ds)] for i in range(H)]
    N=4096; original=[v[i%H]+H*(i//H) for i in range(N)]
    ordered=sorted(range(N),key=lambda i:(original[i],i)); rank={i:j for j,i in enumerate(ordered)}
    x=[rank[i] for i in range(N)]; ids=list(range(H)); W=C=S=0
    for t,g in enumerate([H]+[H+(c*d)%H for d in ds[::-1]]+[1]):
        v,ids,pw=complete(v,ids,g)
        x,w,cc,ss=literal(x,g); W+=w; C+=cc; S+=ss
        for i in range(512,N-512):
            originalid=ordered[x[i]]
            assert original[originalid]==v[i%H]+H*(i//H)
            assert originalid==ids[i%H]+H*(i//H)
            totals['finite_bulk_value_id_checks']+=1
    assert x==list(range(N))
    totals.update(finite_histories=1,finite_moves=W,finite_comparisons=C,finite_scans=S)
    result=dict(scope='NR arbitrary nonlinear low-subdigit functions, arbitrary old/new odd frames, exact full-lower-digit conditional decomposition and actual complete row sandwich/range release; literal finite original-ID cross-check.',totals=dict(totals),histories=rows)
    Path('scratch-agent-oct28-lower-nonlinear-subdigit-range-release-audit.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(dict(totals=dict(totals),history_cases=len(rows))))


if __name__=='__main__': main()
