"""Literal ordinary mixed-history graph deletion identity checks.
New checker; no registered code imported or executed.
"""
import importlib.util,random,json,math
s=importlib.util.spec_from_file_location('U','scratch-route-inverse-pressure-unit-grid.py')
U=importlib.util.module_from_spec(s);s.loader.exec_module(U)

def check(p):
    x=list(p);n=len(x);m=n//2
    def graph():return{(i,j)for i in range(m)for j in range(m,n)if x[i]>x[j]}
    I=graph();initial=len(I);W=mass=0;lastphi=None
    for i,j in U.network(n):
        A,B=x[i],x[j]
        if A<=B:continue
        predicted={(i,k)for k in range(m,n)if B<=x[k]<A}|{(k,j)for k in range(m)if B<x[k]<=A}
        assert len(predicted)==A-B
        x[i],x[j]=B,A;J=graph()
        assert J<=I and I-J==predicted
        def phi(G):
            d=[0]*n
            for u,v in G:d[u]+=1;d[v]+=1
            return sum(math.log1p(v)for v in d)
        before,after=phi(I),phi(J);assert before>after
        c=sum(u==i for u,v in J);d=sum(v==j for u,v in J)
        r=sum(u==i for u,v in predicted);ell=sum(v==j for u,v in predicted)
        assert r+ell-1==A-B
        own=math.log1p(r/(c+1))+math.log1p(ell/(d+1))
        assert before-after+1e-12>=own
        assert own+1e-12>=math.log1p((A-B+1)/(c+d+2))
        W+=1;mass+=A-B;I=J
    assert not I and mass==initial
    return W,mass

if __name__=='__main__':
    rng=random.Random(312449);rows=[]
    for n in(4,8,16,32,64):
        moves=mass=0
        for _ in range(30):
            p=list(range(n));rng.shuffle(p);w,d=check(p);moves+=w;mass+=d
        row=dict(n=n,histories=30,successes=moves,deleted_physical_edges=mass)
        rows.append(row);print(row,flush=True)
    open('scratch-route-inverse-pressure-ferrers-hook-deletion.json','w').write(json.dumps(rows,indent=2))
