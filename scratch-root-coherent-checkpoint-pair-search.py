"""Follow-up genuine-state-law probes with order-two inter-time coupling."""
from pathlib import Path
import importlib.util
import json

spec=importlib.util.spec_from_file_location('p','scratch-root-coherent-checkpoint-mixture-search.py')
p=importlib.util.module_from_spec(spec);spec.loader.exec_module(p)

rows=[]
for Q in [[4,3,2,1],[5,4,3,2,1],[3,4,2,1],[5,2,3,1]]:
    r=p.solve(6,Q,2,'C');rows.append(r)
    print(json.dumps({k:v for k,v in r.items() if k!='laws'}),flush=True)
Path('scratch-root-coherent-checkpoint-pair-search.json').write_text(json.dumps(rows,indent=2),encoding='utf-8')
