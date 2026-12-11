"""Independent conductor and dyadic-envelope audit of the coarse universal upper."""
import json,math
from pathlib import Path
from collections import Counter
st=Counter()
artifact=json.loads(Path('scratch-agent-all-local-drift-obstruction-audit-61.json').read_text(encoding='utf-8'))
phase={int(M):G for M,G in artifact['phase_sets'].items()}
for A in range(3,13):
    N=1<<A
    values=set(range(1,min(256,N)))
    for M,G in phase.items():
        if M<=N:
            values.update(G); values.update([M//2,3*M//4,M-1])
    Q=sorted(values,reverse=True)
    S=[False]*N; S[0]=True; earlier=set(); total=0; envelope=0
    for q in Q:
        holes=[z for z in range(q,N,q) if not S[z]]
        U=sum(N-z for z in holes); total+=U
        assert U<=N*N/q
        if q<N/4:
            H=1
            while H<=q+1: H*=2
            assert H<=4*q and H<=N//2
            assert H in earlier and H-1 in earlier
            conductor=(H-1)*(H-2)
            assert all(S[z] for z in range(conductor,N))
            assert all(z<conductor for z in holes)
            assert U<=N*((conductor-1)//q)<=16*N*q
            st['conductor_stages']+=1
        else:
            assert U<=4*N
            st['large_gap_stages']+=1
        M=1<<q.bit_length()
        band=min(2*N*N/M,16*N*M)
        if q>=N/4: band=2*N*N/M
        assert U<=band
        envelope+=band
        for z in range(q,N):
            if S[z-q]: S[z]=True
        earlier.add(q);st['capacity_stages']+=1
    assert total<=envelope
    st['word_runs']+=1
    st['maximum_N']=max(st['maximum_N'],N)
print(json.dumps(dict(st),sort_keys=True))
