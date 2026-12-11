"""Root exact replay of witness-pool transport and carefully scoped reuse examples."""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from unittest.mock import patch
import hashlib,importlib,json


def sha(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def main():
    module='verify_agent_mixed_channel_witness_transport_and_reuse_61'
    audit='scratch-agent-mixed-channel-witness-transport-and-reuse-audit-61.json'
    before=sha(audit);captures={}
    def capture(path,data,*args,**kwargs):
        assert path.name==audit
        captures[path.name]=json.loads(data)
        return len(data)
    with patch.object(Path,'write_text',capture),redirect_stdout(StringIO()):
        importlib.import_module(module).main()
    assert sha(audit)==before
    assert captures[audit]==json.loads(Path(audit).read_text(encoding='utf-8'))
    result=dict(all_checks_passed=True,frozen_agent_audit_unchanged=True,
        verifier=module+'.py',verifier_hash=sha(module+'.py'),agent_audit=audit,
        agent_audit_hash=before,exact_rerun_matches=True,reproduced=captures[audit],
        scope='Fixed-pool exact ledger; multiplicity-one matching for the constructed prefix only; large fitting input is analytic plus actual chain prefix, not a materialized billion-element full pass.')
    Path('scratch-root-witness-pool-transport-rerun-audit.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(dict(all_checks_passed=True,pool_windows=captures[audit]['pool_windows'],
        actual_pool_swaps=captures[audit]['actual_pool_swaps'],cases=len(captures[audit]['rows']))))


if __name__=='__main__':main()
