"""Actual macroband audit of the 3F bit-reversal upper recurrence."""
import itertools,json,random
from pathlib import Path
from verify_agent_multigeneration_lane_router_61 import tracepass


def bitrev(H):
    if H==1:return [0]
    p=bitrev(H//2)
    return [2*d for d in p]+[2*d+1 for d in p]


def run(x,H,diags):
    x=list(x);w=0
    for d in diags:
        for i in range(H-d):
            j=H+i+d
            if x[i]>x[j]:x[i],x[j]=x[j],x[i];w+=1
    return x,w


def pack(entry,H):
    m=H//2;intervals=[]
    for a in range(m):
        for b in range(a,m):
            if entry[2*a]>entry[H+2*b+1]:intervals.append((a,b,'A'))
        for b in range(a+1,m):
            if entry[2*a+1]>entry[H+2*b]:intervals.append((a,b,'B'))
    for a,b,t in intervals:
        for c,d,s in intervals:
            assert t==s or max(a,c)>min(b,d)
    domains=[]
    for a,b,t in sorted(intervals):
        if domains and a<=domains[-1][1]:
            lo,hi,typ=domains[-1];assert typ==t;domains[-1]=(lo,max(hi,b),typ)
        else:domains.append((a,b,t))
    left=[];right=[];rankbase=0;packed_domains=[]
    for lo,hi,t in domains:
        if t=='A':
            valsL=[entry[2*a] for a in range(lo,hi+1)]
            valsR=[entry[H+2*b+1] for b in range(lo,hi+1)]
        else:
            valsL=[entry[2*a+1] for a in range(lo,hi)]
            valsR=[entry[H+2*b] for b in range(lo+1,hi+1)]
        assert valsL and len(valsL)==len(valsR)
        mapping={v:rankbase+i for i,v in enumerate(sorted(valsL+valsR))}
        packed_domains.append((len(left),len(valsL),t))
        left.extend(mapping[v] for v in valsL);right.extend(mapping[v] for v in valsR)
        rankbase+=2*len(valsL)
    assert len(left)<=m
    while len(left)<m:
        left.append(rankbase);right.append(rankbase+1);rankbase+=2
    fake=left+right
    assert sorted(fake)==list(range(2*m))
    return fake,domains


def audit_input(x,H):
    if H==1:
        _,w=run(x,H,[0]);assert w<=1;return w,0
    m=H//2;p=bitrev(m)
    entry,even=run(x,H,[2*d for d in p])
    for a in range(m):
        for b in range(a,m):
            assert entry[2*a]<entry[H+2*b]
            assert entry[2*a+1]<entry[H+2*b+1]
    original_even=0
    for r in range(2):
        local=[x[2*a+r] for a in range(m)]+[x[H+2*b+r] for b in range(m)]
        _,cost=run(local,m,p);original_even+=cost
    assert even==original_even
    _,odd=run(entry,H,[2*d+1 for d in p])
    fake,domains=pack(entry,H)
    _,packedcost=run(fake,m,p)
    assert odd==packedcost
    assert even<=2*(3**(m.bit_length()-1)) and odd<=3**(m.bit_length()-1)
    _,full=run(x,H,bitrev(H))
    assert full==even+odd<=3**(H.bit_length()-1)
    return full,len(domains)


def main():
    inputs=domains=actualpasschecks=padding=0;maxima={};rng=random.Random(61194)
    for H in (1,2,4):
        best=0
        for x in itertools.permutations(range(2*H)):
            cost,count=audit_input(x,H);best=max(best,cost);inputs+=1;domains+=count
        maxima[str(H)]=best
    for H in (8,16,32,64):
        for _ in range(80):
            x=list(range(2*H));rng.shuffle(x)
            _,count=audit_input(x,H);inputs+=1;domains+=count
        # Direct comparison network vs the actual complete insertion loops.
        x=list(range(2*H));rng.shuffle(x);y=x[:];cost=0
        for d in bitrev(H):
            y,z=tracepass(y,H+d);cost+=z['w'];actualpasschecks+=1
        assert (y,cost)==run(x,H,bitrev(H))
    for H in range(2,26):
        M=1<<(H-1).bit_length();order=[d for d in bitrev(M) if d<H]
        for _ in range(4):
            x=list(range(2*H));rng.shuffle(x)
            _,cost=run(x,H,order)
            left=x[:H];right=x[H:]
            for i in range(M-H):
                left.append(2*H+2*i);right.append(2*H+2*i+1)
            _,paddedcost=run(left+right,M,bitrev(M))
            assert cost==paddedcost<=3**(M.bit_length()-1);padding+=1
    result=dict(actual_input_recurrence_checks=inputs,pure_type_interval_domains=domains,
                actual_complete_insertion_pass_checks=actualpasschecks,nonpower_padding_checks=padding,
                exhaustive_small_worst_costs=maxima,all_checks_passed=True)
    Path('scratch-agent-macroband-bitreversal-upper-audit-61.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(result))

if __name__=='__main__':main()
