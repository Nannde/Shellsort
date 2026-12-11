"""New PD compiler applied to saved real RK words; every new gap is paid."""
from pathlib import Path
import json
import time


def ready_minima(w, H):
    roots = []
    for s in range(1, H):
        threshold = max(1, (w[2*s % H]+1)//2, (w[3*s % H]+2)//3)
        x = s + max(0, (threshold-s+H-1)//H)*H
        if x < w[s]:
            roots.append(x)
    return roots


def compile_word(H, original, policy):
    w = [r*(H+1) for r in range(H)]
    word = []
    antichain_sizes = []
    replaced = []
    for index, d in enumerate(original):
        assert 2*d >= w[2*d % H] and 3*d >= w[3*d % H]
        if d >= w[d % H]:
            continue
        candidates = [x for x in ready_minima(w, H)
                      if d >= x and d-x >= w[(d-x) % H]]
        assert candidates
        if policy == 'smallest':
            x = min(candidates)
        elif policy == 'max_genus_drop':
            x = max(candidates, key=lambda x: (
                sum(max(0, w[s]-x-w[(s-x) % H]) for s in range(H)), -x))
        else:
            raise ValueError(policy)
        assert 2*x >= w[2*x % H] and 3*x >= w[3*x % H]
        old = w
        w = [min(old[s], x+old[(s-x) % H]) for s in range(H)]
        assert d >= w[d % H]
        word.append(x)
        replaced.append(dict(old_index=index, old_gap=d, new_gap=x,
                             cross_residue=(d-x) % H != 0))
    return dict(passes=len(word), conductor=max(w)-H+1, word=word,
                replacement_records=replaced)


def main():
    data = json.loads(Path('scratch-agent-oct27-algebra-global-residue-minimized-kernel-probe.json').read_text())
    results = []
    for record in data['results']:
        h = record['h']
        if h > 14:
            continue
        for policy in ('smallest',):
            started = time.monotonic()
            result = compile_word(1 << h, record['word'], policy)
            assert result['passes'] <= record['passes']
            assert result['conductor'] <= record['conductor']
            result.update(h=h, t=record['t'], old_policy=record['policy'],
                          new_policy=policy, old_passes=record['passes'],
                          old_conductor=record['conductor'])
            results.append(result)
            print(json.dumps({k:v for k,v in result.items()
                              if k not in ('word', 'replacement_records')} |
                             dict(seconds=time.monotonic()-started,
                                  cross=sum(x['cross_residue'] for x in result['replacement_records']))),
                  flush=True)
    Path(__file__).with_suffix('.json').write_text(json.dumps(dict(
        scope='new cross-residue compiler, saved old words only, no old audit',
        results=results), indent=2)+'\n')


if __name__ == '__main__':
    main()
