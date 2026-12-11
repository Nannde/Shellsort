"""Actual external transport pays the forced packet ledger, with signed flux.

Independent relation-set implementation; full ordinary insertion is replayed.
"""
import json
from collections import Counter
from pathlib import Path
from random import Random
from scratch_root_oct27_coarse_pair_return_skeleton import literal


def update(rel, u, v, sites):
    if (u,v) in rel:
        return 'ordered', rel
    if (v,u) in rel:
        swap = lambda x: v if x == u else u if x == v else x
        return 'forced', {(swap(a),swap(b)) for a,b in rel}
    new = {(a,b) for a,b in rel if a not in (u,v) and b not in (u,v)}
    new.add((u,v))
    for x in sites:
        if x in (u,v): continue
        if (x,u) in rel and (x,v) in rel: new.add((x,u))
        if (x,u) in rel or (x,v) in rel: new.add((x,v))
        if (u,x) in rel or (v,x) in rel: new.add((u,x))
        if (u,x) in rel and (v,x) in rel: new.add((v,x))
    while True:
        closed = new | {(a,c) for a,b in new for bb,c in new if b == bb}
        if closed == new: break
        new = closed
    assert not any(a == b for a,b in new)
    assert len(new) > len(rel)
    return 'uncertain', new


def analyze(source, gaps, width):
    n = len(source)
    fine = list(source)
    coarse = [v//width for v in source]
    initial_coarse_inversions = sum(coarse[i] > coarse[j] for i in range(n) for j in range(i+1,n))
    colors = sorted(set(coarse))
    sites = {c:[i for i,z in enumerate(coarse) if z == c] for c in colors}
    rel = {c:set() for c in colors}
    ledgers = {c:Counter() for c in colors}
    wires = list(range(n)); pos = list(range(n))
    counts = Counter()
    def bank(c):
        return sum(pos[a] > pos[b] for a,b in rel[c])
    for g in gaps:
        counts['scans'] += max(0,n-g)
        for i in range(g,n):
            for right in range(i,g-1,-g):
                left = right-g
                u,v = wires[left],wires[right]
                a,b = coarse[left],coarse[right]
                if a > b:
                    middle = sum(b < coarse[k] < a for k in range(left+1,right))
                    tied = sum(coarse[k] in (a,b) for k in range(left+1,right))
                    before = {c:bank(c) for c in (a,b)}
                    wires[left],wires[right] = v,u
                    pos[u],pos[v] = right,left
                    coarse[left],coarse[right] = b,a
                    event_flux = 0
                    for c in (a,b):
                        delta = bank(c)-before[c]
                        event_flux += delta
                        ledgers[c]['signed_external_flux'] += delta
                        ledgers[c]['positive_external_flux'] += max(0,delta)
                        ledgers[c]['negative_external_flux'] += min(0,delta)
                    assert tied-event_flux >= 0
                    high_key,low_key=fine[left],fine[right]
                    actual_middle=sum(low_key < fine[k] < high_key for k in range(left+1,right))
                    assert actual_middle <= 2*middle+tied-event_flux
                    if 2*middle+tied-event_flux == 0:
                        counts['zero_rebate_coarse_events'] += 1
                        assert actual_middle == 0
                        counts['zero_rebate_nonunit_events'] += high_key-low_key > 1
                    counts['strict_middle'] += middle
                    counts['same_color_donors'] += tied
                    counts['unused_donor_rebate'] += tied-event_flux
                    counts['coarse_rebate'] += 2*middle+tied-event_flux
                    counts['coarse_inversion_drop'] += 1+2*middle+tied
                    counts['coarse_W'] += 1
                    counts['coarse_root'] += left < g
                elif a == b:
                    before = bank(a)
                    kind,new = update(rel[a],u,v,sites[a])
                    rel[a] = new
                    drop = before-bank(a)
                    if kind == 'ordered':
                        assert fine[left] < fine[right] and drop == 0
                    elif kind == 'forced':
                        assert fine[left] > fine[right] and drop >= 1
                        ledgers[a]['forced_W'] += 1
                        ledgers[a]['forced_C'] += left >= g
                        ledgers[a]['forced_rebate'] += drop-1
                    else:
                        assert drop >= 0
                        ledgers[a]['uncertain_gates'] += 1
                        ledgers[a]['uncertain_drop'] += drop
                        if fine[left] > fine[right]:
                            ledgers[a]['uncertain_W'] += 1
                            ledgers[a]['uncertain_C'] += left >= g
                if fine[left] > fine[right]:
                    fine[left],fine[right] = fine[right],fine[left]
                    counts['fine_W'] += 1
                    counts['fine_root'] += left < g
                assert [x//width for x in fine] == coarse
        # All certificate relations must be true in this literal fine history.
        for c in colors:
            assert all(fine[pos[a]] < fine[pos[b]] for a,b in rel[c])
    total = Counter()
    for c in colors:
        l = ledgers[c]
        l['terminal_bank'] = bank(c)
        assert l['forced_W'] == (l['signed_external_flux']-l['terminal_bank']
                                -l['uncertain_drop']-l['forced_rebate'])
        assert l['uncertain_gates'] <= len(sites[c])*(len(sites[c])-1)//2
        total.update(l)
    actual, endpoint = literal(source,gaps)
    c_actual, c_endpoint = literal([v//width for v in source],gaps)
    assert endpoint == fine and c_endpoint == coarse
    assert actual == (counts['fine_W'],counts['fine_W']+counts['scans']-counts['fine_root'],counts['scans'])
    assert c_actual[:2] == (counts['coarse_W'],counts['coarse_W']+counts['scans']-counts['coarse_root'])
    assert actual[0] == c_actual[0]+total['forced_W']+total['uncertain_W']
    assert actual[1] == c_actual[1]+total['forced_C']+total['uncertain_C']
    final_coarse_inversions = sum(coarse[i] > coarse[j] for i in range(n) for j in range(i+1,n))
    assert initial_coarse_inversions-final_coarse_inversions == counts['coarse_inversion_drop']
    common_moves = c_actual[0]+total['forced_W']
    assert common_moves == (initial_coarse_inversions-final_coarse_inversions
        -total['terminal_bank']-counts['coarse_rebate']
        -total['uncertain_drop']-total['forced_rebate'])
    return dict(n=n,width=width,actual=actual,coarse_actual=c_actual,
                initial_coarse_inversions=initial_coarse_inversions,
                final_coarse_inversions=final_coarse_inversions,
                common_moves=common_moves,
                strict_middle=counts['strict_middle'],
                same_color_donors=counts['same_color_donors'],
                unused_donor_rebate=counts['unused_donor_rebate'],
                zero_rebate_coarse_events=counts['zero_rebate_coarse_events'],
                zero_rebate_nonunit_events=counts['zero_rebate_nonunit_events'],
                coarse_rebate=counts['coarse_rebate'],**dict(total))


def main():
    rng = Random(271060)
    rows=[]
    for n in (9,17,33,65):
        for width in (2,3,5,8):
            for completed in (False,True):
                x=list(range(n)); rng.shuffle(x)
                gaps=[rng.randrange(1,n+3) for _ in range(8)]
                if completed:gaps.append(1)
                rows.append(analyze(x,gaps,width))
    from scratch_root_oct27_gray_residue_record_compiler import word
    for row in json.loads(Path('scratch-root-oct27-packet-rankpath-dp-audit.json').read_text(encoding='utf-8'))['rows']:
        result=analyze(row['input'],word(row['n'],row['bits'])[0],row['width'])
        rows.append(result)
        print(json.dumps(result),flush=True)
    totals=Counter()
    for row in rows:
        for key in ('forced_W','uncertain_gates','positive_external_flux','negative_external_flux','uncertain_drop','forced_rebate','terminal_bank'):
            totals[key]+=row.get(key,0)
    result=dict(histories=len(rows),totals=dict(totals),rows=rows,
                scope='Exact signed transport ledger and paid packet budget on actual full histories, including incomplete words. No small bound on the external signed flux.')
    Path(__file__).with_name('scratch-root-oct27-known-order-transport-audit.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(dict(histories=len(rows),totals=totals)),flush=True)


if __name__=='__main__':main()
