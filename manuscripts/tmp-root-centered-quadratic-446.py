"""UNREGISTERED exact-checked small quadratic centered-fee LP discovery."""
from fractions import Fraction as F
from itertools import combinations,permutations
from pathlib import Path
import json
import numpy as np
from scipy.optimize import linprog


def fees(H,B,z,word):
    N=2*H;a=[None]*N;k=0
    for i in range(N):
        if B>>i&1:a[i]=k;k+=1
    marker=k;a[z]=k;k+=1
    for i in range(N):
        if a[i] is None:a[i]=k;k+=1
    plus=minus=0
    for d in word:
        for i in range(H-d):
            j=H+i+d
            if a[i]>a[j]:
                plus+=a[i]==marker;minus+=a[j]==marker;a[i],a[j]=a[j],a[i]
    return F(plus+minus,2)


def main():
    rows=[]
    for H in (2,3,4):
        N=2*H;pairs=list(combinations(range(N),2));P=1+N+len(pairs)
        words=tuple(permutations(range(H)));edges=[];matrix=[];rhs=[]
        for B in range(1<<N):
            for z in range(N):
                if B>>z&1:continue
                r=sum((fees(H,B,z,w) for w in words),F(0))/len(words)
                a=np.zeros(P);a[0]=-1;a[1+z]=-1
                for k,(i,j) in enumerate(pairs):
                    if (i==z and B>>j&1) or (j==z and B>>i&1):a[1+N+k]=-1
                edges.append((B,z,r));matrix.append(a);rhs.append(-float(r))
        objective=np.zeros(P);objective[0]=1;end=np.ones((1,P));end[0,0]=0
        lp=linprog(objective,A_ub=np.array(matrix),b_ub=rhs,A_eq=end,b_eq=[0],
                   bounds=[(None,None)]*P,method='highs')
        assert lp.success
        primal=list(map(lambda x:F(float(x)).limit_denominator(10000000),lp.x))
        def Q(B):
            return sum((primal[1+i] for i in range(N) if B>>i&1),F(0))+sum(
                (primal[1+N+k] for k,(i,j) in enumerate(pairs) if B>>i&1 and B>>j&1),F(0))
        full=(1<<N)-1
        def tau(B):return full^sum(1<<(N-1-i) for i in range(N) if B>>i&1)
        odd=[(Q(B)-Q(tau(B)))/2 for B in range(1<<N)]
        assert odd[0]==odd[-1]==0
        assert all(primal[0]+odd[B|1<<z]-odd[B]>=r for B,z,r in edges)
        dual=list(map(lambda x:F(float(-x)).limit_denominator(10000000),lp.ineqlin.marginals))
        moments=[F(0)]*(P-1);value=F(0)
        for (B,z,r),w in zip(edges,dual):
            assert w>=0;value+=w*r;moments[z]+=w
            for k,(i,j) in enumerate(pairs):
                if (i==z and B>>j&1) or (j==z and B>>i&1):moments[N+k]+=w
        assert sum(dual,F(0))==1 and all(v==F(1,N) for v in moments) and value==primal[0]
        row=dict(H=H,status='exact_relative_to_literal_fee_table',price=str(primal[0]),
                 totalBudget=str(N*primal[0]),originalQuadraticCoefficients=list(map(str,primal)),
                 pairs=pairs,oddPotentialTable=list(map(str,odd)),
                 dualRows=[dict(lowMask=B,marker=z,centeredFee=str(r),weight=str(w))
                           for (B,z,r),w in zip(edges,dual) if w])
        rows.append(row)
        print(json.dumps(dict(H=H,price=row['price'],totalBudget=row['totalBudget'],dualRows=len(row['dualRows']))),flush=True)
        Path('tmp-root-centered-quadratic-446-lab.json').write_text(json.dumps(rows,indent=2),encoding='utf-8')


if __name__=='__main__':main()
