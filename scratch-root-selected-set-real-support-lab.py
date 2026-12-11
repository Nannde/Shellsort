"""Bounded application of383 selector to saved376 support DATA.

UNREGISTERED diagnostics only. Selected periods/ensembles are not complete
subset searches or all-input cost bounds. Saved support is NOT independently
ALL-period certified. New383 implementation is reused, frozen bytes untouched.
"""
from pathlib import Path
from fractions import Fraction
import json
from scratch_root_distance_ball_source_selection import (
    distance_matrix,select_source,finite_inventory)


def main():
    data=json.loads(Path('scratch-root-all-threshold-triangle-nonresonant-support-audit.json').read_text())
    support=data['supportRows'][0]['support'];N=256**6;rows=[]
    for d in [8,12,16,24]:
        edges={}
        for g in support:
            if g<d or g%d==0:continue
            s=g%d;c=(g-1)//d;edges[s]=min(edges.get(s,c),c)
        edges=sorted(edges.items());D=distance_matrix(d,edges)
        assert all(v is not None for row in D for v in row)
        center_vectors=[[D[r][a] for r in range(d)] for a in range(d)]
        best_center=max(finite_inventory(F,N) for F in center_vectors)
        for p in [Fraction(1,d),Fraction(1,2)]:
            for reverse in [False,True]:
                selection=select_source(D,N,p,reverse);F=selection['source']
                assert all(F[r]-F[(r+s)%d]<=c for s,c in edges for r in range(d))
                assert all(F[r]-F[(r+g)%d]<=(g-1)//d for g in support if g>=d for r in range(d))
                row=dict(N=N,d=d,p=str(p),reverse=reverse,
                         bestCenterInventory=best_center,selection=selection,
                         selectedLowerPerN=str(Fraction(selection['inventory'],(2*d-3)*N)),
                         centerLowerPerN=str(Fraction(best_center,(2*d-3)*N)),
                         scope='ONE selected source; no ratio guarantee to optimal subset/full cone')
                rows.append(row)
                Path('scratch-root-selected-set-real-support-lab.json').write_text(json.dumps(
                    dict(scope='Selected-period ensemble certificate on saved376 support DATA; '
                               'not an all-period realization proof or any cost upper.',rows=rows),
                    indent=2),encoding='utf-8')
                print(json.dumps({k:row[k] for k in ['d','p','reverse','selectedLowerPerN','centerLowerPerN']}),flush=True)


if __name__=='__main__':main()
