"""Exhaustive actual dense-prefix check of the zero-far-birth lemma."""
import itertools
import json
from pathlib import Path
from verify_agent_budget_guarded_extraction_61 import sortpass


def pos(x):return [x.index(a) for a in range(len(x))]


def main():
    cases=passes=far_cuts=0
    for n in range(2,8):
        for initial in itertools.permutations(range(n)):
            for q in range(1,n):
                x=list(initial)
                for h in range(2*q+1,q,-1):x,_,_,_=sortpass(x,h);passes+=1
                assert all(x[i]<x[j] for i in range(n) for j in range(i+q+1,n))
                before=pos(x);assert max(abs(p-a) for a,p in enumerate(before))<=q
                y,_,w,_=sortpass(x,q);after=pos(y)
                assert max(abs(p-a) for a,p in enumerate(after))<=q
                actual_far=0
                for a,(u,v) in enumerate(zip(before,after)):
                    if v<u:actual_far+=sum(c<=a and a-c+1>q for c in range(v+1,u+1))
                    elif v>u:actual_far+=sum(c>a and c-a>q for c in range(u+1,v+1))
                assert actual_far==0;far_cuts+=actual_far;cases+=1
    result=dict(all_checks_passed=True,arbitrary_numerical_prefix_target_cases=cases,
                actual_completed_prefix_passes=passes,total_far_cut_births=far_cuts,
                scope='dense-prefix zero-far lemma; no arbitrary sparse-word traffic bound')
    Path('scratch-agent-dense-prefix-far-cleanup-audit-61.json').write_text(json.dumps(result,indent=2))
    print(json.dumps(result))


if __name__=='__main__':main()
