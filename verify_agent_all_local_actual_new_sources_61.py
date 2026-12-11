"""Actual saved-word source audit; no maximum-to-asymptotic extrapolation."""

import heapq
import json
import random
import subprocess
from pathlib import Path


def refinement(colors):
    sizes = [colors.count(c) for c in range(max(colors)+1)]
    starts = [sum(sizes[:c]) for c in range(len(sizes))]
    out=[]
    for c in colors:
        out.append(starts[c]); starts[c]+=1
    return out


def reverse_priority_extension(n, gaps, beta):
    prefix = [q for q in gaps if q>=beta]
    indegree=[sum(q<=p for q in prefix) for p in range(n)]
    available=[-p for p in range(n) if not indegree[p]]
    heapq.heapify(available)
    out=[-1]*n
    for rank in range(n):
        p=-heapq.heappop(available)
        out[p]=rank
        for q in prefix:
            if p+q<n:
                indegree[p+q]-=1
                if not indegree[p+q]:heapq.heappush(available,-p-q)
    assert all(out[p]<out[p+q] for q in prefix for p in range(n-q))
    return out


def positive_semigroup_mask(n, gaps, beta, u):
    reachable=[False]*n;reachable[0]=True
    for q in gaps:
        if q<beta:continue
        for p in range(q,n):
            if reachable[p-q]:reachable[p]=True
    colors=[int(any(p>=a and reachable[p-a] for a in range(u))) for p in range(n)]
    x=refinement(colors)
    assert all(x[p]<x[p+q] for q in gaps if q>=beta for p in range(n-q))
    return x


def main():
    artifact=json.loads(Path('scratch-agent-all-local-drift-obstruction-audit-61.json').read_text())
    gaps=artifact['concrete_word'];n=max(gaps)+1
    sources={}
    for beta in (512,384,256,192,128,64,32,16,8,4,2):
        sources[f'topo_beta_{beta}']=reverse_priority_extension(n,gaps,beta)
    for beta in (512,384,256,128):
        for u in (1,2,4,8):
            sources[f'positive_mask_beta_{beta}_u_{u}']=positive_semigroup_mask(n,gaps,beta,u)
    for b in (2,4,8,16,32,64,128,256):
        h=n//b
        sources[f'cyclic_transpose_b_{b}']=[b*(p%h)+(p//h+1)%b for p in range(n)]
        for d in (b,2*b,4*b):
            if d>n:continue
            for rotation in (0,1,b//2):
                colors=[((p%d)//(d//b)+rotation)%b for p in range(n)]
                sources[f'multicolor_b_{b}_d_{d}_rot_{rotation}']=refinement(colors)
    for a in (3,5,7,11,17,31,63,127,255,511,513,769,1021):
        for offset in (0,n//2):
            sources[f'rational_multiplier_{a}_off_{offset}']=[(a*p+offset)%n for p in range(n)]
    rng=random.Random(61215)
    for j in range(8):
        sources[f'random_{j}']=rng.sample(range(n),n)
    payload=f'{n} {len(gaps)} {len(sources)}\n'+' '.join(map(str,gaps))+'\n'
    payload+='\n'.join(name+' '+' '.join(map(str,x)) for name,x in sources.items())+'\n'
    exe=Path('scratch_agent_all_local_actual_source_runner_61.exe').resolve()
    output=subprocess.run([str(exe)],input=payload,text=True,capture_output=True,check=True).stdout
    rows=[]
    for line in output.splitlines():
        parts=line.split();name=parts[0];values=list(map(int,parts[1:]));m=len(gaps)
        assert len(values)==2+3*m
        rows.append(dict(source=name,moves=values[0],root_crossings=values[1],
                         per_pass_moves=values[2:2+m],per_pass_crossings=values[2+m:2+2*m],
                         per_pass_root_reserve=values[2+2*m:]))
    summary=dict(N=n,word_length=len(gaps),actual_source_cases=len(rows),
                 all_actual_runs_passed=True)
    Path('scratch-agent-all-local-new-source-orbits-61.json').write_text(
        json.dumps(dict(summary,word=gaps,actual_sources=rows),indent=2))
    print(json.dumps(summary))
    print(json.dumps([dict(source=r['source'],moves=r['moves'],root_crossings=r['root_crossings'])
                      for r in sorted(rows,key=lambda r:r['moves'],reverse=True)[:20]],indent=2))


if __name__=='__main__':main()
