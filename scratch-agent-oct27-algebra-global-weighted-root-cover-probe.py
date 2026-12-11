"""Read-only replay of root words with independent Dijkstra and root cover fees."""
from fractions import Fraction as F
from heapq import heappop, heappush
import json
from math import log2, sqrt
from pathlib import Path


def apery(modulus, generators):
    distances = [10**40]*modulus
    distances[0] = 0
    queue = [(0, 0)]
    while queue:
        cost, residue = heappop(queue)
        if distances[residue] != cost:
            continue
        for gap in generators:
            following = (residue+gap) % modulus
            candidate = cost+gap
            if candidate < distances[following]:
                distances[following] = candidate
                heappush(queue, (candidate, following))
    return distances


def main():
    source = Path('scratch-root-oct27-interleaved-geometric-acquisition-lab.json')
    data = json.loads(source.read_text(encoding='utf-8'))
    rows = []
    for result in data['results']:
        h = result['h']
        if not 8 <= h <= 14:
            continue
        modulus = 1 << h
        p = result['p']
        length = result['nominal_rows']
        distances = apery(modulus, sorted(set([modulus+1]+result['word'])))
        assert max(distances)-modulus+1 == result['rows'][-1]['conductor']
        roots = [pow(-p, -j, modulus) for j in range(length+1)]
        weights = [distances[r] for r in roots]
        cover = (p-1)*sum(weights)-modulus+1
        assert max(distances)-modulus+1 <= cover
        four_weighted = ((p+1)**2 * sum(distances[r]*distances[-r % modulus]
                                      for r in roots)
                         - F(modulus**2-1, 3))
        four_uniform = F(2*sum(distances[r]*distances[-r % modulus]
                              for r in range(modulus)), modulus)-F(modulus**2-1, 3)
        four_basis = result['rows'][-1]['four_variance']
        row = {'h': h, 't': result['t'], 'paid_passes': len(result['word']),
               'positive_root_costs': weights,
               'exact_conductor': max(distances)-modulus+1,
               'root_digit_conductor_bound': cover,
               'sigma_basis': sqrt(four_basis/4),
               'sigma_uniform_green': sqrt(float(four_uniform/4)),
               'sigma_weighted_root': sqrt(float(four_weighted/4))}
        row['best_probe_exponent'] = log2(min(row['sigma_basis'],
                                           row['sigma_uniform_green'],
                                           row['sigma_weighted_root']))/h
        rows.append(row)
    output = {'scope': 'finite read-only independent arithmetic replay; no asymptotic claim',
              'source': str(source), 'rows': rows}
    path = Path(__file__).with_suffix('.json')
    path.write_text(json.dumps(output, indent=2)+'\n', encoding='utf-8')
    print(json.dumps([{key: row[key] for key in ('h','t','paid_passes',
          'sigma_basis','sigma_uniform_green','sigma_weighted_root',
          'root_digit_conductor_bound')} for row in rows], indent=2))


if __name__ == '__main__':
    main()
