"""Cross-check the saved actual-source activation split, scope kept local."""
from pathlib import Path
from fractions import Fraction
import hashlib
import json


def main():
    root=Path(__file__).resolve().parent
    data=json.loads((root/'scratch-root-burst-slope-rebirth-probe.json').read_text())['rows']
    assert len(data)==12
    stages=contractions=0
    for row in data:
        births=scale=positive=negative=0
        for j,z in enumerate(row['negativeAnchors']):
            assert z['afterSteepRunPairs']==0
            assert z['beforeSteepRunPairs']<=z['actualMoves']
            assert z['beforeSteepRunPairs']==z['scaleOnlyActivation']+z['interveningActualChange']
            scale+=z['scaleOnlyActivation']
            positive+=max(z['interveningActualChange'],0)
            negative+=max(-z['interveningActualChange'],0)
            if j:births+=z['beforeSteepRunPairs']
            if z['previousNegativeGap'] is not None:
                assert int(z['actualEntryStopLoss'])<=int(z['oldCheckpointStopLossAtNextScale'])
                assert int(z['actualEntryStopLoss'])<=row['d']*(int(z['previousNegativeGap'])-int(z['q']))
                contractions+=1
            stages+=1
        assert births==row['grossNormalizedSteepPairBirths']
        assert scale==row['scaleOnlyActivation']
        assert positive==row['interveningPositive'] and negative==row['interveningNegative']
        assert sum(z['actualMoves'] for z in row['negativeAnchors'])==row['sourceMoves']
    names=['scratch-root-burst-slope-rebirth-probe.py',
           'scratch-root-burst-slope-rebirth-probe.json',
           'scratch-root-steep-run-monotonicity-search.py',
           'scratch-root-steep-run-monotonicity-search.json',
           'scratch-root-burst-rebirth-interface-update.md']
    result=dict(sameOriginalSourceOrbits=len(data),negativeActualStages=stages,
                fixedNextScaleStopLossContractions=contractions,
                hashes={name:hashlib.sha256((root/name).read_bytes()).hexdigest() for name in names},
                scope='Specific orbit diagnostics; §333 counterfamily forbids general run-count monotonicity.')
    (root/'scratch-root-burst-rebirth-interface-evidence-audit.json').write_text(
        json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps({k:v for k,v in result.items() if k!='hashes'},indent=2))


if __name__=='__main__':main()
