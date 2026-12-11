"""Root reruns of new local affine mixing results, without rewriting agent audits."""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from unittest.mock import patch
import hashlib
import importlib
import json


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def main():
    results = []
    for module, audit in [
        ('verify_agent_affine_mixing_gate_61', 'scratch-agent-affine-mixing-gate-audit-61.json'),
        ('verify_agent_affine_halfperiod_mixer_61', 'scratch-agent-affine-halfperiod-mixer-audit-61.json')]:
        before = sha(audit)
        captures = {}
        def capture(path, data, *args, **kwargs):
            assert path.name == audit, str(path)
            captures[path.name] = json.loads(data)
            return len(data)
        with patch.object(Path, 'write_text', capture), redirect_stdout(StringIO()):
            importlib.import_module(module).main()
        assert sha(audit) == before
        expected = json.loads(Path(audit).read_text(encoding='utf-8'))
        assert captures[audit] == expected
        results.append(dict(verifier=module+'.py', verifier_hash=sha(module+'.py'),
                            agent_audit=audit, agent_audit_hash=before,
                            exact_rerun_matches=True, reproduced=captures[audit]))
    result = dict(all_checks_passed=True, frozen_agent_audits_unchanged=True,
                  root_reruns=results,
                  scope='local mixing/cone and source-specific half-period statements; no all-input upper')
    Path('scratch-root-local-mixing-rerun-audit.json').write_text(
        json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(dict(all_checks_passed=True, reruns=len(results),
                         unchanged_agent_audits=True)))


if __name__=='__main__': main()
