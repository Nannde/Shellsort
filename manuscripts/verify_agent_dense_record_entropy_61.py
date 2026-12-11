"""Finite implementation audit of vanishing-mesh entropy payment."""
import json,math
from pathlib import Path
from verify_agent_atom_record_fragmentation_61 import atom,fragments,emit,modelpass,phi
from verify_agent_multigeneration_lane_router_61 import tracepass


def coefficient(T,eps):
    term=0 if eps==0 else eps*math.log(1/eps)
    return 2*(1+eps)*(2*term+2*eps+(1+math.log(2*T))/T)


def smooth(limit):
    out=set();two=1
    while two<limit:
        v=two
        while v<limit:out.add(v);v*=3
        two*=2
    return sorted(out)


def main():
    local=pratt_words=events=prefixes=nettargets=0
    for h in range(2,41):
        for q in range((h+1)//2,h+1):
            eta=h-q
            for eps in (.1,.2,.3):
                if eta>eps*q+1e-12:continue
                assert h<2*q
                x=atom(h);y,z=tracepass(x,q)
                out=fragments(h,q)
                assert y==emit(out) and z['w']==q
                drop=phi([h])-phi(out)
                assert drop<=coefficient(q,eps)*q+1e-9
                local+=1
    for H in (16,24,32,48,64,96,128):
        G=smooth(2*H);word=list(reversed(G));x=atom(H);blocks=[H];total=0
        for q in word:
            blocks,w=modelpass(blocks,q);x,z=tracepass(x,q)
            assert x==emit(blocks) and z['w']==w
            total+=w;events+=w
        assert x==list(range(2*H));pratt_words+=1
        effective=list(reversed([g for g in G if g<=H]))
        for T in (8,12,16,24,32,48,64):
            if T>H:continue
            large=[g for g in effective if g>=T]
            if not large:continue
            seq=[H+1]+large
            eps=max(p/q-1 for p,q in zip(seq,seq[1:]))
            if eps>1/math.e:continue
            c=coefficient(T,eps);blocks=[H];cost=0;initial=phi(blocks)
            for q in large:
                out,w=modelpass(blocks,q)
                assert phi(blocks)-phi(out)<=c*w+1e-9
                cost+=w;blocks=out
            PT=min(large)
            assert phi(blocks)<=2*H*math.log(2*PT)+1e-9
            assert c*cost>=initial-phi(blocks)-1e-8
            assert c*cost>=2*H*(math.log(2*H)-math.log(2*PT))-1e-8
            prefixes+=1
    alpha=math.log(3)/math.log(2)
    for B in (31,63,127,255):
        points=sorted(((b*alpha)%1,b) for b in range(B+1))
        circle=max([points[i+1][0]-points[i][0] for i in range(B)]+[1+points[0][0]-points[-1][0]])
        for j in range(37):
            t=B*alpha+1+j/11
            b=min(range(B+1),key=lambda b:(t-b*alpha)%1)
            a=math.floor(t-b*alpha)
            assert a>=0 and 0<=t-(a+b*alpha)<=circle+1e-10
            nettargets+=1
    result=dict(local_small_mesh_entropy_transitions=local,actual_descending_pratt_words=pratt_words,
                actual_pratt_successful_events=events,record_prefix_potential_checks=prefixes,
                finite_rotation_net_targets=nettargets,all_checks_passed=True)
    Path('scratch-agent-dense-record-entropy-audit-61.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(result))

if __name__=='__main__':main()
