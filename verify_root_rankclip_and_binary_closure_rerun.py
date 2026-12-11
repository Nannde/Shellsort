"""Root exact reruns for rank clipping and binary moment, plus finite closure interfaces."""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from unittest.mock import patch
import hashlib, importlib, json, random


def sha(path): return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def main():
    rows=[]
    for module,audit in [
        ('verify_agent_rank_clip_haar_charge_boundaries_61','scratch-agent-rank-clip-haar-charge-boundaries-audit-61.json')]:
        before=sha(audit); captures={}
        def capture(path,data,*args,**kwargs):
            assert path.name==audit
            captures[path.name]=json.loads(data)
            return len(data)
        with patch.object(Path,'write_text',capture),redirect_stdout(StringIO()):
            importlib.import_module(module).main()
        assert before==sha(audit)
        assert captures[audit]==json.loads(Path(audit).read_text(encoding='utf-8'))
        rows.append(dict(verifier=module+'.py',verifier_hash=sha(module+'.py'),
                         agent_audit=audit,agent_audit_hash=before,exact_rerun_matches=True))
        print(json.dumps(dict(exact_rerun=module,passed=True)),flush=True)
    capacity=0
    for n in range(1,161):
        for g in range(1,181):
            lengths=[len(range(r,n,g)) for r in range(g)]
            max_inv=sum(m*m//4 for m in lengths)
            assert 4*g*max_inv<=n*n
            a,r=divmod(n,g)
            numerator=n*n-(r*r if a%2==0 else (g-r)**2)
            assert 4*g*max_inv==numerator
            capacity+=1
    rng=random.Random(248249); abel=0
    for _ in range(2000):
        j=rng.randrange(1,30); v=[rng.randrange(0,100000)]
        for b in range(j+1): v.append(rng.randrange(v[-1]+1))
        drops=[rng.randrange(v[b]-v[b+1]+1) for b in range(j+1)]
        lhs=sum((1<<b)*drops[b] for b in range(j+1))
        rhs=v[0]+sum((1<<(b-1))*v[b] for b in range(1,j+1))
        assert lhs<=rhs
        abel+=1
    conductor=0
    for H in [8,16,32,64]:
        a,b=H-1,H//2; c=(a-1)*(b-1)
        reachable=[False]*(c+2*a+2*b); reachable[0]=True
        for t in range(1,len(reachable)):
            reachable[t]=(t>=a and reachable[t-a]) or (t>=b and reachable[t-b])
        assert all(reachable[c:]); conductor+=1
    result=dict(all_checks_passed=True,frozen_agent_audits_unchanged=True,root_reruns=rows,
                unaligned_binary_chain_capacity_cases=capacity,dyadic_abel_cases=abel,
                present_coprime_conductor_cases=conductor,
                scope='Finite identities and exact reruns; asymptotic weighted certificate and same-word rank lower remain analytic registered premises.')
    Path('scratch-root-rankclip-and-binary-closure-rerun-audit.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(result))


if __name__=='__main__': main()
