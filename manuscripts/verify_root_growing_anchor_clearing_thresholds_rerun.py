"""Exact reproduction of the frozen same-input support audit."""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from unittest.mock import patch
import hashlib, importlib, json

def sha(name):return hashlib.sha256(Path(name).read_bytes()).hexdigest()
def main():
    names=['scratch-agent-growing-anchor-clearing-thresholds-61.md','verify_agent_growing_anchor_clearing_thresholds_61.py','scratch-agent-growing-anchor-clearing-thresholds-audit-61.json']
    original={name:sha(name) for name in names}
    captured={};audit=names[2]
    def capture(path,data,*args,**kwargs):
        assert path.name==audit
        captured[path.name]=json.loads(data)
        return len(data)
    with patch.object(Path,'write_text',capture),redirect_stdout(StringIO()):
        importlib.import_module('verify_agent_growing_anchor_clearing_thresholds_61').main()
    assert captured[audit]==json.loads(Path(audit).read_text(encoding='utf-8'))
    assert all(sha(name)==h for name,h in original.items())
    out=dict(all_checks_passed=True,exact_rerun_matches=True,frozen_files_unchanged=True,
             hashes=original,reproduced=captured[audit])
    Path('scratch-root-growing-anchor-clearing-thresholds-rerun-audit.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(dict(all_checks_passed=True,exact_rerun_matches=True)))
if __name__=='__main__':main()
