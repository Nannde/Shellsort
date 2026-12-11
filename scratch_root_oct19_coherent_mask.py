"""Exact comparison-poset certificate for one proposed success transcript.

No numeric-input enumeration and no old verifier output. Acyclicity is a
sufficiency test as well as a necessity test: any topological order supplies
one ordinary input realizing exactly the proposed mask.
"""
from scratch_root_gray_prefix_acyclic_probe import gates, triple_pattern


def certificate(n, word, active_indices):
    active_indices = set(active_indices)
    assert all(0 <= t < len(word) for t in active_indices)
    tokens = list(range(n))
    graph = [dict() for _ in range(n)]
    for t,(i,j) in enumerate(word):
        a,b = tokens[i],tokens[j]
        if t in active_indices:
            graph[b][a] = (t,i,j,True)
            tokens[i],tokens[j] = b,a
        else:
            graph[a][b] = (t,i,j,False)
    color = [0]*n
    path = []

    def visit(u):
        color[u] = 1
        path.append(u)
        for v in graph[u]:
            if color[v] == 1:
                cycle = path[path.index(v):]+[v]
                return dict(status='infeasible',cycle=cycle,
                            comparisons=[graph[a][b]
                                         for a,b in zip(cycle,cycle[1:])])
            if color[v] == 0:
                found = visit(v)
                if found:
                    return found
        path.pop()
        color[u] = 2
        order.append(u)
        return None

    order = []
    for u in range(n):
        if not color[u]:
            found = visit(u)
            if found:
                return found
    order.reverse()
    source = [None]*n
    for rank,u in enumerate(order):
        source[u] = rank
    x = source[:]
    replay = set()
    for t,(i,j) in enumerate(word):
        if x[i] > x[j]:
            replay.add(t)
            x[i],x[j] = x[j],x[i]
    assert replay == active_indices
    return dict(status='realized',source=source, moves=len(active_indices))


if __name__ == '__main__':
    for m in (2,4,8,16,32):
        word = gates(m)
        chosen = triple_pattern(list(range(m)),list(range(m,2*m)),word)
        answer = certificate(2*m,word,
                             [t for t,e in enumerate(word) if e in chosen])
        print(dict(m=m,chosen=len(chosen),**answer),flush=True)
