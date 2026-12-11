"""Actual insertion audit of atom fragmentation and record lower bounds."""
import json,math,random
from pathlib import Path
from verify_agent_multigeneration_lane_router_61 import tracepass


def atom(h):return list(range(1,2*h,2))+list(range(0,2*h,2))


def emit(blocks):
    out=[]
    for h in blocks:
        start=len(out)
        out.extend(start+v for v in atom(h)) if h else out.append(start)
    return out


def fragments(h,q):
    if h<q:return [h]
    a,eta=divmod(h,q);out=[]
    for _ in range(a):
        if eta:out.append(eta)
        out.append(0)
        if q-eta-1:out.append(q-eta-1)
        out.append(0)
    if eta:out.append(eta)
    return out


def modelpass(blocks,q):
    out=[];w=0
    for h in blocks:
        if h==0 or h<q:out.append(h);continue
        a=h//q;w+=q*a*(a+1)//2;out.extend(fragments(h,q))
    return out,w


def inv(blocks):return sum(h*(h+1)//2 for h in blocks)

def phi(blocks):return sum(2*h*math.log(2*h) for h in blocks if h)


def effective_records(word,H):
    barrier=H+1;out=[barrier]
    for q in word:
        if q<barrier:out.append(q);barrier=q
    return out


def execute(blocks,word):
    x=emit(blocks);cost=0;barrier=max(blocks)+1;initialphi=phi(blocks)
    for q in word:
        old=x[:];oldinv=inv(blocks);oldphi=phi(blocks)
        out,w=modelpass(blocks,q);x,z=tracepass(x,q)
        assert x==emit(out) and z['w']==w
        assert max(out,default=0)<q
        if q>=barrier:assert x==old and w==0
        if q<barrier:barrier=q
        assert oldphi-phi(out)<=4*math.log(5)*w+1e-9
        assert oldinv>=inv(out)
        cost+=w;blocks=out
    if 1 in word:
        assert x==list(range(len(x))) and not any(blocks)
        assert initialphi<=4*math.log(5)*cost+1e-8
    return cost


def main():
    transitions=events=words=bounded=dyadic=0;rng=random.Random(61187)
    for h in range(1,41):
        x=atom(h)
        for q in range(1,h+3):
            y,z=tracepass(x,q);blocks=fragments(h,q)
            assert y==emit(blocks)
            if q>h:assert z['w']==0 and y==x;continue
            a,eta=divmod(h,q);w=q*a*(a+1)//2
            assert z['w']==w and z['rho']==2*(h-q)+1
            positions={rank:i for i,rank in enumerate(y)}
            for s in range(h):
                k,r=divmod(s,q)
                assert positions[2*s+1]==2*k*q+r+q*int(r>=eta)
                assert positions[2*s]==2*k*q+r+eta
            delta=h*(h+1)//2-inv(blocks)
            assert delta<=(2*(h-q)+1)*w
            slack=(a-1)*((2*a+1)*q*q+2*q*eta+q)+2*eta*(eta+1)
            assert slack>=0
            assert phi([h])-phi(blocks)<=4*math.log(5)*w+1e-9
            transitions+=1;events+=w
    for H in range(2,25):
        # Arbitrary reordered complete words on one source plus padding.
        for _ in range(3):
            blocks=[H]+[0]*3;n=len(emit(blocks))
            word=list(range(1,n));rng.shuffle(word)
            cost=execute(blocks,word);rec=effective_records(word,H)
            b=max(a-c for a,c in zip(rec,rec[1:]))
            assert 2*(2*b-1)*cost>=H*(H+1)
            words+=1
        # Heterogeneous actual direct sums, with ordered interval ranks.
        blocks=[H,0,max(1,H//2),0,H-1,0];n=len(emit(blocks))
        word=list(range(1,n));rng.shuffle(word);execute(blocks,word);words+=1
        for requested_b in range(1,6):
            barrier=H+1;records=[]
            while barrier>1:
                barrier-=rng.randint(1,min(requested_b,barrier-1));records.append(barrier)
            word=list(range(H+1,2*H+3));rng.shuffle(word)
            for q in records:
                word.append(q)
                word.extend(rng.randint(q,2*H+2) for _ in range(rng.randrange(3)))
            cost=execute([H,0,0,0],word);rec=effective_records(word,H)
            b=max(a-c for a,c in zip(rec,rec[1:]))
            assert b<=requested_b and 2*(2*b-1)*cost>=H*(H+1)
            bounded+=1
        # The general cheap halving schedule on this same source.
        blocks=[H];word=[];rounds=0;predicted=0
        while any(blocks):
            q=(max(blocks)+1)//2;word.append(q)
            blocks,w=modelpass(blocks,q);predicted+=w;rounds+=1
            assert w<=1.5*H
        cost=execute([H],word)
        assert cost==predicted<=1.5*H*math.ceil(math.log2(H+1))
        assert rounds<=math.ceil(math.log2(H+1))
    for k in range(1,8):
        H=(1<<k)-1;word=[1<<j for j in range(k-1,-1,-1)]
        assert execute([H],word)==k*(1<<(k-1));dyadic+=1
    result=dict(single_atom_active_transitions=transitions,single_atom_successful_events=events,
                arbitrary_word_inputs=words,bounded_record_words=bounded,
                exact_dyadic_sources=dyadic,all_checks_passed=True)
    Path('scratch-agent-atom-record-fragmentation-audit-61.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(result))

if __name__=='__main__':main()
