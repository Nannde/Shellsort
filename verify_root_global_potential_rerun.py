"""Exact frozen global-interface rerun plus a one-byte TeX typesetting repair."""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from unittest.mock import patch
import hashlib, importlib, json

def sha(name):return hashlib.sha256(Path(name).read_bytes()).hexdigest()
def main():
    names=['scratch-agent-global-potential-61.md','verify_agent_global_potential_61.py','scratch-agent-global-potential-audit-61.json']
    original={name:sha(name) for name in names}
    source=Path(names[0]).read_bytes()
    assert source.count(bytes([13]))==1
    corrected=Path('scratch-root-common-word-risk-potential-interface.md').read_bytes()
    assert corrected.endswith(source.replace(bytes([13]),b'\\r'))
    assert not any(c<32 and c not in (10,9) for c in corrected)
    audit=names[2];captured={}
    def capture(path,data,*args,**kwargs):
        assert path.name==audit
        captured[path.name]=json.loads(data)
        return len(data)
    with patch.object(Path,'write_text',capture),redirect_stdout(StringIO()):
        importlib.import_module('verify_agent_global_potential_61').main()
    assert captured[audit]==json.loads(Path(audit).read_text(encoding='utf-8'))
    assert all(sha(name)==h for name,h in original.items())
    out=dict(all_checks_passed=True,exact_rerun_matches=True,frozen_files_unchanged=True,
             hashes=original,one_isolated_TeX_carriage_return_repaired_in_independent_copy=True,
             corrected_note_sha256=sha('scratch-root-common-word-risk-potential-interface.md'))
    Path('scratch-root-global-potential-rerun-audit.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(dict(all_checks_passed=True,exact_rerun_matches=True,frozen_files_unchanged=True)))
if __name__=='__main__':main()
