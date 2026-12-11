"""Exact birth search for nonlinear dyadic two-endpoint log occupation."""
import itertools
import json
import math
from pathlib import Path
from verify_agent_keyspan_monotonicity_61 import gap_sort


def occupations(a,d):
    c={}
    for i,x in enumerate(a):
        for j in range(i+d,len(a),d):
            y=a[j]
            if x>y:
                width=1<<(x^y).bit_length()
                node=(width,y//width)
                c[node]=c.get(node,0)+1
    return c


def main():
    count=0
    first=None
    for n in range(2,9):
        for a in itertools.permutations(range(n)):
            for d in range(1,n):
                old=occupations(a,d)
                oldproduct=math.prod(1+x for x in old.values())
                for q in range(2,n):
                    b=gap_sort(a,q)
                    new=occupations(b,d)
                    newproduct=math.prod(1+x for x in new.values())
                    count+=1
                    if newproduct>oldproduct:
                        first=dict(n=n,d=d,q=q,input=a,output=b,
                            old_product=oldproduct,new_product=newproduct,
                            old_cells=[dict(width=k[0],index=k[1],count=v) for k,v in sorted(old.items())],
                            new_cells=[dict(width=k[0],index=k[1],count=v) for k,v in sorted(new.items())])
                        break
                if first:break
            if first:break
        if first:break
    out=dict(passes_checked=count,first_birth=first,
        potential='sum dyadic two-child cells log(1+inversion occupation); exact comparison via product',
        scope='All-input exact diagnostic, no retained-fine or full-prefix conclusion.')
    Path('scratch-agent-two-endpoint-log-occupation-audit-61.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))


if __name__=='__main__':main()
