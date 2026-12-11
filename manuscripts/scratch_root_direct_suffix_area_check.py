"""Direct full-profile enumeration, independent of five-field DP compression."""
import json
from scratch_root_capacity_suffix_area_dp import optimize

def valid(A):
    L=len(A)-1;H=max(A);T=max(i for i,a in enumerate(A) if a==H);cap=(3**H-1)//2
    if 2*L-T>cap or 2*L+3**(H-A[-1])>3**H:return False
    for j in range(1,L+1):
        K=max(A[j:])
        if K>=H:continue
        if K==H-1:
            V=next(u for u in range(j,L+1) if A[u]==H-1)
            if 2*L+1-2*j+V>cap:return False
        elif 4*L+2-2*j-T>cap:return False
    return True

def exhaustive(k):
    bound=(3**(k-1)+1)//2;nodes=0;best=-1;count=0
    def dfs(A,S):
        nonlocal nodes,best,count
        nodes+=1;h=max(A);L=len(A)-1
        if h==k:best=max(best,k*L-S);count+=1;return
        if L>=bound:return
        for a in (A[-1]-1,A[-1]+1):
            if a<=0 or a>k:continue
            B=A+[a]
            if a==k or valid(B):dfs(B,S+a)
    dfs([0],0)
    return dict(k=k,max_deficit=best,profiles=count,nodes=nodes)

def H(e):
    out=0
    while e:d=(e+1)%3-1;e=(e-d)//3;out+=abs(d)
    return out

def V(A):
    m=len(A)-1;s=0;ans=0
    for j,a in enumerate(A[1:],1):s+=a;ans=max(ans,s+(m-j)*a)
    return ans
if __name__=='__main__':
    for k in range(1,5):print(json.dumps(exhaustive(k)))
    a=[0]+optimize(5)['witness'];a+= [H(i) for i in range(42,101)]
    assert all(valid(a[:L+1]) for L in range(1,101))
    print(json.dumps(dict(abstract_curve_cost=V(a),pure_three_cost=V([H(i) for i in range(101)]),curve=a)))
