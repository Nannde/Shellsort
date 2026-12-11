"""Standalone actual insertion check of the N=6 retained-image example."""
from itertools import permutations
from pathlib import Path
import json


def insertion_moves(original, gap):
    array = list(original)
    moves = 0
    for i in range(gap, len(array)):
        j = i
        while j >= gap:
            if array[j-gap] <= array[j]:
                break
            array[j-gap], array[j] = array[j], array[j-gap]
            moves += 1
            j -= gap
    assert all(array[i] < array[i+gap] for i in range(len(array)-gap))
    return moves


def main():
    checked = retained = 0
    records = []
    witnesses = [(1,0,5,4,3,2), (0,1,3,5,2,4), (1,3,5,0,2,4)]
    for state in permutations(range(6)):
        checked += 1
        if not all(state[i] < state[i+g] for g in (4,5)
                   for i in range(6-g)):
            continue
        retained += 1
        fees = tuple(insertion_moves(state, g) for g in (1,2,3))
        # Different independent characterization: every pair in each runner.
        inversions = tuple(sum(state[i] > state[j]
                               for i in range(6) for j in range(i+1,6)
                               if (j-i) % g == 0) for g in (1,2,3))
        assert fees == inversions
        records.append((state, fees))
    maxima = tuple(max(fee[i] for state,fee in records) for i in range(3))
    common = [state for state,fee in records if fee == maxima]
    witness_fees = [dict(state=state, moves=[insertion_moves(state,g)
                                            for g in (1,2,3)])
                    for state in witnesses]
    assert checked == 720 and retained == 150
    assert maxima == (7,2,3) and not common
    assert [x['moves'] for x in witness_fees] == [[7,2,1],[3,2,0],[6,2,3]]
    result = dict(scope='all N6 actual complete insertion costs, corrected from adjacent-only counts',
                  permutations=checked, retained_states=retained,
                  actual_passes=3*retained, maxima=maxima,
                  simultaneous_maximizers=common, witnesses=witness_fees)
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf8')
    print(json.dumps(result))


if __name__ == '__main__':
    main()
