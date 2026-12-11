"""Independent pass/energy/collision checks and explicit repairs for 486--487.

Does not import frozen verifiers or write their audits.
"""
from itertools import permutations, product
from math import gcd
from pathlib import Path
import json
import random
from scratch_root_temporal_block_transport import certificate


def inventory(a, d, f):
    return sum(f(a[j], a[i]) for i in range(len(a))
               for j in range(i+1, len(a)) if (j-i) % d == 0 and a[i] > a[j])


def sample(a, lag, f):
    return sum(f(a[i+lag], a[i]) for i in range(max(0, len(a)-lag))
               if a[i] > a[i+lag])


def transport(a, q, g, f):
    d = gcd(q, g); Q = q//d; G = g//d
    return sum(min(G-1, (lag*G+Q-1)//Q-1)*sample(a, lag*g, f)
               for lag in range(1, (len(a)-1)//g+1))


def run(a, word):
    """Literal insertion; independently compute footrule from endpoints."""
    a = tuple(a); states = [a]; W = []; C = []; E = []
    for q in word:
        old = a; a = list(a); w = c = 0
        for i in range(q, len(a)):
            key = a[i]; j = i
            while j >= q:
                c += 1
                if a[j-q] < key:
                    break
                a[j] = a[j-q]; j -= q; w += 1
            a[j] = key
        a = tuple(a)
        pos0 = {v:i for i,v in enumerate(old)}
        pos1 = {v:i for i,v in enumerate(a)}
        numer = sum(abs(pos0[v]-pos1[v]) for v in old)
        assert numer % q == 0
        e = numer//q
        assert w <= e <= 2*w
        states.append(a); W.append(w); C.append(c); E.append(e)
    return states, W, C, E


def kernel_fee_and_V(a, g, d, f):
    """Actual adjacent-in-chain swaps; V uses explicit intermediate sites."""
    a = list(a); W = V = 0
    assert g % d == 0
    for i in range(g, len(a)):
        j = i
        while j >= g and a[j-g] > a[j]:
            lo_site = j-g; hi_site = j
            A, B = a[lo_site], a[hi_site]
            W += f(B, A)
            for k in range(lo_site+1, hi_site):
                if (k-lo_site) % d:
                    continue
                c = a[k]
                left = (f(B, c) if c > B else 0) - (f(A, c) if c > A else 0)
                right = (f(c, A) if c < A else 0) - (f(c, B) if c < B else 0)
                assert left >= 0 and right >= 0
                V += left+right
            a[lo_site], a[hi_site] = a[hi_site], a[lo_site]
            j -= g
    return tuple(a), W, V


def block_compress(x, lengths):
    blocks = []; y = []; off = 0
    for n in lengths:
        block = x[off:off+n]
        rank = {v:i for i,v in enumerate(sorted(block))}
        local = tuple(off+rank[v] for v in block)
        blocks.append(local); y.extend(local); off += n
    assert off == len(x)
    return tuple(y), blocks


def cross_inversions(x, lengths):
    labels = [b for b,n in enumerate(lengths) for _ in range(n)]
    return sum(x[i] > x[j] for i in range(len(x)) for j in range(i+1,len(x))
               if labels[i] != labels[j])


def collision(x, word, r, counts):
    y = tuple(r+1 if v == r else r if v == r+1 else v for v in x)
    sx, wx, cx, ex = run(x, word); sy, wy, cy, ey = run(y, word)
    meeting = None
    for t, q in enumerate(word):
        a = sx[t].index(r); b = sx[t].index(r+1)
        if (a-b) % q == 0:
            meeting = t
            s = 1 if a < b else -1
            u, v = sorted((a, b))
            c = sx[t+1].index(r)
            assert sx[t+1].index(r+1) == c+q
            eta = int(u <= c and c+q <= v)
            chi = int(any(sx[t][i] < r for i in range(u % q, v, q)))
            for j in range(len(word)):
                assert wy[j]-wx[j] == (s if j == t else 0)
                assert cy[j]-cx[j] == (s*chi if j == t else 0)
                assert ey[j]-ex[j] == (2*s*eta if j == t else 0)
            assert sx[t+1:] == sy[t+1:]
            counts['meeting'] += 1
            counts['nonzero_energy_curl'] += eta
            break
    if meeting is None:
        assert wx == wy and cx == cy and ex == ey
        counts['nonmeeting'] += 1
    counts['adjacent_label_histories'] += 1


def stitching(x, word, lengths, counts):
    y, blocks = block_compress(x, lengths)
    sx, wx, cx, ex = run(x, word)
    sy, wy, cy, ey = run(y, word)
    locals_ = [run(block, word) for block in blocks]
    localW = [sum(b[1][j] for b in locals_) for j in range(len(word))]
    localE = [sum(b[3][j] for b in locals_) for j in range(len(word))]
    assert wy == localW and ey == localE
    L = cross_inversions(x, lengths)
    assert sum(abs(a-b) for a,b in zip(wx, wy)) <= L
    assert sum(abs(a-b) for a,b in zip(cx, cy)) <= L
    assert sum(abs(a-b) for a,b in zip(ex, ey)) <= 2*L
    off = 0
    for j,q in enumerate(word):
        correction = 0; off = 0
        for b,n in enumerate(lengths):
            local = locals_[b][0][j]
            for i,v in enumerate(local):
                if off+(i % q) >= q and all(v < local[k] for k in range(i % q, i, q)):
                    correction += 1
            off += n
        assert cy[j] == sum(b[2][j] for b in locals_)+correction
    counts['arbitrary_input_block_histories'] += 1


def atom_checks(x, word, lengths, counts):
    y,blocks = block_compress(x,lengths)
    states = run(y,word)[0]
    fs = [lambda lo,hi:1, lambda lo,hi:hi-lo,
          lambda lo,hi:int(lo<=len(x)//2-1 and hi>=len(x)//2)]
    for t,state in enumerate(states):
        off=0; current=[]
        for n in lengths:
            current.append(state[off:off+n]);off+=n
        # Direct external atom stock increments, including signed cases.
        if t<len(word):
            nxt=states[t+1]
            off=0; nextblocks=[]
            for n in lengths:
                nextblocks.append(nxt[off:off+n]);off+=n
            for d in range(1,5):
                for f in fs:
                    flux=inventory(nxt,d,f)-inventory(state,d,f)
                    assert flux==sum(inventory(bb,d,f)-inventory(aa,d,f)
                                     for aa,bb in zip(current,nextblocks))
                    counts['direct_signed_atom_flux_checks']+=1
        for q in range(1,5):
            held=all(state[i]<state[i+q] for i in range(max(0,len(state)-q)))
            for g in range(1,5):
                d=gcd(q,g)
                for f in fs:
                    out,W,V=kernel_fee_and_V(state,g,d,f)
                    local=[kernel_fee_and_V(b,g,d,f) for b in current]
                    T=transport(state,q,g,f)
                    R=inventory(state,d,f)-W-T
                    assert W==sum(z[1] for z in local)
                    assert V==sum(z[2] for z in local)
                    assert R==sum(inventory(b,d,f)-z[1]-transport(b,q,g,f)
                                  for b,z in zip(current,local))
                    assert inventory(state,d,f)-inventory(out,d,f)==W+V
                    if held:
                        assert R>=0
                        assert V+inventory(out,d,f)==T+R
                        counts['held_q_nonnegative_R_checks']+=1
                    elif R<0:
                        counts['raw_negative_R_checks']+=1
                    counts['direct_W_V_R_checks']+=1


def main():
    rng=random.Random(488)
    counts=dict(adjacent_label_histories=0, meeting=0, nonmeeting=0,
                nonzero_energy_curl=0, arbitrary_input_block_histories=0,
                direct_signed_atom_flux_checks=0, direct_W_V_R_checks=0,
                held_q_nonnegative_R_checks=0,raw_negative_R_checks=0)
    for n in range(2,6):
        words=list(product(range(1,n+2),repeat=2))+[(n-1,2,1,1),(1,n+2,1)]
        for x in permutations(range(n)):
            for word in words:
                for r in range(n-1):collision(x,word,r,counts)
                lengths=(n//2,n-n//2)
                stitching(x,word,lengths,counts)
    for _ in range(1200):
        n=rng.randrange(2,21); x=list(range(n));rng.shuffle(x);x=tuple(x)
        word=tuple(rng.randrange(1,n+4) for _ in range(rng.randrange(0,20)))
        collision(x,word,rng.randrange(n-1),counts)
        cuts=sorted(set([0,n]+[rng.randrange(1,n) for _ in range(4)]))
        lengths=tuple(b-a for a,b in zip(cuts,cuts[1:]))
        stitching(x,word,lengths,counts)
        if counts['direct_W_V_R_checks']<90000:
            atom_checks(x,word,lengths,counts)
    # Literal registered-formula counterexample before correction.
    x=(1,0,2,3,4);word=(1,);lengths=(2,3)
    assert run(x,word)[2]==[4]
    counts['pre488_boundary_formula_counterexample']=1
    # R>=0 is false without q-order: q=1,g=2, ordinary 4-input.
    z=(1,3,0,2);f=lambda lo,hi:1
    out,W,V=kernel_fee_and_V(z,2,1,f)
    assert inventory(z,1,f)-W-transport(z,1,2,f)==-1
    counts['missing_held_q_counterexample']=1
    # Explicit minimal rank-edit paths, independently checked by literal runs.
    for _ in range(400):
        n=rng.randrange(2,12);x=list(range(n));rng.shuffle(x)
        cuts=sorted({0,n,*[rng.randrange(1,n) for _ in range(3)]})
        lengths=tuple(b-a for a,b in zip(cuts,cuts[1:]))
        word=tuple(rng.randrange(1,n+2) for _ in range(rng.randrange(12)))
        cert=certificate(x,word,lengths)
        assert cert['status']=='EXACT'
        for key,col in [('W',1),('C',2),('E',3)]:
            aa=run(x,word)[col];bb=run(cert['compressed'],word)[col]
            assert aa==cert['initial_profile'][key] and bb==cert['compressed_profile'][key]
            assert [b-a for a,b in zip(aa,bb)]==cert['event_delta'][key]
        assert cert['cross']==cross_inversions(x,lengths)
    counts['explicit_shortest_rank_path_certificates']=400
    assert certificate((1,0),(1,),(1,1),max_rank_edits=0)['status']=='UNKNOWN'
    counts['resource_UNKNOWN_boundaries']=1
    # Shared finite-hole budget counts each cross-block pair only once.
    for _ in range(800):
        n=rng.randrange(2,30);raw=list(range(n));rng.shuffle(raw)
        old=tuple(rng.randrange(2,n+2) for _ in range(rng.randrange(1,6)))
        x=run(raw,old)[0][-1]
        reachable=[False]*n;reachable[0]=True
        for h in range(1,n):reachable[h]=any(g<=h and reachable[h-g] for g in old)
        cuts=sorted({0,n,*[rng.randrange(1,n) for _ in range(5)]})
        lengths=tuple(b-a for a,b in zip(cuts,cuts[1:]))
        capacity=sum((n-h)-sum(max(l-h,0) for l in lengths)
                     for h in range(1,n) if not reachable[h])
        assert cross_inversions(x,lengths)<=capacity
    counts['finite_shared_hole_capacities']=800
    result=dict(status='passed',counts=counts,lean_verified=False)
    Path('scratch-root-temporal-block-transport-audit.json').write_text(
        json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    print(json.dumps(result,ensure_ascii=False))


if __name__=='__main__':main()
