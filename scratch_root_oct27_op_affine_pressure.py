"""Exact periodic affine pressure source along the whole actual OP direct word."""
import importlib.util
from pathlib import Path
import json


def mod(name,path):
    s=importlib.util.spec_from_file_location(name,path);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m


def inverse_coeff(v):
    H=len(v);position=[0]*H
    for r,x in enumerate(v):position[x%H]=r-H*(x//H)
    c=position[0];w=[position[1<<j]-c for j in range(H.bit_length()-1)]
    affine=all(position[a]==c+sum(w[j] for j in range(len(w)) if a>>j&1) for a in range(H))
    return affine,c,w


def main():
    op=mod('op','scratch-agent-oct27-global-build-odd-parent-geometric-package.py')
    engine=mod('period','scratch-agent-oct27-joint-geometry-odd-base-orbits.py')
    results=[]
    for h in range(3,11):
        for t in sorted({3,min(h,max(3,h.bit_length()-1)),min(h,5)}):
            H=1<<h;pg=op.construct(h,t);v=[-(H-1)*r for r in range(H)]
            rows=[];total=0
            for index,(g,_,_,_,_) in enumerate(pg['modules']):
                assert all(v[i]<v[(i+2*g)%H]+H*((i+2*g)//H) for i in range(H))
                v,W=engine.infinite_pass(v,g);total+=W
                affine,c,weights=inverse_coeff(v)
                rows.append({'row':index//h+1,'valuation':h-1-index%h,'gap':g,
                             'period_moves':W,'affine_inverse':affine,'constant':c,'weights':weights})
            out={'h':h,'t':t,'period':H,'targets':len(rows),'period_moves':total,'rows':rows}
            results.append(out)
            print(json.dumps({'h':h,'t':t,'moves_per_period':total,'period':H,
                              'first_row_moves':sum(x['period_moves'] for x in rows[:h]),
                              'affine_boundaries':sum(x['affine_inverse'] for x in rows)}),flush=True)
    Path(__file__).with_name('scratch-root-oct27-op-affine-pressure-lab.json').write_text(json.dumps({'results':results,'scope':'One deterministic affine ordinary-periodic source, actual full direct histories; no all-input bound or finite transfer assumed.'},indent=2),encoding='utf8')


if __name__=='__main__':main()
