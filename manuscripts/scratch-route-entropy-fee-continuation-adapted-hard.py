"""Recursive numerical hard order for a complete aligned Gray biclique.
Returns ONE full numeric order, keeping both recursion children coherent.
"""


def hard_order(sources,sinks,colors):
    sources=tuple(sources);sinks=tuple(sinks);colors=tuple(colors)
    assert len(sources)==len(sinks) and len(colors)==2*len(sources)
    allvertices=tuple(('S',x) for x in sources)+tuple(('T',x) for x in sinks)

    def rec(S,T,C):
        if len(S)==1:
            assert T[0]-S[0] in C
            return [('T',T[0]),('S',S[0])]
        early=set(C[:len(C)//2]);vertices=[('S',x) for x in S]+[('T',x) for x in T]
        adj={v:[] for v in vertices}
        for x in S:
            for y in T:
                if y-x in early:adj['S',x].append(('T',y));adj['T',y].append(('S',x))
        components=[];seen=set()
        for v in vertices:
            if v in seen:continue
            stack=[v];seen.add(v);component=[]
            while stack:
                u=stack.pop();component.append(u)
                for w in adj[u]:
                    if w not in seen:seen.add(w);stack.append(w)
            components.append(component)
        assert len(components)==2 and all(len(v)==len(S) for v in components)
        # The later half is the COMPLETE cross between the two child groups.
        late=set(C[len(C)//2:])
        assert all(y-x in late for a in components[0] for b in components[1]
                   for x,y in ((a[1],b[1]),) if a[0]=='S' and b[0]=='T')
        assert all(y-x in late for a in components[1] for b in components[0]
                   for x,y in ((a[1],b[1]),) if a[0]=='S' and b[0]=='T')
        orders=[]
        for component in components:
            SS=sorted(x for k,x in component if k=='S');TT=sorted(x for k,x in component if k=='T')
            assert len(SS)==len(TT)==len(S)//2
            orders.append(rec(SS,TT,C[:len(C)//2]))
        return orders[0]+orders[1]

    order=rec(sources,sinks,colors);rank={v:i for i,v in enumerate(order)}
    return tuple(rank[v] for v in allvertices)


def literal(sources,sinks,colors,p):
    m=len(sources);L=list(p[:m]);R=list(p[m:]);W=0
    for c in colors:
        for i,s in enumerate(sources):
            for j,t in enumerate(sinks):
                if t-s==c and L[i]>R[j]:L[i],R[j]=R[j],L[i];W+=1
    return W


if __name__=='__main__':
    from importlib.util import spec_from_file_location,module_from_spec
    s=spec_from_file_location('H','scratch-route-entropy-fee-continuation-firstband-hard.py');H=module_from_spec(s);s.loader.exec_module(H)
    for n in (4,8,16,32,64,128,256):
        m=n//2;S=range(m);T=range(m-1,2*m-1)
        for reverse in (False,True):
            C=H.gray(n)
            if reverse:C=C[::-1]
            p=hard_order(S,T,C);W=literal(S,T,C,p);expected=n*n.bit_length()//4
            assert W==expected
        print(dict(n=n,both_gray_orientations_exact=expected),flush=True)
