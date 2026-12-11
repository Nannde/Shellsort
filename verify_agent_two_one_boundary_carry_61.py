"""Verify an explicit all-k compatible carry family, without input search."""
import json
from diagnose_agent_rolling_birthcuts_61 import insertion


def check(k):
    order=[0,2*k]
    order+=list(range(2*k-2,0,-2))
    for i in range(k-1):order +=[2*i+1,2*k+2*i+2]
    order +=[2*k+2*i+1 for i in range(k-1)]
    order +=[2*k-1,4*k-1]
    assert sorted(order)==list(range(4*k))
    x=[0]*(4*k)
    for rank,pos in enumerate(order):x[pos]=rank
    assert all(x[r]<x[r+2*k]for r in range(2*k))
    assert all(x[r]<x[r+2*k+1]for r in range(2*k-1))
    L_A=sum(x[r]<x[s]for r in range(2*k)for s in range(r+2,2*k,2))
    L_B=sum(x[r+2*k]<x[s+2*k]for r in range(2*k)for s in range(r+2,2*k,2))
    C=sum(x[2*k+r]<x[s]for r in range(2*k)for s in range(r%2,2*k,2)if r!=s)
    y=x[:]
    assert insertion(y,2*k+1)==insertion(y,2*k)==0
    R=insertion(y,2);S=insertion(y,1)
    assert y==list(range(4*k))
    assert R==2*k*(k-1)-L_A-L_B+C
    assert S==(3*k*k-k)//2 and C==2*(k-1)
    assert L_A==(k-1)+k*(k-1)//2 and L_B==k*(k-1)
    assert S+C==(3*k*k+k)//2+k-2
    assert R+S<=(7*k*k-3*k)//2
    return dict(k=k,R=R,S=S,C=C,L_A=L_A,L_B=L_B,
                stronger_upper_excess=k-2)


def main():
    rows=[check(k)for k in range(2,33)]
    print(json.dumps(dict(explicit_families_checked=len(rows),
                         all_checks_passed=True,first_strict_counter=rows[1])))


if __name__=='__main__':main()
