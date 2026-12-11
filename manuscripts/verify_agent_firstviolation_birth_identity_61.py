"""Finite audit of the stagewise first-violation/Green identity.

Includes empty words, repeated/non-descending gaps, and no-op gaps >= B.
The analytic proof is in scratch-agent-firstviolation-birth-blindness-61.md.
"""
import itertools
import json
from pathlib import Path
from diagnose_agent_firstviolation_birth_61 import run_word


def main():
    rows = json.loads(Path('scratch-agent-firstviolation-birth-diagnostics-61.json').read_text())
    family_passes = sum(len(row['perpass']) for row in rows)
    assert all(p['green'] == p['union'] for row in rows for p in row['perpass'])
    count = stages = 0
    for n in range(1, 9):
        for length in range(5):
            for word in itertools.product(range(1, n + 2), repeat=length):
                row = run_word(n, word)
                assert all(p['green'] == p['union'] for p in row['perpass']), (n, word, row)
                count += 1
                stages += length
    print(json.dumps(dict(family_rows=len(rows), family_passes=family_passes,
                          arbitrary_words=count, arbitrary_passes=stages,
                          all_stagewise_equal=True)))


if __name__ == '__main__':
    main()
