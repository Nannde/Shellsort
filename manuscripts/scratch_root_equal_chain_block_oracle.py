"""Bounded exact static inversion-energy maximum on equal h-chains.

No file writes on import or execution. Nonnegative integer weights only.
The theorem is in scratch-root-equal-chain-synchronous-block-rounding.md.
No sequential-word or exact comparison maximum is computed here.
"""

def optimize_equal_chain_energy(N,h,distance_weights,*,max_chains=18,
                                max_states=1<<18,max_additions=12000000,
                                max_matrix_terms=1000000):
    if type(N) is not int or type(h) is not int or not (1<=h<=N) or N%h:
        raise ValueError('Require positive integers h<=N and N divisible by h')
    if any(type(v) is not int or v<0 for v in
           (max_chains,max_states,max_additions,max_matrix_terms)):
        raise ValueError('Limits must be nonnegative integers')
    weights={}
    for d,v in distance_weights.items():
        if type(d) is not int or not 1<=d<N or type(v) is not int or v<0:
            raise ValueError('Distances must be legal and weights nonnegative integers')
        if v:weights[d]=v
    unknown=lambda reason:dict(status='UNKNOWN',reason=reason)
    if h>max_chains:return unknown('chain limit')
    states=1<<h
    if states>max_states:return unknown('state limit')
    operations=0 if h==1 else h*(h-1)*(1<<(h-2))
    if operations>max_additions:return unknown('exact matrix-addition limit')
    if h*len(weights)>max_matrix_terms:return unknown('matrix construction limit')
    L=N//h
    matrix=[[0]*h for _ in range(h)]
    for d,w in weights.items():
        c,s=divmod(d,h)
        if not s:continue
        for r in range(h):
            u=r+s;wrap=int(u>=h);u%=h
            count=max(0,L-c-wrap)
            matrix[r][u]+=count*w
    value=[0]*states;choice=[-1]*states
    for mask in range(1,states):
        candidates=mask;best=None;pick=-1
        while candidates:
            bit=candidates&-candidates;candidates-=bit;r=bit.bit_length()-1
            others=mask^bit;fee=0;scan=others
            while scan:
                sb=scan&-scan;scan-=sb;s=sb.bit_length()-1
                fee+=matrix[s][r]
            v=fee+value[others]
            if best is None or v>best:best=v;pick=r
        value[mask]=best;choice[mask]=pick
    order=[];mask=states-1
    while mask:
        r=choice[mask];order.append(r);mask^=1<<r
    return dict(status='exact',N=N,h=h,L=L,value=value[-1],
                lowestToHighestBlockOrder=order,subsetStates=states,
                matrixAdditions=operations,
                witnessFormula='x[k*h+r]=L*rankOfBlock(r)+k',
                scope='Static nonnegative distance-weighted inversion energy on ALL equal-chain h-sorted entries')
