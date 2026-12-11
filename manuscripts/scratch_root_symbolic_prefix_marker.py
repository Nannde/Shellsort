"""Exact SMT exploration of ONE actual marked trajectory, not an asymptotic bound.

No registered outputs. UNKNOWN is never treated as a proved upper.
"""
import argparse
import json
import time
import z3


def smooth_prefix(q):
    c=q*(q-1);gaps=set();p=1
    while p<c:
        g=p
        while g<c:
            if g>=q and g//q<g%q:gaps.add(g)
            g*=3
        p*=2
    return tuple(sorted(gaps,reverse=True))


def model_for(q,word,timeout):
    solver=z3.Solver();solver.set(timeout=timeout)
    a=[z3.Int('a0_'+str(r)) for r in range(q)]
    initial=tuple(a)
    for r in range(q):solver.add(a[r]>=0,a[r]<=q)
    solver.add(z3.Or([v==0 for v in a]))
    for r in range(1,q):solver.add(a[r]<=a[r-1]+1)
    solver.add(a[0]<=a[-1]+1) # marker at runner0: z0>=1
    rnow=z3.IntVal(0);events=[]
    for step,g in enumerate(word):
        # Verify the requested actual word's inherited parents on BOTH
        # adjacent rank ideals.  A caller cannot supply a nonmatching word
        # and silently use the left/right branch formula anyway.
        for parent in (2*g,3*g):
            for r in range(q):
                shift, dest = divmod(r+parent,q)
                solver.add(a[dest]<=a[r]+shift)
                solver.add(a[dest]+z3.If(rnow==dest,1,0)
                           <=a[r]+z3.If(rnow==r,1,0)+shift)
        t,s=divmod(g,q)
        e=[a[r]-a[(r-s)%q]-t-int(r<s) for r in range(q)]
        u=[z3.If(v>0,v,0) for v in e]
        left=z3.Or([z3.And(rnow==r,e[r]>=0) for r in range(q)])
        right=z3.Or([z3.And(rnow==r,e[(r+s)%q]>0) for r in range(q)])
        solver.add(z3.Not(z3.And(left,right)))
        nexta=[z3.Int('a'+str(step+1)+'_'+str(r)) for r in range(q)]
        for r in range(q):
            solver.add(nexta[r]==a[r]-u[r]+u[(r+s)%q])
            solver.add(nexta[r]>=0,nexta[r]<=q)
        nextr=z3.Int('r'+str(step+1))
        solver.add(nextr==(rnow-z3.If(left,s,0)+z3.If(right,s,0))%q)
        a=nexta;rnow=nextr;events.append(z3.If(left,1,0))
    return solver,initial,z3.Sum(events)


def replay(initial,word):
    from scratch_root_median_compression_marker import trace
    return trace(tuple(initial),word)[0]


def solve(q,timeout=10000):
    word=smooth_prefix(q);solver,initial,fee=model_for(q,word,timeout)
    lower=0;upper=len(word);witness=None;checks=[];start=time.monotonic()
    while lower<upper:
        target=(lower+upper+1)//2
        solver.push();solver.add(fee>=target);status=solver.check()
        checks.append([target,str(status)])
        if status==z3.sat:
            model=solver.model();aa=tuple(model.eval(v).as_long() for v in initial)
            exact=model.eval(fee).as_long()
            assert replay(aa,word)==exact
            lower=exact;witness=aa
        elif status==z3.unsat:upper=target-1
        else:
            solver.pop();break
        solver.pop()
    return dict(q=q,passes=len(word),exact=(lower==upper),
                lower=lower,upper=upper,witness=witness,checks=checks,
                elapsed=time.monotonic()-start,
                scope='one marker, entire shared binary history; finite only')


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('q',type=int,nargs='+')
    parser.add_argument('--timeout',type=int,default=10000)
    args=parser.parse_args()
    for q in args.q:print(json.dumps(solve(q,args.timeout)),flush=True)
