from runpy import run_path

SCHEDULES = run_path('.tmp_green_actual.py')['SCHEDULES']
green_tools = run_path('.tmp_green_search.py')
add_gap = green_tools['add_gap']
green_charge = green_tools['green_charge']


def charge(schedule, n):
    semigroup = 1
    total_pair_upper = 0
    total_green = 0
    rows = []
    for gap in schedule:
        pair_upper = sum((n - k * gap) for k in range(1, (n - 1) // gap + 1)
                         if not ((semigroup >> (k * gap)) & 1))
        green = green_charge(semigroup, gap, n)
        rows.append((gap, pair_upper, green[0], green[1], green[2]))
        total_pair_upper += pair_upper
        total_green += green[0]
        semigroup = add_gap(semigroup, gap, n)
    return total_pair_upper, total_green, rows


for n, schedule in SCHEDULES.items():
    u, g, rows = charge(schedule, n)
    print(n, 'pair upper', u, 'green sum', g, 'NlogN', n * (n.bit_length() - 1))
    print('rows', rows)
