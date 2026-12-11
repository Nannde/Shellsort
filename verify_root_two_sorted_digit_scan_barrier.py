"""Independently audit actual comparison/move max compatibility at a binary barrier."""
from itertools import permutations
from pathlib import Path
import hashlib,json

def run(x,word):
    y=list(x);w=c=0
    for q in word:
        for i in range(q,len(y)):
            v=y[i];j=i
            while j>=q:
                c+=1
                if y[j-q]<=v:break
                y[j]=y[j-q];j-=q;w+=1
            y[j]=v
    return tuple(y),w,c

def main():
    rows=[];runs=0;fibers=0
    for n,children in [(4,[(1,)]),(6,[(1,),(2,1)]),(8,[(1,),(2,1),(3,2,1)])]:
        m=n//2;odd=list(range(3,n,2))
        mergers=[tuple(reversed([q for i,q in enumerate(odd) if mask>>i&1]))+(1,) for mask in range(1<<len(odd))]
        for child in children:
            local=[run(x,child)[1:] for x in permutations(range(m))]
            localmax=tuple(max(v[i] for v in local) for i in (0,1))
            prefix=tuple(2*q for q in child)
            mass={};prefixmax=[0,0]
            for x in permutations(range(n)):
                y,w,c=run(x,prefix);runs+=1
                if y not in mass:mass[y]=[0,0]
                for i,v in enumerate((w,c)):
                    mass[y][i]=max(mass[y][i],v);prefixmax[i]=max(prefixmax[i],v)
            assert tuple(prefixmax)==tuple(2*v for v in localmax)
            assert all(v==prefixmax for v in mass.values())
            fibers+=len(mass)
            for merger in mergers:
                suffixmax=[0,0];compatiblemax=[0,0]
                for y,pmax in mass.items():
                    z,w,c=run(y,merger);runs+=1
                    assert z==tuple(range(n))
                    for i,v in enumerate((w,c)):
                        suffixmax[i]=max(suffixmax[i],v)
                        compatiblemax[i]=max(compatiblemax[i],pmax[i]+v)
                assert compatiblemax==[prefixmax[i]+suffixmax[i] for i in (0,1)]
                rows.append(dict(n=n,child=child,merger=merger,prefixmax=prefixmax,suffixmax=suffixmax,fullmax=compatiblemax))
    names=['scratch-root-two-sorted-digit-scan-lower.md','verify_root_two_sorted_digit_scan_barrier.py']
    out=dict(all_checks_passed=True,actual_runs=runs,constant_max_cost_output_fibers=fibers,compatible_word_pairs=len(rows),rows=rows,hashes={n:hashlib.sha256(Path(n).read_bytes()).hexdigest() for n in names})
    Path('scratch-root-two-sorted-digit-scan-barrier-audit.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({k:v for k,v in out.items() if k!='rows'}))
if __name__=='__main__':main()
