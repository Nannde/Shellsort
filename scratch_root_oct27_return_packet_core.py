"""Exact whole-word reduction of unit events to two-impulse return packets.

Preserves actual array histories, nonunit interventions, and compiler helpers.
Only writes this new research audit when run as a script.
"""
import json
from collections import Counter, defaultdict
from scratch_root_oct27_unit_reservoir_transport import passes, valuation
from verify_root_oct27_gray_wholeword_witnesses import gray


def annotations(n,B,dyadic_top=False):
    from scratch_root_oct27_gray_residue_record_compiler import bands
    if dyadic_top:
        band_list=[(H,C) for H,C,bi in bands(n,B.bit_length()-1,True)]
    else:
        band_list=[]
        C=1
        while C<n:C*=B
        while C>1:
            band_list.append((C//B,C))
            C//=B
    for H,C in band_list:
        for original in gray(C):
            if not H<=original<min(C,n):
                continue
            exceptional=original==3*(original & -original) and 3*original<C
            gs=[original]
            if exceptional:
                gs=[]
                h=original
                while h<C:
                    gs.append(h)
                    h*=3
                gs.reverse()
            for g in gs:
                if g<n:
                    yield (H,C,valuation(g),g),exceptional


def analyze(row):
    n, B = row['n'], row['B']
    dyadic_top=row.get('dyadic_top',False)
    a = row['input'][:]
    pos = [0]*n
    for i, x in enumerate(a):
        pos[x] = i
    block = None
    pending = {}
    counts = Counter()
    blocks = []
    events = []
    packets = []
    impulse_load = Counter()
    forced_load = Counter()
    all_first = all_forced = all_high = all_two = 0

    def finish():
        nonlocal all_first, all_forced, all_high, all_two
        if block is None:
            return
        U, M = counts['unit'], counts['nonunit']
        S, F, D, Q = (counts[x] for x in ('first','forced','two','high'))
        assert U == S+F+D+Q
        assert F <= 4*M
        assert Q <= S+F
        assert U <= 2*S+D+2*F <= 2*(n-1)+D+8*M
        blocks.append(dict(H=block[0], valuation=block[1], **counts))
        all_first += S
        all_forced += F
        all_high += Q
        all_two += D

    descriptions=passes(n,B) if not dyadic_top else (d for d,_ in annotations(n,B,True))
    for pid, (description, annotation) in enumerate(zip(descriptions,annotations(n,B,dyadic_top))):
        assert description==annotation[0]
        H,C,v,g=description
        exceptional=annotation[1]
        if block != (H,v):
            finish()
            block = H,v
            pending = {}
            counts = Counter()
        for i in range(g,n):
            j = i
            while j >= g and a[j-g] > a[j]:
                A, b = a[j-g], a[j]
                eid = len(events)
                events.append(dict(pair=b if A-b==1 else None, gap=g,
                                   span=A-b, block=block, pass_index=pid,
                                   exceptional=exceptional))
                if A-b == 1:
                    counts['unit'] += 1
                    if b not in pending:
                        counts['first'] += 1
                    else:
                        p = pending[b]
                        assert sum(events[e]['gap'] for e in p['impulses']) == p['gap']+g+p['forcing']
                        packet = dict(pair=b, old=p['event'], new=eid,
                                      impulses=p['impulses'][:], touches=p['touches'][:],
                                      block=block, forcing=p['forcing'])
                        packets.append(packet)
                        if p['touches']:
                            counts['forced'] += 1
                            forced_load[p['touches'][0]] += 1
                        else:
                            m = len(p['impulses'])
                            assert 2 <= m <= 2*B-2 and m%2 == 0
                            counts['two' if m==2 else 'high'] += 1
                            counts['pure_impulses'] += m
                            for e in p['impulses']:
                                impulse_load[e] += 1
                    pending[b] = dict(event=eid, gap=g, impulses=[], touches=[], forcing=0)
                    for k in (b-1,b+1):
                        if k in pending:
                            pending[k]['impulses'].append(eid)
                else:
                    counts['nonunit'] += 1
                    for k, delta in ((A-1,g),(A,-g),(b-1,-g),(b,g)):
                        if k in pending:
                            pending[k]['touches'].append(eid)
                            pending[k]['forcing'] += delta
                a[j-g],a[j] = b,A
                pos[b],pos[A] = j-g,j
                j -= g
    finish()
    assert a == list(range(n))
    assert all(x <= 2 for x in impulse_load.values())
    assert all(x <= 4 for x in forced_load.values())
    M = sum(e['span']>1 for e in events)
    U = len(events)-M
    T=0
    C=1
    while C<n:
        C*=B
        T+=1
    bbits = B.bit_length()-1
    K = bbits*T*(T+1)//2
    if dyadic_top:
        from scratch_root_oct27_gray_residue_record_compiler import bands
        K=sum(C.bit_length()-1 for H,C,bi in bands(n,bbits,True))
    assert len(blocks) <= K
    assert U <= 2*all_first+all_two+2*all_forced
    assert U <= 2*(n-1)*K+all_two+8*M
    clean_two=excluded_two=clean_high=0
    helper_load=Counter()
    high_blocks={}
    for e in events:
        H,v=e['block']
        if (1<<v)*2>=H:
            z=e['gap']>>v
            while z%3==0:z//=3
            assert z==1
            pid=e['pass_index']
            old=high_blocks.get((H,v))
            if old is not None and old[0]!=pid:
                assert old[1]>e['gap']
            high_blocks[(H,v)]=(pid,e['gap'])
    for packet in packets:
        if packet['touches']:
            continue
        ids=[packet['old'],*packet['impulses'],packet['new']]
        helpers=[e for e in ids if events[e]['exceptional']]
        m=len(packet['impulses'])
        H,v=packet['block']
        assert (1<<v)*2<H
        if helpers:
            if m==2:
                excluded_two+=1
                helper_load[helpers[0]]+=1
            continue
        f,h=events[packet['old']]['gap'],events[packet['new']]['gap']
        k=valuation(f^h)
        v=packet['block'][1]
        modulus=1<<k
        assert k>v
        assert all(events[e]['gap']%modulus==f%modulus for e in ids)
        assert (m-2)%(1<<(k-v))==0
        if m==2:
            clean_two+=1
            e1,e2=packet['impulses']
            q=1<<(k+1)
            assert events[e1]['gap']%q==f%q
            assert events[e2]['gap']%q==h%q
            assert len({events[e]['gap'] for e in ids})==4
            assert valuation(abs(f-events[e1]['gap']))>=k+1
            assert valuation(abs(f-events[e2]['gap']))==k
            H=packet['block'][0]
            held_step=max(H,1<<(v+1))
            # At the unique Gray split, r_pair=f-g1 is divisible by q.
            # If q>=held_step, both adjacent numeric ranks lie on one
            # genuinely sorted held_step chain and must be adjacent there.
            if q>=held_step:
                assert f-events[e1]['gap']==held_step
                assert q==held_step
            assert q<=H
            if q==H:
                assert f-events[e1]['gap']==H
                assert events[e2]['gap']-h==H
            residue=f%q
            assert 0<residue<q
            earlier_small_gap=H+residue
            assert events[e2]['gap']<earlier_small_gap+H
            assert f-events[e1]['gap']>-H
            assert h<4*H
            assert f<2*H
            assert events[e2]['gap']<2*H
            assert events[e1]['gap']<3*H and h<3*H
        else:
            clean_high+=1
            assert m>=2+(1<<(k-v))
    assert all(load<=4 for load in helper_load.values())
    assert clean_two+excluded_two==all_two
    assert excluded_two==0
    band_sizes={H for H,v in (e['block'] for e in events)}
    assert all_two<=n*sum(band_sizes)
    assert U<=2*(n-1)*K+n*sum(band_sizes)+8*M
    E=sum(e['span']==1 and e['exceptional'] for e in events)
    assert excluded_two<=4*E
    return dict(n=n,B=B,moves=len(events),unit=U,nonunit=M,
                first=all_first,forced_returns=all_forced,
                high_arity_returns=all_high,two_impulse_core=all_two,
                actual_blocks=len(blocks),uniform_block_bound=K,
                unit_refined_bound=2*all_first+all_two+2*all_forced,
                original_two_impulse_core=clean_two,
                exceptional_two_impulse_packets=excluded_two,
                exceptional_unit_events=E,
                original_high_arity_packets=clean_high,
                blocks=blocks), events, packets


if __name__=='__main__':
    with open('scratch-root-oct27-gray-wholeword-witnesses.jsonl',encoding='utf-8-sig') as f:
        rows=[json.loads(line) for line in f]
    with open('scratch-root-oct27-unforced-return-witness.json',encoding='utf-8') as f:
        rows.append(json.load(f)['witness'])
    results=[analyze(row)[0] for row in rows]
    with open('scratch-root-oct27-return-packet-core-audit.json','w',encoding='utf-8') as f:
        json.dump(dict(results=results, scope='exact shared incidence bounds; two-impulse core and nonunit remainder unpaid'),f,indent=2)
    print(json.dumps([{k:v for k,v in r.items() if k!='blocks'} for r in results if r['n']==256 or r is results[-1]]))
