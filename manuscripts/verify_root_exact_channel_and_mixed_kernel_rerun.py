"""Root exact reruns and independent residue/transport kernel checks."""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from unittest.mock import patch
import hashlib,importlib,json


def sha(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def main():
    rows=[]
    jobs=[('verify_agent_exact_rank_channel_transport_61','scratch-agent-exact-rank-channel-transport-audit-61.json'),
          ('verify_agent_occupation_kernel_decomposition_61','scratch-agent-occupation-kernel-decomposition-audit-61.json'),
          ('verify_agent_normalized_span_lca_square_birth_61','scratch-agent-normalized-span-lca-square-birth-audit-61.json'),
          ('verify_agent_span_LCA_square_large_birth_61','scratch-agent-span-LCA-square-large-birth-audit-61.json')]
    for module,audit in jobs:
        before=sha(audit);captures={}
        def capture(path,data,*args,**kwargs):
            assert path.name==audit
            captures[path.name]=json.loads(data)
            return len(data)
        with patch.object(Path,'write_text',capture),redirect_stdout(StringIO()):
            importlib.import_module(module).main()
        assert sha(audit)==before
        assert captures[audit]==json.loads(Path(audit).read_text(encoding='utf-8'))
        rows.append(dict(verifier=module+'.py',verifier_hash=sha(module+'.py'),
            agent_audit=audit,agent_audit_hash=before,exact_rerun_matches=True,reproduced=captures[audit]))
        print(json.dumps(dict(exact_rerun=module,passed=True)),flush=True)
    kernel=correction=0
    for d in range(1,17):
        for q in range(1,49):
            B=lambda D:int(D%d==0)
            A=lambda D:((D>0)-(D<0))*B(D)
            delta=lambda D:int(D==0)
            F=lambda D:int(D>0)*B(D)
            Gamma=lambda D:2*B(D)-B(D-q)-B(D+q)
            Xi=lambda D:2*A(D)-A(D-q)-A(D+q)
            Psi=lambda D:2*F(D)-F(D-q)-F(D+q)
            assert sum(Gamma(r) for r in range(d))==0
            assert all(Gamma(r)==0 for r in range(d))==(q%d==0)
            for D in range(-120,121):
                E=2*delta(D)-delta(D-q)-delta(D+q)
                assert 2*Psi(D)==Gamma(D)+Xi(D)-E
                if abs(D)>q:
                    assert Xi(D)==((D>0)-(D<0))*Gamma(D)
                    assert Psi(D)==(Gamma(D) if D>0 else 0)
                # Direct four-corner kernel at two displaced source locations.
                u=200;v=u+D
                K=lambda i,j:int(i<j and (j-i)%d==0)
                assert K(u+q,v+q)-K(u+q,v)-K(u,v+q)+K(u,v)==Psi(D)
                kernel+=1
            if q%d:
                plus=d*(2+q//d);minus=-plus
                assert plus>q and minus<-q and plus%d==minus%d==0
                assert Psi(plus)==2 and Psi(minus)==0
                correction+=1
    result=dict(all_checks_passed=True,frozen_agent_audits_unchanged=True,root_reruns=rows,
        independent_four_corner_and_periodic_decomposition_cases=kernel,
        orientation_free_periodic_correction_obstructions=correction,
        scope='Actual finite channel identities and restricted orientation-free correction obstruction; no full-prefix packing or matching optimum.')
    Path('scratch-root-exact-channel-and-mixed-kernel-rerun-audit.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(dict(all_checks_passed=True,exact_reruns=len(rows),kernel_cases=kernel,periodic_correction_cases=correction)))


if __name__=='__main__':main()
