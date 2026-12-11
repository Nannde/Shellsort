from pathlib import Path
import importlib.util
import json
spec=importlib.util.spec_from_file_location('p','scratch-root-coherent-checkpoint-mixture-search.py')
p=importlib.util.module_from_spec(spec);spec.loader.exec_module(p)
rows=[]
for Q in [[6,4,3,2,1],[5,3,2,1]]:
    r=p.solve(7,Q,2,'W');rows.append(r)
    print(json.dumps({k:v for k,v in r.items() if k!='laws'}),flush=True)
Path('scratch-root-coherent-checkpoint-order-two-seven.json').write_text(json.dumps(rows,indent=2),encoding='utf-8')
