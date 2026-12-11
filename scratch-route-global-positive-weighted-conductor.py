"""Exact ordinary-ideal conductor descent with paid full-chain acquisitions.

No asymptotic claim.  The price is the actual old multiplier genus, rather
than C/g.  All states include [N,infinity), so their finite complement is exact.
"""
from fractions import Fraction
from math import log2
import argparse


def extend(held, g, full):
    shift = g
    out = held
    while shift < full.bit_length():
        out |= (out << shift) & full
        shift *= 2
    return out


def build(N, policy=0, trace=False):
    full = (1 << N)-1
    held = 1
    multiples = [0]*N
    for g in range(1, N):
        multiples[g] = sum(1 << k for k in range(g, N, g))
    word, paid, phases = [], 0, []
    C = N
    while C > 1:
        target = (C+1)//2
        band = ((1 << C)-1) ^ ((1 << target)-1)
        phasepaid = 0
        count = 0
        while C > target:
            holes = full ^ held
            wanted = holes & band
            best = None
            for g in range(1, C):
                if held >> g & 1:
                    continue
                new = extend(held, g, full)
                fee = (holes & multiples[g]).bit_count()
                gain = (wanted & new).bit_count()
                allgain = (holes & new).bit_count()
                newC = (full ^ new).bit_length()
                if policy == 0:
                    score = (Fraction(gain, fee), Fraction(allgain, fee),
                             -newC, -fee, g)
                elif policy == 1:
                    score = (Fraction(allgain, fee), Fraction(gain, fee),
                             -newC, -fee, g)
                elif policy == 2:
                    score = (Fraction(C-newC, fee), Fraction(gain, fee),
                             Fraction(allgain, fee), -fee, g)
                elif policy == 3:
                    score = (-fee, -g)
                elif policy == 4:
                    score = (-fee, Fraction(allgain, g), -g)
                else:
                    score = (-fee, allgain, -g)
                if best is None or score > best[0]:
                    best = score, g, new, fee, newC
            _, g, new, fee, newC = best
            if trace:
                print(dict(C=C, g=g, fee=fee, nextC=newC,
                           genus=(full ^ new).bit_count()), flush=True)
            word.append(g)
            paid += fee
            phasepaid += fee
            held, C = new, newC
            count += 1
        phases.append((target, count, phasepaid))
    return dict(N=N, policy=policy, paid=paid, passes=len(word),
                normalized=paid/log2(N)**2, phases=phases, word=word)


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--max-j', type=int, default=10)
    ap.add_argument('--policy', type=int, default=0)
    ap.add_argument('--trace', action='store_true')
    ap.add_argument('--hide-word', action='store_true')
    args = ap.parse_args()
    for J in range(3, args.max_j+1):
        result = build(2**J, args.policy, args.trace)
        if args.hide_word:
            del result['word']
        print(result, flush=True)
