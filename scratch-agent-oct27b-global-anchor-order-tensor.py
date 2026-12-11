"""Exact ordinary periodic full-pass tensor diagnostic, not binary moves."""
import json,math


def held(V,g):
    H=len(V)
    return all(g+V[(r+g)%H]-V[r]>0 for r in range(H))


def fullpass(V,g):
    H=len(V);L=max(abs(v) for v in V);lim=2*L//g
    out=[0]*H;incoming=[0]*H
    for r in range(H):
        for k in range(1,lim+1):
            s=(r+k*g)%H
            if V[r]-V[s]>k*g:
                out[r]+=1;incoming[s]+=1
    result=[None]*H
    for r in range(H):
        motion=g*(out[r]-incoming[r]);s=(r+motion)%H
        assert result[s] is None
        result[s]=V[r]-motion
    assert max(abs(v) for v in result)<=L
    assert held(result,g)
    assert len({(r+v)%H for r,v in enumerate(result)})==H
    return result,sum(out)


def ds(r,B):
    result=0
    while r:result+=r%B;r//=B
    return result


def experiment(B,R,m):
    H=B**m;mu=R*H*m*(B-1)//2
    initial=[mu-R*H*ds(r,B) for r in range(H)]
    assert held(initial,H)
    assert all(held(initial,R*H+B**j) for j in range(m+1))
    orders={
      'descending':list(reversed(range(m))),
      'ascending':list(range(m)),
      'middle_out':sorted(range(m),key=lambda x:(abs(2*x-m+1),x)),
      'outside_in':sorted(range(m),key=lambda x:(min(x,m-1-x),x)),
    }
    results={}
    for name,order in orders.items():
        V=initial[:];fees=[];qdrop=[]
        for j in order:
            g=H+B**j;before=sum(v*v for v in V)
            if R==2 and name=='descending':
                dslo=lambda r:sum((r//(B**l))%B for l in range(j+1))
                dhi=lambda r:sum(B**l*((r//(B**l))%B) for l in range(j+1,m))
                C=V[0]
                assert V==[C-2*H*dslo(r)-2*dhi(r) for r in range(H)]
            V,w=fullpass(V,g);fees.append(w)
            if R==2 and name=='descending':
                assert w==H*(B-1)//2
                Cnext=C-(B-1)*(H-B**j)
                assert V==[Cnext-2*H*sum((r//(B**l))%B for l in range(j))
                           -2*sum(B**l*((r//(B**l))%B) for l in range(j,m))
                           for r in range(H)]
            qdrop.append(before-sum(v*v for v in V))
            assert held(V,H)
        assert all(held(V,H+B**j) for j in range(m))
        if R==2 and name=='descending':
            assert V==[H-1-2*r for r in range(H)]
        results[name]=dict(order=order,moves_per_period=sum(fees),
                           moves_per_key=sum(fees)/H,
                           normalized_by_m=sum(fees)/(H*m),
                           node_moves_per_key=[w/H for w in fees],
                           exact_Qdrops_per_period=qdrop)
    return dict(B=B,R=R,m=m,H=H,results=results)


def main():
    rows=[]
    for B,R,m in ((2,2,4),(4,2,2),(4,2,3),(4,2,4),(4,2,5),
                   (8,2,2),(8,2,3),(8,2,4),(8,4,3),(16,2,2),(16,4,3)):
        row=experiment(B,R,m);rows.append(row)
        print(json.dumps(dict(B=B,R=R,m=m,
                   prices={k:v['moves_per_key'] for k,v in row['results'].items()})),flush=True)
    out=dict(rows=rows,status='all checks passed; finite diagnostics only')
    with open('scratch-agent-oct27b-global-anchor-order-tensor-audit.json','w') as f:
        json.dump(out,f,indent=2)


if __name__=='__main__':main()
