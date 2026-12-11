"""Exact reproduction of the frozen same-input support audit."""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from unittest.mock import patch
import hashlib, importlib, json, runpy

def sha(name):return hashlib.sha256(Path(name).read_bytes()).hexdigest()
def main():
    names=['scratch-agent-two-sorted-first-hit-61.md','verify_agent_two_sorted_first_hit_61.py','scratch-agent-two-sorted-first-hit-audit-61.json']
    original={name:sha(name) for name in names}
    captured={};audit=names[2]
    def capture(path,data,*args,**kwargs):
        assert path.name==audit
        captured[path.name]=json.loads(data)
        return len(data)
    with patch.object(Path,'write_text',capture),redirect_stdout(StringIO()):
        runpy.run_path('verify_agent_two_sorted_first_hit_61.py',run_name='__main__')
    assert captured[audit]==json.loads(Path(audit).read_text(encoding='utf-8'))
    assert all(sha(name)==h for name,h in original.items())
    out=dict(all_checks_passed=True,exact_rerun_matches=True,frozen_files_unchanged=True,
             hashes=original,reproduced=captured[audit])
    Path('scratch-root-two-sorted-first-hit-rerun-audit.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(dict(all_checks_passed=True,exact_rerun_matches=True)))
if __name__=='__main__':main()
