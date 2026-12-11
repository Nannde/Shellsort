"""Capture-only exact rerun of the Root fold/action audit."""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from unittest.mock import patch
import hashlib,importlib,json

def main():
    names=['scratch-root-two-sorted-fold-action.md','verify_root_two_sorted_fold_action.py','scratch-root-two-sorted-fold-action-audit.json']
    hashes={n:hashlib.sha256(Path(n).read_bytes()).hexdigest() for n in names}
    captured={}
    def capture(path,data,*args,**kwargs):
        assert path.name==names[2]
        captured[path.name]=json.loads(data)
        return len(data)
    with patch.object(Path,'write_text',capture),redirect_stdout(StringIO()):
        importlib.import_module('verify_root_two_sorted_fold_action').main()
    assert captured[names[2]]==json.loads(Path(names[2]).read_text(encoding='utf-8'))
    assert hashes=={n:hashlib.sha256(Path(n).read_bytes()).hexdigest() for n in names}
    out=dict(all_checks_passed=True,exact_rerun_matches=True,frozen_files_unchanged=True,hashes=hashes)
    Path('scratch-root-two-sorted-fold-action-rerun-audit.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(out))
if __name__=='__main__':main()
