"""Exact Root reruns of normalized-kernel birth and two-endpoint export interfaces."""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from unittest.mock import patch
import hashlib,importlib,json


def sha(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def main():
    rows=[]
    jobs=[('verify_agent_rank_normalized_large_birth_61','scratch-agent-rank-normalized-large-birth-audit-61.json'),
          ('verify_agent_rank_normalized_retained_fine_birth_61','scratch-agent-rank-normalized-retained-fine-birth-audit-61.json'),
          ('verify_agent_fourcolor_local_charge_export_61','scratch-agent-fourcolor-local-charge-export-audit-61.json')]
    for module,audit in jobs:
        before=sha(audit); verifier_before=sha(module+'.py'); captures={}
        def capture(path,data,*args,**kwargs):
            assert path.name==audit
            captures[path.name]=json.loads(data)
            return len(data)
        with patch.object(Path,'write_text',capture),redirect_stdout(StringIO()):
            importlib.import_module(module).main()
        assert sha(audit)==before and sha(module+'.py')==verifier_before
        assert captures[audit]==json.loads(Path(audit).read_text(encoding='utf-8'))
        rows.append(dict(verifier=module+'.py',verifier_hash=verifier_before,
                         agent_audit=audit,agent_audit_hash=before,
                         exact_rerun_matches=True,reproduced=captures[audit]))
        print(json.dumps(dict(exact_rerun=module,passed=True)),flush=True)
    result=dict(all_checks_passed=True,frozen_agent_audits_unchanged=True,root_reruns=rows,
      scope='All-input large births, separate retained-fine local births, and two-gap exterior/channel interfaces; no full-prefix rank upper or general no-go.')
    Path('scratch-root-normalized-birth-and-channel-export-rerun-audit.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(dict(all_checks_passed=True,exact_reruns=len(rows),agent_audits_unchanged=True)))


if __name__=='__main__':main()
