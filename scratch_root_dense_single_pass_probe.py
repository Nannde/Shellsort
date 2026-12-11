"""Explore full rank-path means for a dense same-residue single pass."""
from verify_root_residue_congestion_potential import graph
from scipy.optimize import linprog
import scipy.sparse as sp

if __name__=='__main__':
    for r,q,t in [(3,7,1),(3,7,2),(4,5,1),(4,9,1),(5,6,1),(5,11,1),(5,11,2)]:
        p=q+t*r;st,ed=graph(r,p,(q,));rows=[];cols=[];data=[];rhs=[];n=len(st)
        for j,(u,v,c,w) in enumerate(ed):
            rows.extend([j,j,j]);cols.extend([u,v,n]);data.extend([1,-1,-1]);rhs.append(-w)
        res=linprog([0]*n+[1],A_ub=sp.coo_matrix((data,(rows,cols)),shape=(len(ed),n+1)).tocsr(),b_ub=rhs,bounds=[(None,None)]*(n+1),method='highs')
        print(r,q,p,n,res.success,res.fun,flush=True)
