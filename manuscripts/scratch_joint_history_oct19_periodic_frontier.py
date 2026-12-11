"""Actual q-periodic lift histories; independent oct19 research probe.

This is not a standalone verifier or a new upper-bound claim. All entry
profiles encode x[r+a*q]=a*q+b[r]. The initial ramp holds q and q+1.
Only complete matching passes are used by the default numeric-desc word.
"""
from __future__ import annotations

import argparse
import json


def smooth_below(limit: int) -> list[int]:
    out = []
    a = 1
    while a < limit:
        b = a
        while b < limit:
            out.append(b)
            b *= 3
        a *= 2
    return sorted(out)


def held(b: list[int], h: int) -> bool:
    q = len(b)
    return all(b[r] <= b[(r+h) % q] + q*((r+h)//q)
               for r in range(q))


def matching_pass(b: list[int], g: int) -> tuple[list[int], int, int]:
    q = len(b)
    if not held(b, 2*g) or not held(b, 3*g):
        raise AssertionError(("matching prerequisites", q, g))
    out = b[:]
    successes = 0
    total_raw_span = 0
    for r in range(q):
        nxt = b[(r+g) % q] + q*((r+g)//q)
        prv = b[(r-g) % q] + q*((r-g)//q)
        source = b[r] > nxt
        sink = prv > b[r]
        if source and sink:
            raise AssertionError(("double role", q, g, r))
        if source:
            out[r] = nxt
            successes += 1
            total_raw_span += b[r]-nxt
        elif sink:
            out[r] = prv
    if not held(out, g) or not held(out, q) or not held(out, q+1):
        raise AssertionError(("retained order", q, g))
    if sum(out) != sum(b):
        raise AssertionError("period mean changed")
    if sorted(v % q for v in out) != list(range(q)):
        raise AssertionError("numeric residue population changed")
    return out, successes, total_raw_span


def history(q: int, lower: int) -> dict:
    b = [-(q-1)*r for r in range(q)]
    assert held(b, q) and held(b, q+1)
    word = [g for g in reversed(smooth_below(q*q)) if g >= lower]
    total = 0
    events = []
    for g in word:
        b, w, span = matching_pass(b, g)
        total += w
        if w:
            events.append({"gap": g, "period_moves": w,
                           "raw_span": span})
    return {"q": q, "lower": lower, "passes": len(word),
            "active_passes": len(events), "period_moves": total,
            "moves_per_site": total/q, "events": events,
            "profile_range": max(b)-min(b)}


def literal_check(q: int, lower: int, periods: int = 128) -> dict:
    n = q*periods
    raw = [i-q*(i % q) for i in range(n)]
    order = {v: r for r, v in enumerate(sorted(raw))}
    x = [order[v] for v in raw]
    b = [-(q-1)*r for r in range(q)]
    radius = 0
    for g in reversed(smooth_below(q*q)):
        if g < lower:
            continue
        b, _, _ = matching_pass(b, g)
        # A complete pass is genuinely matching on this finite entry.
        old = x[:]
        for i in range(n-g):
            if old[i] > old[i+g]:
                x[i], x[i+g] = old[i+g], old[i]
        radius += g
        if 2*radius < n:
            # Compare actual values before original numeric compression.
            invrank = sorted(raw)
            actual_raw = [invrank[v] for v in x]
            for i in range(radius, n-radius):
                expected = q*(i//q)+b[i % q]
                if actual_raw[i] != expected:
                    raise AssertionError((q, g, i, actual_raw[i], expected))
    return {"q": q, "periods": periods, "dependency_radius": radius,
            "nonempty_verified_bulk": 2*radius < n}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--min-log", type=int, default=4)
    ap.add_argument("--max-log", type=int, default=12)
    ap.add_argument("--band-ratio", type=int, default=4)
    ap.add_argument("--full", action="store_true")
    ap.add_argument("--literal", action="store_true")
    args = ap.parse_args()
    for k in range(args.min_log, args.max_log+1):
        q = 2**k
        lower = q if args.full else (q*q+args.band_ratio-1)//args.band_ratio
        data = history(q, lower)
        if args.literal and q <= 16:
            data["literal"] = literal_check(q, lower, periods=4096)
        print(json.dumps(data), flush=True)


if __name__ == "__main__":
    main()
