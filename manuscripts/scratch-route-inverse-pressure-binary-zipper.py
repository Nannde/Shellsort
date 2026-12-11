"""Exact plane-rank-splice / binary zipper identities; no access bound.
Uses only the new forest constructor, not a registered checker.
"""
import importlib.util,json
from fractions import Fraction
from math import prod

spec=importlib.util.spec_from_file_location('fh','scratch-route-inverse-pressure-forest-hook.py')
fh=importlib.util.module_from_spec(spec);spec.loader.exec_module(fh)

def binary(F):
    assert len(F['roots'])==1
    root=F['roots'][0];left={};right={};parent={}
    for u,cs in enumerate(F['children']):
        for j,c in enumerate(cs):
            left[c]=cs[j-1] if j else None
            right[c]=F['children'][c][-1] if F['children'][c] else None
    br=F['children'][root][-1] if F['children'][root] else None
    for v in left:
        for c in (left[v],right[v]):
            if c is not None:parent[c]=v
    if br is not None:parent[br]=None
    return br,left,right,parent

def rotate(br,l,r,p,x,direction):
    y=r[x] if direction=='L' else l[x];assert y is not None
    old=p[x];middle=l[y] if direction=='L' else r[y]
    if old is None:br=y
    elif l[old]==x:l[old]=y
    else:assert r[old]==x;r[old]=y
    p[y]=old;p[x]=y
    if direction=='L':r[x]=middle;l[y]=x
    else:l[x]=middle;r[y]=x
    if middle is not None:p[middle]=x
    return br

def weighted(F,w):
    masses={}
    def walk(v):
        masses[v]=w[v]+sum(walk(c)for c in F['children'][v]);return masses[v]
    for r in F['roots']:walk(r)
    return prod(masses.values()),masses

if __name__=='__main__':
    rows=[]
    for n in range(3,10):
        trees=edges=rots=0
        for z in fh.compositions(n-1,n):
            F=fh.from_chips(z);trees+=1
            w=tuple(1+i*i for i in range(n));oldhook,mass=weighted(F,w)
            for v in range(n):
                if not z[v]:continue
                # Weighted exact ratio works even for root-changing splices.
                out=list(z);out[v]-=1;out[(v-1)%n]+=1;G=fh.from_chips(out)
                newhook,_=weighted(G,w);C=F['children'][v][-1]
                h=mass[v]-mass[C];path=fh.edge_ratio(F,v)['growing_path']
                ratio=Fraction(h,mass[v])
                for u in path:ratio*=Fraction(mass[u]+h,mass[u])
                assert ratio==Fraction(newhook,oldhook)
                # Fixed-root ordinary BST form, without a moving cyclic cut.
                if F['parent'][v] is None:continue
                br,l,r,p=binary(F);C=F['children'][v][-1]
                assert r[v]==C
                br=rotate(br,l,r,p,v,'L');count=1
                while l[v] is not None:
                    br=rotate(br,l,r,p,v,'R');count+=1
                target,tl,tr,tp=binary(G)
                assert (br,l,r)==(target,tl,tr),(z,v,F,G)
                assert count==1+len(path)
                # Unweighted total subtree mass is total depth plus n.
                delta=sum(G['size'])-sum(F['size'])
                hsize=F['size'][v]-F['size'][C]
                assert delta==hsize*len(path)-F['size'][C]
                edges+=1;rots+=count
        row=dict(n=n,cyclic_trees=trees,nonroot_zipper_edges=edges,explicit_binary_rotations=rots)
        rows.append(row);print(row,flush=True)
    open('scratch-route-inverse-pressure-binary-zipper.json','w').write(json.dumps(rows,indent=2))
