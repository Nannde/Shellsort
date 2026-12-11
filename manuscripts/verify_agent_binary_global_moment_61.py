"""Exhaustively check exact global-moment payment for binary gap passes."""
import itertools
import json
from pathlib import Path
from verify_agent_keyspan_monotonicity_61 import gap_sort,potential


def main():
    count=0
    for n in range(1,13):
        for a in itertools.product((0,1),repeat=n):
            z=sum(not x for x in a)
            assert potential(a,1)==sum(i for i,x in enumerate(a) if not x)-z*(z-1)//2
            for g in range(1,n+1):
                b=gap_sort(a,g)
                assert potential(a,1)-potential(b,1)==g*potential(a,g)
                count+=1
    audit=dict(all_checks_passed=True,exhaustive_binary_passes=count,
        exact_identity='I_1(input)-I_1(output)=g I_g(input)',
        scope='Binary only; companion weighted-word theorem relies on the existing certified joint spectral selection.')
    Path('scratch-agent-binary-global-moment-audit-61.json').write_text(json.dumps(audit,indent=2)+'\n')
    print(json.dumps(audit,indent=2))


if __name__=='__main__': main()
