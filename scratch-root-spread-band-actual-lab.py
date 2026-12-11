"""Driver for bounded literal insertion histories; saved incrementally.

Known inputs and ONE random input per batch are diagnostics, not expectation
estimates, adversarial maxima, or all-N cost upper bounds.
"""
from pathlib import Path
import subprocess
import json
import math


def main():
    exe=Path('scratch-root-spread-band-actual-lab.exe').resolve()
    rows=[]
    for R,J in [(4,6),(4,8),(4,9),(4,10),(8,5),(8,6),(16,4)]:
        for variant in range(3):
            result=subprocess.run([str(exe),str(R),str(J),str(variant)],
                                  capture_output=True,text=True,check=True)
            row=json.loads(result.stdout)
            N=row['N'];normal=N*math.log2(N)
            for hist in row['histories']:
                assert len(hist['passFees'])==len(row['word'])
                assert sum(f[0] for f in hist['passFees'])==hist['moves']
                assert sum(f[1] for f in hist['passFees'])==hist['comparisons']
                assert all(f[1]>=N-g for g,f in zip(row['word'],hist['passFees']))
            rows.append(row)
            Path('scratch-root-spread-band-actual-lab.json').write_text(json.dumps(
                dict(scope='Bounded literal complete histories: sorted, reverse, '
                           'half rotation, closed atom, one seeded random permutation, '
                           'and an old clustered triangle. No upper/expectation theorem.',
                     inputTypes=['sorted','reverse','halfRotation','closedAtom',
                                 'oneSeededRandomPermutation','oldClusteredTriangle'],
                     variants=['narrowClusters','wholeBandCellMidpoints','wholeBandSeededCells'],
                     rows=rows),indent=2),encoding='utf-8')
            print(json.dumps(dict(R=R,J=J,N=N,variant=variant,passes=len(row['word']),
                                  maxTestedMovesPerNlog2N=max(h['moves'] for h in row['histories'])/normal,
                                  oneRandomMovesPerNlog2N=row['histories'][4]['moves']/normal,
                                  triangleMoves=row['histories'][5]['moves'])),flush=True)


if __name__=='__main__':main()
