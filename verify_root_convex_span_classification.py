"""Independent exact convex-span midpoint, padding and rearrangement interfaces."""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from unittest.mock import patch
import hashlib, importlib, json, random


def qsort(x,q):
    y=list(x)
    for r in range(q):
        ix=list(range(r,len(y),q))
        for i,a in zip(ix,sorted(y[i] for i in ix)): y[i]=a
    return y


def lag(x,L,p): return sum(max(x[i]-x[i+L],0)**p for i in range(len(x)-L))
def defect(x,d,p): return sum(lag(x,L,p) for L in range(d,len(x),d))
def sha(path): return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def main():
    module='verify_agent_phi_convex_classification_61'
    audit='scratch-agent-phi-convex-classification-audit-61.json'
    before=sha(audit); captures={}
    def capture(path,data,*args,**kwargs):
        assert path.name==audit
        captures[path.name]=json.loads(data)
        return len(data)
    with patch.object(Path,'write_text',capture),redirect_stdout(StringIO()):
        importlib.import_module(module).main()
    assert before==sha(audit)
    assert captures[audit]==json.loads(Path(audit).read_text(encoding='utf-8'))
    template=0
    for u in range(12):
        for t in range(1,12):
            x=[u+t,-1,t,u+2*t,u+3*t,0,u+4*t]; y=qsort(x,3)
            assert y==[u+t,-1,0,u+2*t,u+3*t,t,u+4*t]
            for p in [1,2,3,4]:
                assert defect(x,2,p)==u**p+(u+2*t)**p
                assert defect(y,2,p)==2*(u+t)**p
            template+=1
    rng=random.Random(250); padding=0; contraction=0; monge=0
    for _ in range(500):
        n=rng.randrange(2,35); q=rng.randrange(1,n+3); L=rng.randrange(1,n+3)
        x=[rng.randrange(-100,101) for _ in range(n)]; y=qsort(x,q)
        low=min(x)-1; high=max(x)+1; left=-L-q-3; right=n+q+3
        def padded(arr,i): return low if i<0 else high if i>=n else arr[i]
        A=[padded(x,i) for i in range(left,right)]
        B=[padded(x,i+L) for i in range(left,right)]
        Aout=qsort(A,q); Bout=qsort(B,q)
        assert Aout==[padded(y,i) for i in range(left,right)]
        assert Bout==[padded(y,i+L) for i in range(left,right)]
        for p in [1,2,3]:
            old=sum(max(a-b,0)**p for a,b in zip(A,B))
            new=sum(max(a-b,0)**p for a,b in zip(Aout,Bout))
            assert old==lag(x,L,p) and new==lag(y,L,p) and new<=old
            contraction+=1
        padding+=1
    for a in range(-4,5):
        for A in range(a,5):
            for b in range(-4,5):
                for B in range(b,5):
                    for p in [1,2,3]:
                        assert max(a-b,0)**p+max(A-B,0)**p <= max(a-B,0)**p+max(A-b,0)**p
                        monge+=1
    capacity=0
    for n in range(2,150):
        for d in range(1,n//2+1):
            v=sum((n-k*d)*k*d for k in range(1,(n-1)//d+1))
            assert 64*d*v>=n**3
            capacity+=1
    fixed_kernel=0
    for _ in range(200):
        keys=list(range(7)); weights={(a,b):rng.randrange(100) for a in keys for b in keys if a>b}
        K=lambda a,b:weights.get((a,b),0)
        x=[3,0,3,4,5,1,6]; y=qsort(x,3)
        score=lambda z:sum(K(z[i],z[j]) for i in range(7) for j in range(i+2,7,2))
        assert score(x)==K(4,1)
        assert score(y)==K(3,1)+K(4,3)
        fixed_kernel+=1
    result=dict(all_checks_passed=True,frozen_agent_audit_unchanged=True,
                agent_verifier=module+'.py',agent_verifier_hash=sha(module+'.py'),
                agent_audit=audit,agent_audit_hash=before,exact_rerun_matches=True,
                midpoint_template_cases=template,translated_active_interval_padding_cases=padding,
                exact_fixed_lag_contraction_cases=contraction,exact_monge_cases=monge,
                normalized_reverse_capacity_cases=capacity,arbitrary_tied_fixed_kernel_identity_cases=fixed_kernel,
                scope='Finite proof interfaces only; convexity classification and scope restriction are analytic.')
    Path('scratch-root-convex-span-classification-audit.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(result))


if __name__=='__main__': main()
