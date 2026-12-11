"""Finite audit of the known fundamental-gap representation and matching Bellman bridge."""
from functools import lru_cache
from pathlib import Path
import hashlib
import json
from verify_agent_matching_word_dp_61 import closure, admissible


def fundamental(mask,n):
    return [q for q in range(1,n) if admissible(mask,q,n)]


def divisor_mask(values):
    mask=0
    for v in values:
        for d in range(1,v+1):
            if v%d==0:mask|=1<<(d-1)
    return mask


def reachable(n):
    seen={0};stack=[0]
    transitions=0
    while stack:
        mask=stack.pop();fg=fundamental(mask,n)
        assert divisor_mask(fg)==((1<<(n-1))-1)^mask
        for q in fg:
            actual=closure(mask,q,n)
            one_shift=(mask|(1<<(q-1))|(mask<<q))&((1<<(n-1))-1)
            assert actual==one_shift
            assert actual!=mask and actual&mask==mask
            transitions+=1
            if actual not in seen:seen.add(actual);stack.append(actual)
    return seen,transitions


def main():
    states=transitions=inclusions=0;rows=[]
    for n in range(2,21):
        seen,t=reachable(n);states+=len(seen);transitions+=t
        @lru_cache(None)
        def value(mask):
            if mask&1:return 0
            return min(n-q+value(closure(mask,q,n)) for q in fundamental(mask,n))
        initial=value(0)
        for mask in seen:
            for q in fundamental(mask,n):
                after=closure(mask,q,n)
                assert 0<=value(mask)-value(after)<=n-q
        if n<=11:
            for a in seen:
                for b in seen:
                    if a&b==a:
                        assert value(b)<=value(a);inclusions+=1
        rows.append(dict(n=n,matching_initial_value=initial,
                         completed_states=len(seen),valid_transitions=t))
    n=7;before=closure(0,4,n);after=closure(before,6,n)
    assert fundamental(before,n)==[5,6] and fundamental(after,n)==[2,3,5]
    summary=dict(all_checks_passed=True,completed_states=states,
                 valid_transitions=transitions,monotone_inclusions=inclusions,
                 fundamental_birth_counterexample=dict(n=7,before=[5,6],after=[2,3,5]))
    Path('scratch-fundamental-gap-bellman-bridge-root-audit.json').write_text(
        json.dumps(dict(summary=summary,rows=rows),indent=2),encoding='utf-8')
    print(json.dumps(summary))


if __name__=='__main__':main()
