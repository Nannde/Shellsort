"""Reproduce four frozen independent audits without writing to their files."""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from unittest.mock import patch
import hashlib, importlib, json

ROWS = [
 ('verify_agent_rational_anchor_denominator_clearing_61', 'scratch-agent-rational-anchor-denominator-clearing-audit-61.json', 'scratch-agent-rational-anchor-denominator-clearing-61.md'),
 ('verify_agent_full_prefix_g_grid_certificate_audit_61', 'scratch-agent-full-prefix-g-grid-certificate-audit-61.json', 'scratch-agent-full-prefix-g-grid-certificate-audit-61.md'),
 ('verify_agent_weighted_positive_phase_boundary_budget_61', 'scratch-agent-weighted-positive-phase-boundary-budget-audit-61.json', 'scratch-agent-weighted-positive-phase-boundary-budget-61.md'),
 ('verify_agent_finite_coset_weighted_obstruction_61', 'scratch-agent-finite-coset-weighted-obstruction-audit-61.json', 'scratch-agent-finite-coset-weighted-obstruction-61.md'),
]
def sha(name):
    return hashlib.sha256(Path(name).read_bytes()).hexdigest()

def main():
    records=[]
    for module,audit,proof in ROWS:
        originals={name:sha(name) for name in (module+'.py',audit,proof)}
        captures={}
        def capture(path,data,*args,**kwargs):
            assert path.name==audit, str(path)
            captures[path.name]=json.loads(data)
            return len(data)
        with patch.object(Path,'write_text',capture),redirect_stdout(StringIO()):
            importlib.import_module(module).main()
        assert set(captures)=={audit}
        assert captures[audit]==json.loads(Path(audit).read_text(encoding='utf-8'))
        assert all(sha(name)==old for name,old in originals.items())
        records.append(dict(verifier=module+'.py',proof=proof,audit=audit,hashes=originals,
                            exact_rerun_matches=True,frozen_files_unchanged=True))
        print(json.dumps(dict(module=module,exact_rerun_matches=True)),flush=True)
    out=dict(all_checks_passed=True,records=records)
    Path('scratch-root-certificate-boundary-bundle-rerun-audit.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')

if __name__=='__main__':main()
