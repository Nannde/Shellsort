"""Fresh exact PE2/PE3 checker on actual insertion histories."""
import itertools
import json
from random import Random


def held(x, g):
    return all(x[i] < x[i+g] for i in range(max(0,len(x)-g)))


def invg(x, g):
    return sum(x[i] > x[j] for i in range(len(x))
               for j in range(i+g,len(x),g))


def rawpass(x, g, base=None):
    w = c = interior = 0
    events = []
    for i in range(g,len(x)):
        z = i
        while z >= g:
            c += 1
            if x[z-g] < x[z]:
                break
            left, right = z-g, z
            if base is not None:
                interior += sum(x[right] < x[k] < x[left]
                                for k in range(left+base,right,base))
            events.append((left,x[left],x[right]))
            x[left], x[right] = x[right], x[left]
            z -= g
            w += 1
    return w,c,max(0,len(x)-g),events,interior


def helper(x, g, k, stats):
    z = g*k
    assert k % 2 == 1 and held(x,2*g) and held(x,2*z) and held(x,3*z)
    before = x[:]
    starts = [(i,x[i],x[i+z]) for i in range(max(0,len(x)-z)) if x[i]>x[i+z]]
    crossing = sum(0<j-i<z and (j-i)%(2*g)==0 and bj<ai
                   for i,ai,bi in starts for j,aj,bj in starts if i<j)
    fee = rawpass(x,z,g)
    assert fee[3] == starts
    assert fee[4] == crossing
    assert invg(before,g)-invg(x,g) == fee[0]+2*crossing
    assert 2*crossing <= (k-1)*fee[0]
    assert held(x,2*g)
    stats['matching_helpers'] += 1
    stats['successes'] += fee[0]
    stats['crossing_pairs'] += crossing
    stats['g_runner_inversions_removed'] += fee[0]+2*crossing
    return fee[0]+2*crossing


def main():
    stats = dict(exhaustive_states=0,matching_helpers=0,successes=0,
                 crossing_pairs=0,g_runner_inversions_removed=0,
                 exact_direct_macros=0,macro_direct_moves=0)
    for n in range(2,9):
        for source in itertools.permutations(range(n)):
            for g in range(1,4):
                for k in (1,3,5):
                    z=g*k
                    if z>=n or not all(held(source,d) for d in (2*g,2*z,3*z)):
                        continue
                    stats['exhaustive_states'] += 1
                    helper(list(source),g,k,stats)
    rng=Random(2710273)
    for n in (17,32,49,64,97):
        for g in (1,2,3,5,7):
            for depth in (1,2,3,4):
                for _ in range(8):
                    x=list(range(n));rng.shuffle(x)
                    rawpass(x,2*g)
                    rawpass(x,3**depth*g)
                    assert held(x,2*g) and held(x,3**depth*g)
                    direct=x[:]
                    directfee=rawpass(direct,g)
                    total=0
                    for b in range(depth-1,-1,-1):
                        total += helper(x,g,3**b,stats)
                    assert x==direct and total==directfee[0]
                    stats['exact_direct_macros'] += 1
                    stats['macro_direct_moves'] += directfee[0]
    out=dict(stats=stats,status='all checks passed')
    with open('scratch-agent-oct27b-global-direct-pair-expansion-audit.json','w',encoding='utf8') as f:
        json.dump(out,f,indent=2)
    print(json.dumps(out,indent=2))


if __name__=='__main__':
    main()
