"""Finite universal and actual-source cost audits of the saved killer word."""
import json
import heapq
from pathlib import Path
from verify_agent_budget_guarded_extraction_61 import sortpass, budget


def semigroup_bounds(N, Q):
    reachable = [False]*N
    reachable[0] = True
    rows = []
    for q in Q:
        holes = [t for t in range(q,N,q) if not reachable[t]]
        rows.append(dict(gap=q,chain_holes=len(holes),upper=sum(N-t for t in holes)))
        for t in range(q,N):
            if reachable[t-q]:
                reachable[t] = True
    return rows


def periodic(N, d):
    return [N//2+(i//d)*(d//2)+i%d if i%d<d//2
            else (i//d)*(d//2)+i%d-d//2 for i in range(N)]


def reverse_three_realization(N,Q,q):
    arcs = {(i,i+h) for h in Q if h>q for i in range(N-h)}
    arcs.update(((2*q,q),(q,0)))
    outgoing = [[] for _ in range(N)]
    degree = [0]*N
    for i,j in arcs:
        outgoing[i].append(j)
        degree[j] += 1
    ready = [i for i in range(N) if degree[i] == 0]
    heapq.heapify(ready)
    order = []
    while ready:
        i = heapq.heappop(ready)
        order.append(i)
        for j in outgoing[i]:
            degree[j] -= 1
            if degree[j] == 0:
                heapq.heappush(ready,j)
    assert len(order) == N
    x = [0]*N
    for rank,i in enumerate(order):
        x[i] = rank
    assert x[0]>x[q]>x[2*q]
    return x


def main():
    artifact = json.loads(Path('scratch-agent-all-local-drift-obstruction-audit-61.json').read_text(encoding='utf-8'))
    Q = artifact['concrete_word']
    N = max(Q)+1
    bounds = semigroup_bounds(N,Q)
    B = budget(N,Q)
    U = sum(row['upper'] for row in bounds)
    inputs = dict(identity=list(range(N)), reverse=list(reversed(range(N))),
                  half_rotation=list(range(N//2,N))+list(range(N//2)),
                  closed_atom=list(range(1,N,2))+list(range(0,N,2)))
    A = N.bit_length()-1
    inputs['rank_bitreversal'] = [int(f'{i:0{A}b}'[::-1],2) for i in range(N)]
    for t in range(1,A):
        inputs[f'periodic_mesh_{1<<t}'] = periodic(N,1<<t)
    rows = []
    for name,x in inputs.items():
        moves = comparisons = roots = 0
        for row in bounds:
            x,c,w,r = sortpass(x,row['gap'])
            assert w <= row['upper']
            moves += w
            comparisons += c
            roots += r
        assert x == list(range(N))
        assert comparisons == B+moves-roots <= B+U
        rows.append(dict(source=name,moves=moves,comparisons=comparisons,boundary_insertions=roots))
    q = 511
    assert 2*q not in Q and next(row for row in bounds if row['gap']==q)['chain_holes']==2
    x = reverse_three_realization(N,Q,q)
    for h in Q:
        if h <= q:
            break
        y,_,w,_ = sortpass(x,h)
        assert y == x and w == 0
    before = x[:]
    for end in (q,2*q):
        j = end
        moves = 0
        while j >= q and x[j-q]>x[j]:
            x[j-q],x[j] = x[j],x[j-q]
            j -= q
            moves += 1
        assert moves == end//q
    # The first two insertions of that actual q-chain are one and two swaps.
    assert before[0]>before[q]>before[2*q]
    completed,_,target_moves,_ = sortpass(before,q)
    assert all(completed[i] == x[i] for i in (0,q,2*q)) and target_moves >= 3
    summary = dict(N=N,word_length=len(Q),mandatory_budget=B,
                   universal_semigroup_move_upper=U,
                   universal_key_comparison_upper=B+U,
                   maximum_input_chain_holes=max(row['chain_holes'] for row in bounds),
                   actual_source_inputs=len(rows),
                   prefix_inert_two_exchange_insertion=True,
                   multi_exchange_witness_target_moves=target_moves,
                   all_checks_passed=True)
    result = dict(summary,actual_sources=rows,per_pass_bounds=bounds)
    Path('scratch-agent-all-local-candidate-cost-audit-61.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(summary))
    print(json.dumps(rows))


if __name__ == '__main__':
    main()
