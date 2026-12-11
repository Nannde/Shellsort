"""Actual finite DR inputs, metric midpoint tree, weighted path fee."""
from random import Random
from scratch_joint_history_oct19_descending_one_child import entries


def build(colors, left, right):
    if not colors: return None
    pivot = min(colors, key=lambda d: (abs(2*d-left-right), d))
    return (pivot, left, right,
            build([d for d in colors if d < pivot], left, pivot),
            build([d for d in colors if d > pivot], pivot, right))


def preorder(tree):
    if tree is None: return []
    return [tree[0]]+preorder(tree[3])+preorder(tree[4])


def bank_pass(x, offset):
    q = len(x)//2
    fee = 0
    for i in range(q-offset):
        j = q+i+offset
        if x[i] > x[j]:
            x[i], x[j] = x[j], x[i]; fee += 1
    return fee


def check(source, colors):
    q = len(source)//2
    tree = build(colors, 0, q)
    order = preorder(tree)
    x = source[:]
    lo = so = 0; m = q
    moves = nodes = zeros = 0
    widths = []
    while tree:
        d, left, right, lt, rt = tree
        assert left <= so-lo <= so-lo+m <= right
        assert m <= right-left
        widths.append(right-left); nodes += 1
        if len(widths) >= 3:
            assert 4*widths[-1] <= 3*widths[-3]
        b = d-(so-lo)
        fee = bank_pass(x, d)
        assert fee <= m
        moves += fee
        remaining_left = preorder(lt); remaining_right = preorder(rt)
        alive_left = any(any(x[i] > x[q+i+a] for i in range(q-a))
                         for a in remaining_left)
        alive_right = any(any(x[i] > x[q+i+a] for i in range(q-a))
                          for a in remaining_right)
        assert not (alive_left and alive_right)
        if not fee:
            zeros += 1
            if b <= 0: assert not alive_left
            elif b >= m: assert not alive_right
            else: assert not alive_left
        if not alive_left and not alive_right: break
        if b <= 0:
            tree = rt
            continue
        if b >= m:
            tree = lt
            continue
        if alive_left:
            shift = m-b
            lo += shift; so += shift; m = 2*b-m
            tree = lt
        else:
            so += b; m -= b
            tree = rt
        assert m > 0
        assert all(x[lo+i] > x[lo+i+1] for i in range(m-1))
        assert all(x[q+so+i] > x[q+so+i+1] for i in range(m-1))
        assert all(x[lo+i] < x[q+so+i] for i in range(m))
    literal = source[:]
    literal_fee = sum(bank_pass(literal, a) for a in order)
    assert x == literal and moves == literal_fee
    assert moves <= sum(widths) <= 8*q
    return nodes, zeros, moves


def main():
    rng = Random(19101927)
    histories = nodes = zeros = successes = 0
    for q in range(2, 10):
        for source in entries(q):
            for _ in range(3):
                colors = [a for a in range(1, q) if rng.randrange(3)]
                row = check(source, colors)
                histories += 1; nodes += row[0]
                zeros += row[1]; successes += row[2]
    print(dict(histories=histories, actual_path_nodes=nodes,
               inert_pivots=zeros, ordinary_successes=successes,
               status='MW1--3 weighted metric fee and exact full word PASS'))


if __name__ == '__main__': main()
