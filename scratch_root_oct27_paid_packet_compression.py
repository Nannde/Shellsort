"""Paid removal of deterministic packet gates, retaining every actual fee.

Conditional comparators strictly reduce the reachable binary image.
Fixed inverted gates become charged wire permutations, not free omissions.
"""
import json
import math
from itertools import permutations
from pathlib import Path
from random import Random
from scratch_root_oct27_mixed_packet_router import compile_packets, kernel
from scratch_root_oct27_packet_rankpath_dp import optimize


def compress(d, program):
    reachable = set(range(1 << d))
    wire_map = list(range(d))
    emitted = []
    fw = fc = ordered = 0
    losses = []
    for step, (left, right, chi) in enumerate(program):
        inverted = any(not (mask >> left & 1) and mask >> right & 1
                       for mask in reachable)
        sorted_ = any(mask >> left & 1 and not (mask >> right & 1)
                      for mask in reachable)
        assert inverted or sorted_  # Distinct fine labels can be separated by a cut.
        if not inverted:
            ordered += 1
            continue
        before = len(reachable)
        reachable = {mask ^ ((1 << left) | (1 << right))
                     if not (mask >> left & 1) and mask >> right & 1 else mask
                     for mask in reachable}
        if not sorted_:
            assert len(reachable) == before
            fw += 1; fc += chi
            wire_map[left], wire_map[right] = wire_map[right], wire_map[left]
        else:
            loss = before-len(reachable)
            assert loss >= 1
            emitted.append((wire_map[left], wire_map[right], chi))
            losses.append(dict(original_gate=step, loss=loss, image_after=len(reachable)))
    assert len(emitted) <= (1 << d)-d-1
    assert sum(r['loss'] for r in losses) == (1 << d)-len(reachable)
    assert len(reachable) >= d+1
    return dict(program=emitted, final_wire_map=wire_map,
                forced_W=fw, forced_C=fc, ordered_gates=ordered,
                variable_gates=len(emitted), initial_image=1 << d,
                final_image=len(reachable), losses=losses)


def compressed_eval(comp, values):
    fees, out = kernel(comp['program'], values)
    return ((fees[0]+comp['forced_W'], fees[1]+comp['forced_C']),
            [out[j] for j in comp['final_wire_map']])


def poset_compress(d, program):
    """Polynomial conservative compiler; no truth tables or fine enumeration."""
    order = [[False]*d for _ in range(d)]
    wire_map = list(range(d))
    emitted = []
    fw = fc = ordered = 0
    gains = []
    for step, (u,v,chi) in enumerate(program):
        if order[u][v]:
            ordered += 1
            continue
        if order[v][u]:
            fw += 1; fc += chi
            wire_map[u], wire_map[v] = wire_map[v], wire_map[u]
            swap = list(range(d)); swap[u],swap[v] = swap[v],swap[u]
            order = [[order[swap[i]][swap[j]] for j in range(d)] for i in range(d)]
            continue
        before = sum(map(sum,order))
        old = order
        order = [row[:] for row in old]
        for x in range(d):
            order[u][x] = order[v][x] = order[x][u] = order[x][v] = False
        for x in range(d):
            if x in (u,v): continue
            order[x][u] = old[x][u] and old[x][v]
            order[x][v] = old[x][u] or old[x][v]
            order[u][x] = old[u][x] or old[v][x]
            order[v][x] = old[u][x] and old[v][x]
        order[u][v] = True
        for k in range(d):
            for i in range(d):
                if order[i][k]:
                    for j in range(d):
                        order[i][j] |= order[k][j]
        assert not any(order[i][i] for i in range(d))
        after = sum(map(sum,order))
        assert after > before
        emitted.append((wire_map[u],wire_map[v],chi))
        gains.append(dict(original_gate=step,gain=after-before,relations_after=after))
    assert len(emitted) <= d*(d-1)//2
    assert sum(g['gain'] for g in gains) == sum(map(sum,order))
    return dict(program=emitted,final_wire_map=wire_map,forced_W=fw,forced_C=fc,
                ordered_gates=ordered,variable_gates=len(emitted),
                final_relations=sum(map(sum,order)),gains=gains)


def check_moments(original, compressed, fw, fc):
    a = original['moment_sums']; b = compressed['moment_sums']
    n = original['count']
    assert compressed['count'] == n
    assert a == [b[0]+fw*n, b[1]+fc*n,
                 b[2]+2*fw*b[0]+fw*fw*n,
                 b[3]+fw*b[1]+fc*b[0]+fw*fc*n,
                 b[4]+2*fc*b[1]+fc*fc*n]


def main():
    rng = Random(271058)
    checks = programs = 0
    for d in range(2, 8):
        for _ in range(4):
            p = []
            for _ in range(20*d):
                a, b = rng.sample(range(d), 2)
                p.append((a,b,rng.randrange(2)))
            comp = compress(d,p)
            poset = poset_compress(d,p)
            for x in permutations(range(d)):
                assert compressed_eval(comp,x) == kernel(p,x)
                assert compressed_eval(poset,x) == kernel(p,x)
                checks += 1
            programs += 1
    rows = []
    for row in json.loads(Path('scratch-root-oct27-packet-rankpath-dp-audit.json').read_text(encoding='utf-8'))['rows']:
        from scratch_root_oct27_gray_residue_record_compiler import word
        q = word(row['n'], row['bits'])[0]
        full = compile_packets(row['coarse'], q)
        fw = fc = variable = original_length = image_loss = 0
        details = []
        maximum = sum(full['base'][:2])
        for color, sites in full['sites'].items():
            d = len(sites); p = full['programs'][color]
            comp = compress(d,p)
            poset = poset_compress(d,p)
            orig_dp = optimize(d,p,moments=True)
            small_dp = optimize(d,comp['program'],moments=True)
            assert orig_dp['maximum'] == comp['forced_W']+comp['forced_C']+small_dp['maximum']
            check_moments(orig_dp,small_dp,comp['forced_W'],comp['forced_C'])
            poset_dp = optimize(d,poset['program'],moments=True)
            assert orig_dp['maximum'] == poset['forced_W']+poset['forced_C']+poset_dp['maximum']
            check_moments(orig_dp,poset_dp,poset['forced_W'],poset['forced_C'])
            values = [row['input'][i] for i in sites]
            assert compressed_eval(comp,values) == kernel(p,values)
            assert compressed_eval(poset,values) == kernel(p,values)
            fw += comp['forced_W']; fc += comp['forced_C']
            variable += comp['variable_gates']; original_length += len(p)
            image_loss += sum(z['loss'] for z in comp['losses'])
            maximum += comp['forced_W']+comp['forced_C']+small_dp['maximum']
            details.append(dict(d=d,original_gates=len(p),forced_W=comp['forced_W'],
                                forced_C=comp['forced_C'],variable_gates=comp['variable_gates'],
                                final_image=comp['final_image'],losses=comp['losses'],
                                poset_variable_gates=poset['variable_gates'],
                                poset_forced_W=poset['forced_W'],poset_forced_C=poset['forced_C'],
                                poset_gains=poset['gains']))
        assert maximum == row['maximum_W_plus_C']
        result = dict(n=row['n'],bits=row['bits'],width=row['width'],
                      original_packet_gates=original_length,variable_gates=variable,
                      forced_W=fw,forced_C=fc,binary_image_loss=image_loss,
                      poset_variable_gates=sum(p['poset_variable_gates'] for p in details),
                      poset_forced_W=sum(p['poset_forced_W'] for p in details),
                      poset_forced_C=sum(p['poset_forced_C'] for p in details),
                      quadratic_gate_budget=sum(p['d']*(p['d']-1)//2 for p in details),
                      exact_conditional_max_W_plus_C=maximum,packets=details)
        rows.append(result)
        print(json.dumps({k:v for k,v in result.items() if k!='packets'}),flush=True)
    Path(__file__).with_name('scratch-root-oct27-paid-packet-compression-audit.json').write_text(
        json.dumps(dict(arbitrary_directed_programs=programs,permutation_replays=checks,
                        rows=rows,scope='All fees and endpoints preserved. Constant forced regeneration remains paid; finite tests do not supply a small global bound.'),indent=2),encoding='utf-8')
    print(json.dumps(dict(arbitrary_directed_programs=programs,permutation_replays=checks)),flush=True)


if __name__=='__main__':
    main()
