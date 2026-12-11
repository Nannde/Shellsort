"""Check the strict-prefix binary-valuation basis and its Apéry bounds."""
import json
from diagnose_agent_shared_birth_green_61 import gaps


def basis(h):
    a=h.bit_length();q=1<<a;coins=[]
    for v in range(a):
        c=1<<v
        while c<=h:c*=3
        coins.append(c)
    return q,coins


def closure(limit,coins):
    S=bytearray(limit);S[0]=1
    for c in coins:
        for u in range(c,limit):
            if S[u-c]:S[u]=1
    return S


def main():
    for h in range(1,129):
        B=3*h+1;q,coins=basis(h);M=sum(coins)
        prefix=[c for c in gaps(B,'pratt')if c>h]
        assert q in prefix and all(c in prefix for c in coins)
        assert all(h<c<=3*h and (c&-c)==(1<<v)for v,c in enumerate(coins))
        representatives=[0]
        for c in coins:representatives+= [s+c for s in representatives]
        assert len(representatives)==q
        assert len({s%q for s in representatives})==q
        assert sum(representatives)*2==q*M
        conductor_bound=M-q+1
        S=closure(M+q+1,[q]+coins)
        assert all(S[u]for u in range(conductor_bound,len(S)))
        genus=sum(not S[u]for u in range(conductor_bound))
        assert 2*genus<=conductor_bound
        P=closure(M+q+1,prefix)
        assert all(P[u]for u in range(conductor_bound,len(P)))
        assert sum(not P[u]for u in range(conductor_bound))*2<=conductor_bound
    print(json.dumps(dict(targets_checked=128,all_basis_and_apery_bounds_passed=True)))


if __name__=='__main__':main()
