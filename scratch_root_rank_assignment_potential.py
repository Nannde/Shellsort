"""Exact state-dependent rank assignment potential; the gap WORD stays fixed.

Optimal assignment is recomputed in the analytic potential. No inference
from the small examples to a matching asymptotic bound is made.
"""
from fractions import Fraction as F
from scratch_root_positive_rank_residue_kernel import reserve,weighted_kernel,rank_crossings
from scratch_root_ordinary_divisor_energy_bridge import padded,pass_literal
from scratch_root_multiperiod_energy_transport import atom_energies


def hungarian(cost):
    """Exact integer square minimum assignment, primal+dual returned."""
    n=len(cost)
    if not n or any(len(row)!=n for row in cost):raise ValueError('nonempty square integer matrix required')
    if any(not isinstance(x,int) for row in cost for x in row):raise ValueError('integer costs required')
    u=[0]*(n+1);v=[0]*(n+1);p=[0]*(n+1);way=[0]*(n+1)
    for i in range(1,n+1):
        p[0]=i;j0=0;minv=[None]*(n+1);used=[False]*(n+1)
        while True:
            used[j0]=True;i0=p[j0];delta=None;j1=None
            for j in range(1,n+1):
                if used[j]:continue
                cur=cost[i0-1][j-1]-u[i0]-v[j]
                if minv[j] is None or cur<minv[j]:minv[j]=cur;way[j]=j0
                if delta is None or minv[j]<delta:delta=minv[j];j1=j
            for j in range(n+1):
                if used[j]:u[p[j]]+=delta;v[j]-=delta
                elif minv[j] is not None:minv[j]-=delta
            j0=j1
            if p[j0]==0:break
        while True:
            j1=way[j0];p[j0]=p[j1];j0=j1
            if j0==0:break
    assignment=[None]*n
    for j in range(1,n+1):assignment[p[j]-1]=j-1
    value=sum(cost[i][assignment[i]] for i in range(n))
    assert value==sum(u[1:])+sum(v[1:])
    assert all(u[i+1]+v[j+1]<=cost[i][j] for i in range(n) for j in range(n))
    assert all(u[i+1]+v[assignment[i]+1]==cost[i][assignment[i]] for i in range(n))
    return dict(value=value,assignment=tuple(assignment),dual_left=tuple(u[1:]),dual_right=tuple(v[1:]))


def potential(x,alpha=1,max_period=128):
    y=padded(x);M=len(y)
    if M>max_period:return dict(status='UNKNOWN',reason='exact rank-kernel work cap',value=None)
    if not isinstance(alpha,int) or alpha<1:raise ValueError('positive integer alpha required')
    kernels={d:reserve(y,d) for d in [1<<j for j in range(M.bit_length())]}
    P=weighted_kernel(kernels,alpha)
    scaled=[[M*a for a in row] for row in P]
    assert all(a.denominator==1 for row in scaled for a in row)
    costs=[[int(a) for a in row] for row in scaled]
    optimal=hungarian(costs);Phi=F(optimal['value'],M*M)
    atom=atom_energies(tuple(a-i for i,a in enumerate(y)))['atoms']
    old=sum((d**alpha*a for d,a in atom.items()),F(0))
    assert 0<=Phi<=old
    return dict(status='EXACT',value=Phi,old_average_potential=old,
                assignment=optimal['assignment'],dual_left=optimal['dual_left'],
                dual_right=optimal['dual_right'],integer_cost=costs,
                kernel=P,period=M,alpha=alpha)


def actual_history(x,word,alpha=1,max_period=128):
    current=tuple(x);start=potential(current,alpha,max_period)
    if start['status']!='EXACT':return start
    data=start;paid=0;rankpaid=0;rows=[];M=data['period']
    for g in word:
        I=rank_crossings(current,g);out,W,C,B=pass_literal(current,g)
        nxt=potential(out,alpha,max_period)
        D=min(M,g&-g);fee=2*g*D**alpha*W
        rankfee=2*g*D**alpha*sum(I)
        previous_plan_fee=sum((nxt['kernel'][i][data['assignment'][i]] for i in range(M)),F(0))/M
        assert nxt['value']<=previous_plan_fee
        assert data['value']-previous_plan_fee>=rankfee
        assert rankfee>=fee and data['value']-nxt['value']>=rankfee
        paid+=fee;rankpaid+=rankfee
        assert rankpaid<=start['value']-nxt['value']
        rows.append(dict(g=g,W=W,C=C,scans=B,rankpaid=rankfee,
                         potential_before=data['value'],potential_after=nxt['value'],
                         free_reoptimization_saving=previous_plan_fee-nxt['value']))
        current=out;data=nxt
    return dict(status='EXACT',output=current,initial=start['value'],final=data['value'],
                weighted_moves=paid,weighted_rank_span=rankpaid,rows=rows)
