import argparse
import math
import random

SCHEDULES = {
    128: (92, 88, 63, 45, 44, 20, 16, 12, 9, 6, 4, 3, 2, 1),
    256: (255, 237, 231, 215, 183, 167, 121, 73, 45, 39, 16, 12, 9, 5, 3, 2, 1),
    512: (333, 243, 237, 186, 118, 94, 84, 70, 45, 26, 24, 20, 18, 16, 15, 6, 4, 3, 2, 1),
    1024: (828, 703, 594, 545, 412, 335, 164, 151, 106, 101, 99, 44, 35, 25, 21, 15, 10, 9, 6, 4, 3, 2, 1),
}


def shell_cost(data, schedule):
    a = list(data)
    charges = []
    for gap in schedule:
        count = 0
        for i in range(gap, len(a)):
            item = a[i]
            j = i
            while j >= gap and a[j-gap] > item:
                a[j] = a[j-gap]
                count += 1
                j -= gap
            a[j] = item
        charges.append(count)
    return sum(charges), charges


def hill(dimension, trials, steps, seed):
    rng = random.Random(seed)
    sched = SCHEDULES[dimension]
    best = (-1, None, None)
    all_costs = []
    for trial in range(trials):
        if trial % 2:
            a = [0] * (dimension//2) + [1] * (dimension-dimension//2)
        else:
            a = list(range(dimension))
        rng.shuffle(a)
        curr, charges = shell_cost(a, sched)
        all_costs.append(curr)
        if curr > best[0]:
            best = (curr, charges, trial)
        for it in range(steps):
            i, j = rng.sample(range(dimension), 2)
            a[i], a[j] = a[j], a[i]
            new, charges = shell_cost(a, sched)
            if new >= curr or rng.random() < .005:
                curr = new
            else:
                a[i], a[j] = a[j], a[i]
            if new > best[0]:
                best = (new, charges, trial)
    print('D', dimension, 'passes', len(sched), 'random_mean', sum(all_costs)//len(all_costs),
          'random_max', max(all_costs), 'hill_best', best[0],
          'DlogD', round(dimension*math.log2(dimension)), flush=True)
    print('perpass', list(zip(sched, best[1])), flush=True)


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--dimension', type=int, default=256)
    p.add_argument('--trials', type=int, default=6)
    p.add_argument('--steps', type=int, default=500)
    p.add_argument('--seed', type=int, default=101)
    a = p.parse_args()
    hill(a.dimension, a.trials, a.steps, a.seed)


if __name__ == '__main__':
    main()
