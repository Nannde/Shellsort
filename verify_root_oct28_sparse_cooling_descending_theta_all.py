"""Exact descending-row PB recurrence when the anchor ratio R exceeds B."""
from collections import Counter
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import json

sp=spec_from_file_location('plateau','scratch-agent-oct28-lower-plateau-arbitrary-order.py')
plateau=module_from_spec(sp);sp.loader.exec_module(plateau)


def periodic_case(B,Hs):
    plan=plateau.plan(Hs,B);P=Hs[0];values=plateau.field(P,B,plan[0])
    rows=[];anchors=[]
    for s,H in enumerate(Hs[:-1]):
        total=0
        for d in reversed(plateau.digits(H,B)[0]):
            values,w=plateau.periodic_pass(values,H+d);total+=w
        values,w=plateau.periodic_pass(values,Hs[s+1]);anchors.append(w)
        expected=plateau.field(Hs[s+1],B,plan[s+1])
        target=[expected[r%Hs[s+1]]+Hs[s+1]*(r//Hs[s+1]) for r in range(P)]
        assert values==target
        expected_row=sum(H*(b-1)//2 for b in plateau.digits(H,B)[1])
        assert total>=expected_row
        assert H//Hs[s+1]>=2
        rows.append(dict(H=H,next=Hs[s+1],ratio=H//Hs[s+1],row_moves=total,
                         expected_row=expected_row,anchor_moves=w))
    return dict(B=B,Hs=Hs,rows=rows)


def finite_case(B,Hs):
    plan=plateau.plan(Hs,B);P=Hs[0];values=plateau.field(P,B,plan[0])
    ds,bs=plateau.digits(P,B);D=sum(plan[0][d]*(b-1) for d,b in zip(ds,bs))//2
    req=[]
    for s,H in enumerate(Hs[:-1]):
        req += [(H+d,'row') for d in reversed(plateau.digits(H,B)[0])]
        req += [(Hs[s+1],'anchor')]
    req.append((1,'tail'))
    T=len(req);N=P*((32*D*(T+1)+16*P+P-1)//P)
    raw=[values[i%P]+P*(i//P) for i in range(N)]
    order=sorted(raw);rank={v:i for i,v in enumerate(order)};x=[rank[v] for v in raw]
    W=C=S=row=checks=0
    for g,kind in req:
        out,pw=plateau.periodic_pass(values,g);w,c,s=plateau.literal_pass(x,g)
        W+=w;C+=c;S+=s
        if kind=='row':row+=w
        margin=4*D*(len(req)+1)
        for i in range(margin,N-margin):
            assert order[x[i]]==out[i%P]+P*(i//P);checks+=1
        values=out
    assert x==list(range(N)) and values==list(range(P))
    return dict(B=B,Hs=Hs,N=N,passes=len(req),moves=W,comparisons=C,scans=S,
                row_moves=row,bulk_checks=checks)


def main():
    periodic=[]
    for B,Hs in [(2,[4096,64,4,1]),(4,[4096,256,16,1]),
                 (8,[16384,256,4]),(16,[65536,1024,16])]:
        periodic.append(periodic_case(B,Hs))
    finite=[finite_case(2,[256,16,1]),finite_case(4,[256,16,1]),
            finite_case(8,[512,32,2])]
    result=dict(status='passed',periodic_cases=len(periodic),
                periodic_rows=sum(len(x['rows']) for x in periodic),
                finite_cases=len(finite),finite_passes=sum(x['passes'] for x in finite),
                finite_bulk_checks=sum(x['bulk_checks'] for x in finite),
                periodic_results=periodic,finite_results=finite)
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if not k.endswith('_results')}))


if __name__=='__main__':main()
