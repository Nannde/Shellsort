"""Audit unbounded marginal sensitivity with compatible linear whole cost.

No old verifier imported. Frozen392 DP is algorithm under test. Independent
references: ordinary insertion C++, direct small edge words, exact two-
integer recurrences and closed-form harmonic arithmetic.
"""
from pathlib import Path
from fractions import Fraction as F
from functools import lru_cache
from itertools import permutations
from math import factorial
import json
import subprocess
import tempfile
from scratch_root_coupled_greedy_matching_rank_credit import expected_rank_credit

ROOT = Path(__file__).resolve().parent


@lru_cache(None)
def A(p,q):
    if p == 0 or q == 0:
        return F(0)
    return ((p-1)*A(p-1,q-1)+1+B(p-1,q-1))/p


@lru_cache(None)
def B(s,t):
    if s == 0 or t == 0:
        return F(0)
    return (A(s,t)+t*B(s-1,t-1))/(t+1)


def embed_code(p,q,marker_left=True):
    # Distinct colors for ALL p*q active edges, with q+1 sinks when
    # testing B(p,q). Every dummy left0/right2 is permanently inert.
    sources = p
    sinks = q if marker_left else q+1
    stride = max(1,sources)
    H = stride*sinks+1
    code = [0]*H + [2]*H
    for i in range(sources):
        code[i] = 2
    for j in range(sinks):
        code[H+stride*(j+1)] = 0
    pos = 0 if marker_left else H+stride*sinks
    code[pos] = 1
    return H,code,pos


def direct_edge_law(p,q,marker_left):
    # No binary matching or compressed-state evaluator: literal ternary
    # comparisons at all independent complete-graph edge orders.
    ns = q if marker_left else q+1
    code = [2]*p + [0]*ns
    code[0 if marker_left else p+ns-1] = 1
    edges = [(i,p+j) for i in range(p) for j in range(ns)]
    total = words = 0
    for word in permutations(edges):
        x = list(code)
        for i,j in word:
            if x[i] > x[j]:
                total += x[i] == 1 and x[j] == 0
                x[i],x[j] = x[j],x[i]
        words += 1
    return F(total,words),words


def main():
    harmonic = [F(0)]
    for k in range(1,130):
        harmonic.append(harmonic[-1]+F(1,k))
    rational_checks = 0
    for q in range(1,65):
        for p in range(1,q+1):
            assert A(p,q) == 1+(harmonic[q]-harmonic[q-p+1])/2
            assert B(p,q) == (harmonic[q]-harmonic[q-p+1]+F(p+1,q+1))/2
            rational_checks += 2
        for t in range(q):
            assert B(q,t) == (harmonic[q]-harmonic[q-t])/2
            rational_checks += 1
        assert A(q,q) == (1+harmonic[q])/2
        assert sum(A(p,q) for p in range(1,q+1))+sum(B(q,t) for t in range(q)) == 2*q-harmonic[q]
        rational_checks += 2
    with tempfile.TemporaryDirectory(prefix='shell393harmonic-') as td:
        exe = Path(td)/'ordinary-harmonic.exe'
        subprocess.run(['g++','-O3','-std=c++17',str(ROOT/'scratch-root-unique-difference-harmonic-reference.cpp'),'-o',str(exe)],
                       check=True,capture_output=True,text=True)
        r = subprocess.run([str(exe)],check=True,capture_output=True,text=True)
    reports = [json.loads(line) for line in r.stdout.splitlines()]
    rank_checks = 0
    for row in reports:
        m,H,words = row['m'],row['H'],row['words']
        assert words == factorial(m*m)
        assert F(row['movesSum'],words) == 2*m-harmonic[m]
        assert sum(row['rankCreditSums']) == row['movesSum']
        for rank,credit in enumerate(row['rankCreditSums']):
            target = A(H+m-rank,m) if H<=rank<H+m else B(m,rank-(H-m)) if H-m<=rank<H else F(0)
            assert F(credit,words) == target
            rank_checks += 1
    direct_cases = direct_words = dp_checks = 0
    for p in range(1,4):
        for q in range(1,5):
            for marker_left in [True,False]:
                edges = p*(q if marker_left else q+1)
                if edges <= 8:
                    val,words = direct_edge_law(p,q,marker_left)
                    assert val == (A(p,q) if marker_left else B(p,q))
                    direct_cases += 1
                    direct_words += words
                if edges <= 15:
                    H,code,pos = embed_code(p,q,marker_left)
                    mask = sum(1<<i for i,c in enumerate(code) if c == 0)
                    r = expected_rank_credit(H,mask,pos,max_states=200000,timeout_seconds=15)
                    assert r['status'] == 'exact'
                    assert F(r['expectedLargerRankCredit']) == (A(p,q) if marker_left else B(p,q))
                    dp_checks += 1
    larger = []
    for m in [4,5,6]:
        H,code,pos = embed_code(m,m,True)
        mask = sum(1<<i for i,c in enumerate(code) if c == 0)
        r = expected_rank_credit(H,mask,pos,max_states=200000,timeout_seconds=20)
        assert r['status'] == 'exact'
        assert F(r['expectedLargerRankCredit']) == (1+harmonic[m])/2
        dp_checks += 1
        larger.append(r)
    geometry_checks = 0
    for m in range(1,81):
        colors = [m*(j+1)-i for j in range(m) for i in range(m)]
        assert sorted(colors) == list(range(1,m*m+1))
        for H in [m*m+1,m*m+2,m*m+19]:
            assert max(m*(j+1) for j in range(m)) < H
            assert H-m>=0 and H+m<=2*H
            geometry_checks += 1
    audit = dict(scope='All-size distinct-color embedding, exact complete matching recourse and SAME-input rank amortization',
                 leanVerified=False,generalConstantMarginalGate='FALSE',
                 rationalRecurrenceClosedFormChecks=rational_checks,
                 ordinaryFullActiveWordHistories=sum(r['words'] for r in reports),
                 ordinaryFullRankCreditChecks=rank_checks,
                 ordinaryFullReports=reports,
                 directSmallRectangularCases=direct_cases,
                 directSmallRectangularEdgeWords=direct_words,
                 exactSparseMacroDPChecks=dp_checks,
                 largerSparseMarginalReports=larger,
                 distinctColorEmbeddingParameterChecks=geometry_checks,
                 centralCredit='(1+h_m)/2',compatibleWholeMoves='2m-h_m',
                 boundary='Marginal Omega(log H) does not reject linear whole-input macroband WORD expectation; main/secondary goals OPEN')
    (ROOT/'scratch-root-unique-difference-harmonic-sensitivity-audit.json').write_text(
        json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(audit,ensure_ascii=False))


if __name__ == '__main__':
    main()
