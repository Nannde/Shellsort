"""Exact Root reruns of weighted contraction, charge, history, and binary word interfaces."""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from unittest.mock import patch
import hashlib,importlib,json


def sha(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def main():
    rows=[]
    jobs=[('verify_agent_keyspan_monotonicity_61','scratch-agent-keyspan-monotonicity-audit-61.json'),
          ('verify_agent_keyspan_charge_payment_61','scratch-agent-keyspan-charge-payment-audit-61.json'),
          ('verify_agent_binary_history_charge_interface_61','scratch-agent-binary-history-charge-interface-audit-61.json'),
          ('verify_agent_binary_global_moment_61','scratch-agent-binary-global-moment-audit-61.json'),
          ('verify_agent_retained_gcd_dyadic_central_fit_61','scratch-agent-retained-gcd-dyadic-central-fit-audit-61.json')]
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
                         agent_audit=audit,agent_audit_hash=before,
                         exact_rerun_matches=True,reproduced=captures[audit]))
        print(json.dumps(dict(exact_rerun=module,passed=True)),flush=True)
    result=dict(all_checks_passed=True,frozen_agent_audits_unchanged=True,root_reruns=rows,
      scope='universal weighted contraction; conditional finite charge; actual certified binary histories; no distinct-rank optimum')
    Path('scratch-root-keyspan-and-binary-history-rerun-audit.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(dict(all_checks_passed=True,exact_reruns=len(rows),agent_audits_unchanged=True)))

if __name__=='__main__':main()
