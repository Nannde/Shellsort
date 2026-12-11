"""Independent exact quotient identities and complete fifth-height reverse certificates."""
from pathlib import Path
from fractions import Fraction
import hashlib,json,random,subprocess

ROOT=Path(__file__).resolve().parent
SOURCES=['scratch_root_fold_capacity_backward.cpp',
         'scratch_root_fold_backward_profiles.cpp',
         'scratch_root_fold_backward_quotient.cpp',
         'scratch_root_fold_backward_records.cpp',
         'scratch_root_fold_backward_record_quotient.cpp']
FROZEN=['scratch-root-max-plus-edge-capacity.md',
        'scratch-root-capacity-valley-rigidity-and-optimum.md',
        'verify_root_edge_capacity_and_record_optimum.py',
        'scratch-root-edge-capacity-record-optimum-audit.json']
def sha(n):return hashlib.sha256((ROOT/n).read_bytes()).hexdigest()
def run(name,*args):
    data=subprocess.check_output([str(ROOT/(name+'.exe')),*map(str,args)],cwd=ROOT,text=True)
    return [json.loads(s) for s in data.splitlines() if s.strip()]
def fee(e,word):
    a=0
    for q in word:
        d=(e+q//2)//q;a+=abs(d);e=(-1 if d%2 else 1)*(e-q*d)
    return a
def weight(e):
    a=0
    while e:
        d=(e+1)%3-1;e=(e-d)//3;a+=abs(d)
    return a
def value(A):
    m=len(A)-1;s=best=0;where=0
    for j,a in enumerate(A[1:],1):
        s+=a;v=s+(m-j)*a
        if v>best:best,where=v,j
    return best,where
def normal(M,w):
    w=list(w)
    if w[0]==2*M-1 and w[0]!=1:w.pop(0)
    i=1
    while i<len(w):
        if w[i]!=1 and w[i-1]-w[i]==2:w.pop(i)
        else:i+=1
    return tuple(w)
def literal(n,j,word):
    m=n//2;colors=[1]*j+[0,1]*(m-j)+[0]*(j+n%2)
    used=[0,0];x=[None]*n
    for rank,c in enumerate(colors):x[c+2*used[c]]=rank;used[c]+=1
    assert None not in x
    W=0
    for q in word:
        for i in range(q,n):
            v=x[i];p=i
            while p>=q and x[p-q]>v:x[p]=x[p-q];p-=q;W+=1
            x[p]=v
    assert x==list(range(n))
    return W
def main():
    stable={n:sha(n) for n in FROZEN}
    for source in SOURCES:
        subprocess.run(['g++','-O3','-std=c++17',source,'-o',str(Path(source).with_suffix('.exe'))],
                       cwd=ROOT,check=True,capture_output=True,text=True)
    checks=dict(small_word_profiles=0,normal_domination_edges=0,
                backward_small_differentials=0,global_center_identities=0,
                quasiperiod_checks=0,rational_coefficients=0,
                equivalent_profile_prefix_checks=0,lastmax_capacity_identities=0,
                exact_optimum_sizes=0,literal_optimum_attainers=0)
    rng=random.Random(20261011);groups={}
    for M in range(1,10):
        odds=list(range(3,2*M,2));peak=10**9
        for mask in range(1<<len(odds)):
            w=tuple(q for i,q in reversed(list(enumerate(odds))) if mask>>i&1)+(1,)
            A=[fee(e,w) for e in range(M+1)]
            peak=min(peak,max(A));checks['small_word_profiles']+=1
            v=normal(M,w)
            assert all(a-b>=4 for a,b in zip(v,v[1:]) if b!=1)
            for e in range(M+1):
                assert fee(e,v)<=A[e];checks['normal_domination_edges']+=1
            q=w[0];core=tuple(fee(e,w) for e in range(q//2+1))
            key=(q,core)
            if key in groups:
                pfx=tuple(rng.randrange(1,41,2) for _ in range(3))
                old=groups[key]
                for e in range(-30,31):
                    assert fee(e,pfx+w)==fee(e,pfx+old)
                    checks['equivalent_profile_prefix_checks']+=1
            else:groups[key]=w
        for K in range(7):
            for name in ('scratch_root_fold_capacity_backward','scratch_root_fold_backward_quotient'):
                out=run(name,M,K)[0]
                assert out['complete'] and out['feasible']==(peak<=K)
                if out['feasible']:assert max(fee(e,out['word']) for e in range(M+1))<=K
                checks['backward_small_differentials']+=1
    for _ in range(350):
        w=tuple(rng.randrange(1,75,2) for _ in range(rng.randrange(1,9)))+(1,)
        q=w[0];r=q//2;B=[fee(e,w[1:]) for e in range(r+1)]
        for e in range(-100,101):
            d=(e+r)//q;u=e-q*d
            assert fee(e,w)==abs(d)+B[abs(u)];checks['global_center_identities']+=1
        t=Fraction(1,2);C=[t**fee(e,w) for e in range(4*q+7)]
        for e,a in enumerate(C):
            assert a-(t*C[e-q] if e>=q else 0)==(a if e<q else 0)
            checks['rational_coefficients']+=1
            if e+q<len(C):
                assert fee(e+q,w)==fee(e,w)+1;checks['quasiperiod_checks']+=1
        r=rng.randrange(1,31);A=[fee(e,w) for e in range(r+1)]
        H=max(A);T=max(i for i,a in enumerate(A) if a==H);new=(2*r+1,)+w
        bad=next(e for e in range(1,2*r+2) if fee(e,new)>H)
        assert bad-1==2*r-T;checks['lastmax_capacity_identities']+=1
    raw_capacity=run('scratch_root_fold_capacity_backward',122,5)[0]
    quotient_capacity=run('scratch_root_fold_backward_quotient',122,5)[0]
    assert raw_capacity['complete'] and not raw_capacity['feasible']
    assert quotient_capacity['complete'] and not quotient_capacity['feasible']
    assert raw_capacity['nodes']==18267324 and quotient_capacity['nodes']==1163093
    rigidity=run('scratch_root_fold_backward_profiles',121,5)[0]
    assert rigidity['complete'] and rigidity['unique_normal_profiles']==1
    assert rigidity['min_area']==405 and rigidity['nodes']==18266820
    assert [fee(e,rigidity['word']) for e in range(122)]==[weight(e) for e in range(122)]
    print(json.dumps(dict(stage='capacity_five_and_normal_critical_profiles',passed=True)),flush=True)
    records=run('scratch_root_fold_backward_record_quotient',6,122)
    assert len(records)==59 and all(r['complete'] for r in records)
    assert max(r['max_deficit'] for r in records)==321
    for r in records:
        A=[fee(e,r['word']) for e in range(r['j']+1)]
        assert A==r['profile'] and A[-1]==6 and max(A[:-1])<=5
        assert 6*r['j']-sum(A)==r['max_deficit']
    raw_small=run('scratch_root_fold_backward_records',6,40)
    assert [(r['j'],r['max_deficit']) for r in raw_small]==[
        (r['j'],r['max_deficit']) for r in records if r['j']<=40]
    raw_endpoint=run('scratch_root_fold_backward_records',6,122,0,122)[0]
    assert raw_endpoint['complete'] and raw_endpoint['max_deficit']==321
    assert raw_endpoint['profile']==records[-1]['profile']
    print(json.dumps(dict(stage='first_record_six',passed=True,indices=len(records))),flush=True)
    D=[0,0,1,6,25,92,321]
    for m in range(1,770):
        upper,j=value([weight(e) for e in range(m+1)])
        lower=max(k*m-D[k] for k in range(1,7) if (3**(k-1)+1)//2<=m)
        assert upper==lower;checks['exact_optimum_sizes']+=1
    for m in (121,122,123,229,230,231,500,768,769):
        q=1;g=[]
        while q<2*m:g.append(q);q*=3
        w=tuple(reversed(g));cost,j=value([weight(e) for e in range(m+1)])
        for odd in (0,1):
            assert literal(2*m+odd,j,w)==cost;checks['literal_optimum_attainers']+=1
    assert 6*770-321==4299
    assert value([weight(e) for e in range(771)])[0]==4300
    assert 1+2*sum(Fraction(1,2)**fee(e,(7,3,1)) for e in range(1,8))==Fraction(23,4)
    assert 1+2*sum(Fraction(1,2)**fee(e,(9,3,1)) for e in range(1,8))==5
    assert value([fee(e,(7,3,1)) for e in range(8)])[0]==15
    for h in range(1,8):
        w=tuple(2**j-1 for j in range(h,0,-1));M=2**h-1;t=Fraction(1,2)
        assert sum(t**fee(e,w) for e in range(M+1))==(1+t)**h
    limited=run('scratch_root_fold_backward_quotient',365,6,20000)[0]
    assert not limited['complete'];limited['interpretation']='unknown; no capacity-six conclusion'
    assert stable=={n:sha(n) for n in FROZEN}
    names=['scratch-root-backward-cost-quotient-capacity-five.md',
           'scratch-root-first-record-six-and-optimum-1539.md',
           'verify_root_backward_quotient_capacity_five.py',*SOURCES]
    out=dict(all_checks_passed=True,checks=checks,raw_capacity=raw_capacity,
             quotient_capacity=quotient_capacity,normalized_critical_profiles=rigidity,
             first_record_six=records,unmerged_record_differential=raw_small,
             unmerged_endpoint=raw_endpoint,sixth_height_limited_search=limited,
             exact_move_optimum_through_N=1539,capacity_levels_proved=list(range(6)),
             all_height_capacity_proved=False,lean_verified=False,
             frozen_dependencies_unchanged=True,frozen_dependency_hashes=stable,
             hashes={n:sha(n) for n in names})
    (ROOT/'scratch-root-backward-quotient-capacity-five-audit.json').write_text(
        json.dumps(out,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({k:v for k,v in out.items() if k in
                     ('all_checks_passed','checks','exact_move_optimum_through_N',
                      'capacity_levels_proved','all_height_capacity_proved','hashes')}))
if __name__=='__main__':main()
