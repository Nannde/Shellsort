"""New focused actual rotated sparse-row trajectory on the saved PB source."""
from pathlib import Path
import importlib.util
import json

spec=importlib.util.spec_from_file_location('pb','scratch-agent-oct28-algebra-global-plateau-coefficient-reactivation-check.py')
pb=importlib.util.module_from_spec(spec)
spec.loader.exec_module(pb)


def held(v,g):
    P=len(v)
    return all(g+v[(r+g)%P]>v[r] for r in range(P))


def moments(v):
    return dict(Q=sum(x*x for x in v),L1=sum(abs(x) for x in v))


def shape(v,H,t,c):
    """Test the actual field against one additive c-digit frame, no inference."""
    P=len(v)
    if any(v[r]!=v[r%H] for r in range(P)):
        return dict(period_H=False,frame_additive=False)
    zero=v[0]
    B=1<<t
    ds=[]
    d=1
    while d<H:
        ds.append(d)
        d*=B
    coefficients=[zero-v[(c*d)%H] for d in ds]
    inverse=pow(c,-1,H)
    maxerror=0
    for r in range(H):
        q=inverse*r%H
        predicted=zero
        for gamma in coefficients:
            predicted-=gamma*(q%B)
            q//=B
        maxerror=max(maxerror,abs(predicted-v[r]))
    return dict(period_H=True,frame_additive=maxerror==0,frame_max_error=maxerror,
                inferred_coefficients=coefficients)


def run(hs,t,rotate):
    tables,posts=pb.coefficients(hs,t)
    P=1<<hs[0]
    v=pb.field(hs[0],t,tables[0])
    source=v[:]
    oldH=2*P
    oldc=1
    B=1<<t
    records=[]
    total=0
    for h in hs[:-1]:
        H=1<<h
        R=oldH//H
        ell=B+2*R+3
        rho=2*R+3
        c=(oldc*pow(2*R+3-B,-1,H))%H if rotate else 1
        oldv=v
        v,w=pb.fullpass(v,H)
        total+=w
        anchor=dict(gap=H,moves=w,before=moments(oldv),after=moments(v))
        row=[]
        for j in reversed(range(len(pb.radices(h,t)))):
            d=1<<(j*t)
            g=H+c*d%H
            assert held(v,B*g) and held(v,ell*g)
            if rotate:
                assert held(v,rho*g)
            before=moments(v)
            v,w=pb.fullpass(v,g)
            assert held(v,g)
            total+=w
            row.append(dict(gap=g,moves=w,before=before,after=moments(v),
                            additive_current_frame=shape(v,H,t,c),
                            additive_unit_frame=shape(v,H,t,1)))
        records.append(dict(h=h,H=H,R=R,t=t,c=c,ell=ell,rho=rho,anchor=anchor,row=row,
                            row_moves=sum(x['moves'] for x in row),
                            output=moments(v),output_frame=shape(v,H,t,c)))
        oldH,oldc=H,c
    # A real complete tail: finish with ordinary gap1 on this same field.
    v,w=pb.fullpass(v,1)
    assert v==[0]*P
    return dict(hs=hs,t=t,rotate=rotate,initial_field=source,records=records,
                total_moves_per_period=total+w,tail_moves=w,final_field=v)


def main():
    results=[]
    for hs,t in (([7,6,5,4],2),([8,6,5,3],3)):
        for rotate in (False,True):
            r=run(hs,t,rotate)
            results.append(r)
            print(json.dumps(dict(hs=hs,t=t,rotate=rotate,
                rows=[x['row_moves'] for x in r['records']],
                tail=r['tail_moves'],total=r['total_moves_per_period'],
                output_additive=[x['output_frame']['frame_additive'] for x in r['records']])),flush=True)
    Path(__file__).with_suffix('.json').write_text(json.dumps(dict(
        scope='focused new rotating candidate on one PB source; no uniform fee inference',results=results),indent=2)+'\n',encoding='utf8')


if __name__=='__main__':
    main()
