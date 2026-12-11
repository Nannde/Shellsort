"""Finite exhaustive closure checks for a proposed six-mode coupling.

This is evidence, NOT an all-n proof. A chosen next gap may vary per
pair in these closure tests, which is stronger than sampling words.
"""
import json
from scratch_root_oct27_sparse_conditioned_oracle import SparseOracle


def check(n):
    o=SparseOracle(n)
    ev=sum(1<<i for i in range(0,n,2));full=(1<<n)-1
    def im(S,g):return sum(p[(S&m).bit_count()] for m,p in o.table(g)[0])
    maps={g:{S:im(S,g) for S in o.states} for g in range(1,n)}
    projection=maps[2] if n>2 else {S:im(S,2) for S in o.states}
    def mode(A,B):
        assert projection[B]==B and A.bit_count()==B.bit_count()
        pa=projection[A]
        if pa==B:
            diff=A^pa
            return (0,int(bool(diff&ev)),int(bool(diff&(full^ev))))
        assert pa==A
        z=(A&ev).bit_count()-(B&ev).bit_count()
        assert abs(z)==1
        return (z,0,0)
    pairs={(S,projection[S]) for S in o.states}
    # Include ALL ordered pairs of sorted masks with one unit count offset,
    # not just those reached in a sampled trajectory.
    sorted_by_size={}
    for S in o.states:
        if projection[S]==S:sorted_by_size.setdefault(S.bit_count(),[]).append(S)
    for group in sorted_by_size.values():
        for A in group:
            for B in group:
                if abs((A&ev).bit_count()-(B&ev).bit_count())==1:pairs.add((A,B))
    transitions=0;modes=set()
    for A,B in pairs:
        modes.add(mode(A,B))
        for g in range(1,n):
            X,Y=maps[g][A],maps[g][B]
            mode(X,Y)
            assert (X,Y) in pairs
            assert (X^Y).bit_count()<=(A^B).bit_count()
            transitions+=1
    return dict(n=n,pairs=len(pairs),transitions=transitions,modes=sorted(modes))


if __name__=='__main__':
    results=[]
    for n in range(3,65):results.append(check(n))
    out=dict(results=results,scope='all allowed coupling pairs/all next gaps at finite N<=64; all-N closure UNPROVED')
    with open('scratch-root-oct27-binary-coupling-modes-lab.json','w',encoding='utf-8') as f:json.dump(out,f,indent=2)
    print(json.dumps(dict(sizes=len(results),pairs=sum(r['pairs'] for r in results),
                         transitions=sum(r['transitions'] for r in results),last=results[-1])))
