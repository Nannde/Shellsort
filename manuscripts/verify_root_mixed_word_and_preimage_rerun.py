"""Root reruns of complete class word, exact preimages, and general defect bound.
Agent proof/verifier/audit files are read-only during these reproductions.
"""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from unittest.mock import patch
import hashlib, importlib, json


def sha(path): return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def main():
    rows=[]
    for module,audit in [
      ('verify_agent_d_sorted_mixed_word_61','scratch-agent-d-sorted-mixed-word-audit-61.json'),
      ('verify_agent_affine_fold_preimage_caps_61','scratch-agent-affine-fold-preimage-caps-audit-61.json'),
      ('verify_agent_finite_Id_multiplicity_61','scratch-agent-finite-Id-multiplicity-audit-61.json')]:
        before=sha(audit); captures={}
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
    result=dict(all_checks_passed=True,frozen_agent_audits_unchanged=True,
                root_reruns=rows,
                scope='complete d-sorted-class upper, exact retained preimages, and single-pass all-input defect bound; no global all-input optimum')
    Path('scratch-root-mixed-word-and-preimage-rerun-audit.json').write_text(
        json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(dict(all_checks_passed=True,exact_reruns=len(rows),unchanged_agent_audits=True)))

if __name__=='__main__':main()
