"""Exact companion-only seed-ray certificate and paid deferred seed execution."""
from pathlib import Path
from math import gcd
from scratch_root_companion_membership import contains,conductor
import json


def closure(mask,g,n):
    cap=(1<<n)-1
    while g<n:
        mask=(mask|(mask<<g))&cap;g*=2
    return mask


def run(a,word):
    a=list(a);n=len(a);W=C=B=R=0
    for g in word:
        assert all(a[i-p]<a[i] for p in(2*g,3*g) for i in range(p,n))
        for i in range(g,n):
            key=a[i];j=i;moved=False;B+=1
            while j>=g:
                C+=1
                if a[j-g]<key:break
                a[j]=a[j-g];j-=g;W+=1;moved=True
            a[j]=key;R+=int(moved and j<g)
    assert C==B+W-R
    return a,dict(W=W,C=C,B=B,R=R)


def main():
    small=1
    for h in (189,333,525,781):small=closure(small,h,13*243+1)
    small_ray=[t for t in range(1,14) if small>>(t*243)&1]
    assert small_ray==[7,8,9,10]
    enumeration=[]
    for t in range(1,14):
        hits=[];target=243*t
        for x5 in range(target//781+1):
            for x4 in range((target-781*x5)//525+1):
                for x3 in range((target-781*x5-525*x4)//333+1):
                    rem=target-781*x5-525*x4-333*x3
                    if rem%189==0:hits.append([rem//189,x3,x4,x5])
        assert bool(hits)==(t in small_ray)
        enumeration.append(dict(t=t,representations=hits))
    ray=1
    for t in (7,8,9,10):ray=closure(ray,t,101)
    assert all(ray>>t&1 for t in range(14,101))
    rows=[]
    for k in range(4,9):
        g=3**k;n=3*4**k+1
        hs=[4**j*3**(k-j)-g for j in range(2,k+1)]
        h2,h3,h4=hs[:3]
        assert (9*h2,5*h2+3*h3,h2+6*h3,h2+2*h3+3*h4)==tuple(t*g for t in(7,8,9,10))
        Cset=1
        for h in hs:Cset=closure(Cset,h,n)
        assert all(bool(Cset>>(t*g)&1)==bool(ray>>t&1) for t in range(1,(n-1)//g+1))
        held=1;prefix=[]
        def acquire(h,out):
            nonlocal held
            if h>=n or held>>h&1:return
            acquire(2*h,out);acquire(3*h,out)
            if held>>h&1:return
            assert all(p>=n or held>>p&1 for p in(2*h,3*h))
            held=closure(held,h,n);out.append(h)
        for h in hs:acquire(h,prefix)
        assert held==Cset and not held>>(2*g)&1 and not held>>(3*g)&1
        seed=[]
        for t in (12,6,4,3,2):
            h=t*g
            if h>=n or held>>h&1:continue
            assert all(p>=n or held>>p&1 for p in(2*h,3*h))
            held=closure(held,h,n);seed.append(h)
        expected=closure(closure(Cset,2*g,n),3*g,n)
        assert held==expected and not held>>g&1
        assert len(seed)<=5 and sum(n-h for h in seed)<=5*n
        postseed=held;tail=[];acquire(g,tail);acquire(1,tail)
        row=dict(k=k,n=n,g=g,companion_prefix=prefix,deferred_seed=seed,
                 prefix_scans=sum(n-h for h in prefix),seed_scans=sum(n-h for h in seed),
                 completion=tail,whole_scans=sum(n-h for h in prefix+seed+tail),
                 literal_histories=[])
        if k<=5:
            for x in (list(range(n-1,-1,-1)),list(range(1,n,2))+list(range(0,n,2))):
                y,pc=run(x,prefix);z,sc=run(y,seed);out,tc=run(z,tail)
                assert out==list(range(n))
                row['literal_histories'].append(dict(prefix=pc,seed=sc,tail=tc))
        rows.append(row)
    reps={9:(12,0,0,0),10:(8,3,0,0),11:(4,6,0,0),12:(0,9,0,0),
          13:(0,5,3,0),14:(0,1,6,0),15:(0,1,2,3)}
    assert all(sum(a*b for a,b in zip(coeff,(189,333,525,781)))==81*(3*j+1)
               for j,coeff in reps.items())
    failures=[]
    for j in range(2,9):
        g=3**j;h=4**j-g;S=1
        for l in range(2,j):S=closure(S,4**l*3**(j-l)-g,3*h+1)
        assert not S>>(3*h)&1
        failures.append(dict(j=j,target=3*h,missing=True))
    gluing=[]
    for k in (9,10,11,12,16,32,64,128):
        j0=9+(k-9)%7;coeff=list(reps[j0]);coeff[0]+=9*((k-j0)//7)
        prevg=3**(k-1);r=4**k-3**k
        hs=[4**l*3**(k-1-l)-prevg for l in range(2,k)]
        total=sum(hs)+sum(a*h for a,h in zip(coeff,hs[:4]))
        assert total==r and gcd(3,r)==1
        # Every quotient generator in the old prefix scales by exactly3.
        assert [3*h for h in hs]==[4**l*3**(k-l)-3**k for l in range(2,k)]
        gluing.append(dict(k=k,connector=str(r),base_residue=j0,
                           extra_first_four_coefficients=coeff,representation_verified=True))
    membership_checks=0;conductor_cases=[]
    for k in range(2,11):
        g=3**k;hs=[4**j*3**(k-j)-g for j in range(2,k+1)]
        limit=120000 if k==2 else conductor(k)+max(hs)+1
        mask=1
        for h in hs:mask=closure(mask,h,limit)
        # Dense independent closure at small bases, boundary/ray/strided
        # samples at larger sizes. No bitmask is used by contains itself.
        points=set(range(limit)) if k<=6 else set(range(0,limit,137))
        points.update(h for h in hs if h<limit)
        points.update(t*g for t in range(40) if t*g<limit)
        if k>=3:
            c=conductor(k);points.update(range(max(0,c-32),min(limit,c+32)))
            if k>=8:assert c-1==8*4**k-(13122*k+8910)*3**(k-8)
            assert not mask>>(c-1)&1
            assert all(mask>>t&1 for t in range(c,min(limit,c+hs[0])))
            conductor_cases.append(dict(k=k,conductor=c))
        for t in points:
            assert contains(k,t)==bool(mask>>t&1),(k,t)
            membership_checks+=1
    large=[]
    for k in (16,32,64,128,256):
        c=conductor(k);g=3**k
        assert c-1==8*4**k-(13122*k+8910)*3**(k-8)
        assert not contains(k,c-1) and contains(k,c)
        assert all(contains(k,4**j*3**(k-j)-g) for j in range(2,k+1))
        assert not contains(k,2*g) and not contains(k,3*g)
        assert all(contains(k,t*g) for t in (7,8,9,10,14,15,16))
        large.append(dict(k=k,conductor_bits=c.bit_length(),arithmetic_only=True))
    out=dict(status='PASS',finite_exclusion_generators=[189,333,525,781],
             finite_ray_through13=small_ray,finite_exhaustive_representations=enumeration,rows=rows,
             late_triple_base_certificates=reps,early_triple_exclusions=failures,
             exact_gluing_identity_cases=gluing,
             independent_membership_checks=membership_checks,conductor_cases=conductor_cases,
             large_membership_cases=large,
             scope='Exact companion-only seed ray; deferred seed costs O(N), companion acquisition not proved cheap.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(dict(status='PASS',family_cases=len(rows),literal_histories=sum(len(r['literal_histories']) for r in rows),
                         gluing_cases=len(gluing),early_exclusions=len(failures),membership_checks=membership_checks)))


if __name__=='__main__':main()
