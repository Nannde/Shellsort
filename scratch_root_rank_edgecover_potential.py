"""Exact rank edge-cover envelope of the registered assignment potential.

Required vertices are tau=1,...,M-1 on BOTH rank copies; boundary tau=M
is available as a free endpoint, with no coverage demand. The analytic
cover changes state by state, while the actual gap word stays fixed.
"""
from fractions import Fraction as F
from scratch_root_rank_assignment_potential import hungarian,potential as assignment_potential
from scratch_root_positive_rank_residue_kernel import rank_crossings
from scratch_root_ordinary_divisor_energy_bridge import pass_literal


def exact_edgecover(cost,required=None):
    M=len(cost)
    if not M or any(len(row)!=M for row in cost):raise ValueError('square costs required')
    if any(not isinstance(c,int) or c<0 for row in cost for c in row):raise ValueError('nonnegative integer costs required')
    if required is None:required=tuple(range(M-1))
    else:required=tuple(required)
    if len(set(required))!=len(required) or any(i<0 or i>=M for i in required):raise ValueError('valid required indices needed')
    if not required:return dict(value=0,edges=(),baseline=0,saving=0)
    rowmin={i:min(cost[i]) for i in required}
    colmin={j:min(cost[i][j] for i in range(M)) for j in required}
    profit=[[max(0,rowmin[i]+colmin[j]-cost[i][j]) for j in required] for i in required]
    matching=hungarian([[-z for z in row] for row in profit])
    edges=set();matched_left=set();matched_right=set()
    for a,b in enumerate(matching['assignment']):
        if profit[a][b]>0:
            i=required[a];j=required[b];edges.add((i,j));matched_left.add(i);matched_right.add(j)
    for i in required:
        if i not in matched_left:edges.add((i,min(range(M),key=lambda j:cost[i][j])))
    for j in required:
        if j not in matched_right:edges.add((min(range(M),key=lambda i:cost[i][j]),j))
    assert all(any(a==i for a,b in edges) for i in required)
    assert all(any(b==j for a,b in edges) for j in required)
    baseline=sum(rowmin.values())+sum(colmin.values());saving=-matching['value']
    value=sum(cost[i][j] for i,j in edges)
    assert value==baseline-saving
    return dict(value=value,edges=tuple(sorted(edges)),baseline=baseline,saving=saving,
                matching=matching,required=required)


def potential(x,alpha=1,max_period=128):
    old=assignment_potential(x,alpha,max_period)
    if old['status']!='EXACT':return old
    M=old['period'];cover=exact_edgecover(old['integer_cost'])
    value=F(cover['value'],M*M)
    assert 0<=value<=old['value']<=old['old_average_potential']
    # The rank kernel has the stronger interval-balance property proved in
    # the closed-form note: diagonal labels certify the cover minimum too.
    C=old['integer_cost']
    assert all(2*C[i][j]>=C[i][i]+C[j][j] for i in range(M) for j in range(M))
    assert value==old['value']==F(sum(C[i][i] for i in range(M)),M*M)
    return dict(status='EXACT',value=value,assignment_value=old['value'],
                old_average_value=old['old_average_potential'],kernel=old['kernel'],
                cover=cover,period=M,alpha=alpha)


def actual_history(x,word,alpha=1,max_period=128):
    current=tuple(x);start=potential(current,alpha,max_period)
    if start['status']!='EXACT':return start
    old=start;M=old['period'];paid=0;rows=[]
    for g in word:
        I=rank_crossings(current,g);out,W,C,B=pass_literal(current,g)
        new=potential(out,alpha,max_period);D=min(M,g&-g)
        previous_cover_price=sum((new['kernel'][i][j] for i,j in old['cover']['edges']),F(0))/M
        fee=2*g*D**alpha*sum(I)
        assert new['value']<=previous_cover_price
        assert old['value']-previous_cover_price>=fee
        assert fee>=2*g*D**alpha*W
        paid+=fee;assert paid<=start['value']-new['value']
        rows.append(dict(g=g,W=W,C=C,scans=B,potential_before=old['value'],
                         potential_after=new['value'],weighted_rankspan=fee,
                         free_cover_reoptimization=previous_cover_price-new['value']))
        current=out;old=new
    return dict(status='EXACT',output=current,initial=start['value'],final=old['value'],
                weighted_rankspan=paid,rows=rows)
