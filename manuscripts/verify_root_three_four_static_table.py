"""Direct audit of the written fifteen-state potential, without count-map imports."""
from itertools import product
from pathlib import Path
import hashlib,json

H={(0,0,0):6,(1,0,0):6,(0,1,0):4,(0,0,1):5,(2,0,0):5,(1,1,0):6,(1,0,1):4,(0,1,1):4,(2,1,0):4,(2,0,1):4,(1,2,0):5,(0,1,2):0,(2,2,0):4,(3,0,1):0,(2,3,0):0}
def ok(a):return a[1]<=a[0]+1 and a[2]<=a[1]+1 and a[0]<=a[2]+2
def norm(a):return tuple(v-min(a) for v in a)
def action(a,r):return sum(max(0,a[t]-a[r]-(t<r)) for t in range(3) if t!=r)
def array(colors):
    n=len(colors);a=[0]*3;x=[None]*n
    for rank,r in enumerate(colors):x[r+3*a[r]]=rank;a[r]+=1
    assert None not in x;return x

def inv_sort(x):
    y=x.copy();w=0
    for i in range(1,len(y)):
        v=y[i];j=i
        while j>0 and y[j-1]>v:y[j]=y[j-1];j-=1;w+=1
        y[j]=v
    assert y==list(range(len(y)));return w

def main():
    states={a for a in product(range(4),repeat=3) if min(a)==0 and ok(a)}
    assert states==set(H);edges=0
    for a in states:
        for r in range(3):
            b=list(a);b[r]+=1
            if not ok(b):continue
            nxt=norm(b);assert nxt in states
            assert 3*action(a,r)<=4+H[nxt]-H[a];edges+=1
    assert edges==30
    for r in range(3):assert H[norm(tuple(int(i<r) for i in range(3)))]==6
    for t in list(range(1,101))+[200,500,1000]:
        colors=[2]+[1,2,0]*t+[0,1];x=array(colors)
        assert all(x[i]<x[i+4] for i in range(len(x)-4))
        assert inv_sort(x)==4*t+2
    names=['scratch-root-residue-congestion-potential.md','verify_root_three_four_static_table.py']
    out=dict(all_checks_passed=True,admissible_states=15,edge_inequalities=edges,actual_periodic_attainers=103,largest_actual_length=3003,hashes={n:hashlib.sha256(Path(n).read_bytes()).hexdigest() for n in names})
    Path('scratch-root-three-four-static-table-audit.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8');print(json.dumps(out))
if __name__=='__main__':main()
