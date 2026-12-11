"""Exact supplemental kernel check on the frozen alternating-half source."""
import json
from fractions import Fraction
from pathlib import Path
from verify_agent_rank_normalized_large_birth_61 import source,score,sort_and_moves


def main():
    rows=[]
    for m in range(2,9):
        n=1<<m;a,b=source(n)
        actual,moves=sort_and_moves(a,n//2)
        assert actual==b and moves==n//4
        kernel=lambda x,y:Fraction(x-y,(1<<(x^y).bit_length())**2)
        old,new=score(a,kernel),score(b,kernel)
        birth=Fraction(n*(3*m-7),96)-Fraction(1,12*n)
        assert new-old==birth
        rows.append(dict(n=n,moves=moves,old=str(old),new=str(new),birth=str(birth)))
    out=dict(all_checks_passed=True,scope='All-input only; frozen alternating-half source reused unchanged.',rows=rows)
    Path('scratch-agent-span-LCA-square-large-birth-audit-61.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))


if __name__=='__main__':main()
