"""Exact matching scan optimization with ONLY the whole block endpoint fixed.

Uses the absorption identity T(S_h y)=T(y) on the current fixed-point image.
State merging retains the held semigroup, not a full prefix transformation.
The target table is exponential; resource limits return UNKNOWN, not a word.
"""
from heapq import heappush, heappop
import time


def add_gap(mask,h,n):
    for i in range(h,n):
        if mask>>(i-h)&1:mask|=1<<i
    return mask


def binary_pass(mask,h,n):
    out=mask
    for r in range(min(h,n)):
        sites=range(r,n,h)
        ones=sum(mask>>i&1 for i in sites)
        for i in sites:out&=~(1<<i)
        for i in list(sites)[len(sites)-ones:]:out|=1<<i
    return out


def _validate(n,word,S):
    if not isinstance(n,int) or n<1:raise ValueError('positive integer n required')
    word=tuple(word);S=frozenset(S)
    if any(not isinstance(h,int) or h<1 for h in word):raise ValueError('positive gaps required')
    if 0 not in S or any(not isinstance(s,int) or s<0 or s>=n for s in S):
        raise ValueError('S must include0 and store only distances below n')
    if any(a+b<n and a+b not in S for a in S for b in S):raise ValueError('S must be closed')
    start=sum(1<<s for s in S);goal=start
    for h in word:
        if h<n:goal=add_gap(goal,h,n)
    return word,start,goal


def _tables(n,word,deadline,max_binary_states):
    if n>max_binary_states.bit_length() or (1<<n)>max_binary_states:
        raise TimeoutError('binary_table_limit')
    tables={h:[] for h in range(1,n)}
    held=[];target=[]
    for x in range(1<<n):
        if time.monotonic()>deadline:raise TimeoutError('time_limit')
        held_mask=1
        for h in tables:
            y=binary_pass(x,h,n);tables[h].append(y)
            if y==x:held_mask|=1<<h
        held.append(held_mask)
    for x in range(1<<n):
        if time.monotonic()>deadline:raise TimeoutError('time_limit')
        y=x
        for h in word:
            if h<n:y=tables[h][y]
        target.append(y)
    return tables,held,target


def _eligible(n,state,goal,tables,held,target):
    image=[x for x in range(1<<n) if held[x]&state==state]
    result=[]
    for h in range(1,n):
        if state>>h&1 or not goal>>h&1:continue
        if any(p*h<n and not state>>(p*h)&1 for p in (2,3)):continue
        if all(target[tables[h][x]]==target[x] for x in image):result.append(h)
    return result


def solve_block(n,word,S=frozenset({0}),state_limit=200000,seconds=10,
                max_binary_states=65536):
    word,start,goal=_validate(n,word,S)
    if state_limit<0 or seconds<0 or max_binary_states<0:raise ValueError('nonnegative budgets required')
    if goal==start:
        return dict(status='OPTIMAL',word=[],scans=0,states=0,safety_checks=0)
    deadline=time.monotonic()+seconds
    states=checks=0
    try:
        tables,held,target=_tables(n,word,deadline,max_binary_states)
        dist={start:0};back={};queue=[(0,start)]
        while queue:
            if time.monotonic()>deadline:raise TimeoutError('time_limit')
            cost,state=heappop(queue)
            if cost!=dist[state]:continue
            states+=1
            if states>state_limit:raise TimeoutError('state_limit')
            if state==goal:
                path=[];cur=state
                while cur!=start:
                    prev,h=back[cur];path.append(h);cur=prev
                path.reverse()
                return dict(status='OPTIMAL',word=path,scans=cost,states=states,
                            safety_checks=checks,
                            scope='matching scan minimum; only final block endpoint fixed')
            image=[x for x in range(1<<n) if held[x]&state==state]
            for h in range(1,n):
                if state>>h&1 or not goal>>h&1:continue
                if any(p*h<n and not state>>(p*h)&1 for p in (2,3)):continue
                checks+=1
                if not all(target[tables[h][x]]==target[x] for x in image):continue
                nxt=add_gap(state,h,n);price=cost+n-h
                if price<dist.get(nxt,float('inf')):
                    dist[nxt]=price;back[nxt]=state,h;heappush(queue,(price,nxt))
        raise AssertionError('MR refinement guarantees a feasible path')
    except TimeoutError as exc:
        return dict(status='UNKNOWN',reason=str(exc),states=states,safety_checks=checks)


def compile_block_support(n,word,allowed,S=frozenset({0}),seconds=10,
                          max_binary_states=65536,largest_first=False):
    """Feasibility, not scan minimization; returns a real word or failed cut.

    Selection order cannot change the terminal closure. An INFEASIBLE result
    supplies all eligible missing gaps at that closure, disjoint from allowed.
    A budget failure is UNKNOWN and never an infeasibility certificate.
    """
    word,start,goal=_validate(n,word,S)
    allowed=frozenset(allowed)
    if any(not isinstance(h,int) or h<1 or h>=n for h in allowed):
        raise ValueError('allowed gaps must be integers in[1,n)')
    if seconds<0 or max_binary_states<0:raise ValueError('nonnegative budgets required')
    state=start;compiled=[]
    try:
        if state!=goal:
            deadline=time.monotonic()+seconds
            tables,held,target=_tables(n,word,deadline,max_binary_states)
            while state!=goal:
                if time.monotonic()>deadline:raise TimeoutError('time_limit')
                eligible=_eligible(n,state,goal,tables,held,target)
                ready=sorted(allowed.intersection(eligible),reverse=largest_first)
                if not ready:
                    assert eligible
                    return dict(status='INFEASIBLE',terminal_closure=[i for i in range(n) if state>>i&1],
                                missing_cut=eligible,partial_word=compiled,
                                scope='no universally matching exact endpoint word using allowed gaps')
                h=ready[0];compiled.append(h);state=add_gap(state,h,n)
        return dict(status='FEASIBLE',word=compiled,scans=sum(n-h for h in compiled),
                    terminal_closure=[i for i in range(n) if state>>i&1],
                    scope='feasible only; greedy order need not minimize scans')
    except TimeoutError as exc:
        return dict(status='UNKNOWN',reason=str(exc))
