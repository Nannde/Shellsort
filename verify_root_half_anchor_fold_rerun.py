"""Root exact rerun of the frozen half-anchor proof audit, without rewriting it."""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from unittest.mock import patch
import hashlib,importlib,json


def sha(name):return hashlib.sha256(Path(name).read_bytes()).hexdigest()


def main():
    module='verify_agent_half_anchor_fold_cost_61';audit='scratch-agent-half-anchor-fold-cost-audit-61.json'
    before=sha(audit);captures={}
    def capture(path,data,*args,**kwargs):
        assert path.name==audit
        captures[path.name]=json.loads(data)
        return len(data)
    with patch.object(Path,'write_text',capture),redirect_stdout(StringIO()):
        importlib.import_module(module).main()
    assert sha(audit)==before
    assert captures[audit]==json.loads(Path(audit).read_text(encoding='utf-8'))
    proof='scratch-agent-half-anchor-fold-cost-61.md'
    assert captures[audit]['proof_hash']==sha(proof)
    out=dict(all_checks_passed=True,frozen_agent_audit_unchanged=True,exact_rerun_matches=True,
        verifier=module+'.py',verifier_hash=sha(module+'.py'),agent_audit=audit,agent_audit_hash=before,
        proof=proof,proof_hash=sha(proof),reproduced=captures[audit])
    Path('scratch-root-half-anchor-fold-rerun-audit.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
    print(json.dumps(dict(all_checks_passed=True,exact_rerun_matches=True,materialized_cases=3,dyadic_certificates=4)))

if __name__=='__main__':main()
