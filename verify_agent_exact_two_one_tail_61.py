"""Polynomial witness and literal pass checks for the exact (2,1) tail."""

from random import Random


def insertion(values,gap):
    values = list(values)
    moves = 0
    for i in range(gap,len(values)):
        key = values[i]
        j = i
        while j >= gap and values[j-gap] > key:
            values[j] = values[j-gap]
            j -= gap
            moves += 1
        values[j] = key
    return values,moves


def check_tail(values):
    y,reward = insertion(values,2)
    footrule = sum(abs(v-i) for i,v in enumerate(y))
    ordinary = sum(y[i]>y[j] for i in range(len(y)) for j in range(i+1,len(y)))
    assert footrule == 2*ordinary
    z,tail = insertion(y,1)
    assert z == list(range(len(values))) and tail == ordinary
    return reward,ordinary


def witness(k):
    word = list(range(2*k-1,0,-2))
    for a in range(k-1,-1,-1):
        word.extend((2*a,2*k+2*a+1))
    word.extend(range(4*k-2,2*k-1,-2))
    assert sorted(word) == list(range(4*k))
    values = [0]*(4*k)
    for rank,token in enumerate(word):
        values[token] = rank
    for gap in (2*k+1,2*k):
        assert all(values[i]<values[i+gap] for i in range(4*k-gap))
        y,moves = insertion(values,gap)
        assert y == values and moves == 0
    rr,ss = check_tail(values)
    assert rr == 2*k*(k-1)
    assert ss == (3*k*k+k)//2
    assert rr+ss == (7*k*k-3*k)//2


def main():
    for k in range(1,201):
        witness(k)
    rng = Random(610153)
    count = 0
    for n in range(1,65):
        for _ in range(20):
            values = list(range(n))
            rng.shuffle(values)
            check_tail(values)
            count += 1
    print(f"passed 200 explicit growing witnesses and {count} arbitrary "
          "permutations; actual (2,1) tail equals R+Fpost/2 exactly")
    print("all actual prefix arcs and no-op replays verified; "
          "quadratic attainer checked without exponential DP")


if __name__ == '__main__':
    main()
