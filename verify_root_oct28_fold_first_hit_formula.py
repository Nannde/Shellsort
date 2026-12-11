"""Exact first-hit formula audit independent of the capacity searchers."""
from pathlib import Path
import json


def action(e,word):
    result=0
    for q in word:
        d=(e+(q-1)//2)//q;result+=abs(d)
        e=(-1 if d%2 else 1)*(e-q*d)
    return result


def first_hit(word,K):
    if word==[1]:return K+1
    q=word[0];u=word[1:];r=(q-1)//2
    center=[action(e,u) for e in range(r+1)]
    H=max(center);z=max(e for e,value in enumerate(center) if value==H)
    if K<H:return first_hit(u,K)
    return (K-H+1)*q-z


def main():
    checks=0
    for mask in range(1<<9):
        word=[q for q in range(19,1,-2) if mask>>((q-3)//2)&1]+[1]
        for K in range(0,10):
            b=first_hit(word,K)
            assert action(b,word)==K+1
            assert all(action(e,word)<=K for e in range(b))
            checks+=1
    # A real oversize gap improves the same suffix while no single smaller
    # legal prepended gap can achieve that cap with that suffix unchanged.
    M=8;u=[5,1];q=13
    candidates=[u]+[[p]+u for p in range(u[0]+2,M+1,2)]
    assert min(max(action(e,w) for e in range(M+1)) for w in candidates)==4
    assert max(action(e,[q]+u) for e in range(M+1))==3
    nonconvex=[first_hit([11,3,1],K) for K in range(6)]
    assert nonconvex==[1,2,5,6,17,28]
    from verify_root_oct28_fold_prefix_search import literal,attainer
    actual_checks=0
    for w,expected in [([5,1],21),([13,5,1],21),([7,5,1],26),([9,3,1],18)]:
        A=[action(e,w) for e in range(9)]
        fees=[sum(A[1:j+1])+(8-j)*A[j] for j in range(1,9)]
        assert max(fees)==expected
        for j in range(1,9):
            assert literal(attainer(8,j),w)==fees[j-1];actual_checks+=1
    result=dict(status='PASS',word_budget_checks=checks,
                oversize_counter=dict(M=M,suffix=u,prepend=q,cap=3,
                                      smaller_one_step_best=4),
                nonconvex_spectrum=nonconvex,literal_histories=actual_checks,
                scope='exact first-hit identity; no global capacity bound')
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result))


if __name__=='__main__':main()
