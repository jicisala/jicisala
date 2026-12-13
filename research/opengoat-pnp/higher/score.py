"""Exact integer certificates for the four eleven-red profiles."""

import json
from math import comb
from pathlib import Path

from hot11 import SCALE, base, bound, check, dot, profiles, require


CASES = (
    (1, 1, 0, 15, 28, 0, 1, 0, 4, 15, 1, 0, 24),
    (1, 1, 0, 15, 28, 0, 1, 1, 4, 14, 0, 0, 25),
    (2, 0, 0, 18, 25, 0, 1, 0, 5, 18, 0, 0, 21),
    (2, 1, 0, 15, 27, 0, 2, 0, 4, 15, 0, 0, 24),
)
SCORE = (0, 3, 0, 1, 0, 0, 6, 6, 3, 0, 6, 0, 0)


def expand(entries, n):
    result = [0] * n
    for i, a in entries:
        require(type(i) is int and 0 <= i < n and type(a) is int)
        require(result[i] == 0 and a != 0)
        result[i] = a
    return result


def verify(case, certificate):
    rows, rhs, m, states = base(1)
    size = len(states)
    totals = profiles(states)
    local = [
        [v * t for v, ((_, t, _), _, _) in zip(r, states, strict=True)]
        for r in totals
    ]
    score = [dot(SCORE, col) for col in zip(*local)]
    rows = totals + rows
    rhs = list(case) + rhs
    m += len(totals)

    def prove(g, limit, entries):
        weights = expand(entries, len(rows))
        result = bound(rows, rhs, m, g, weights)
        require(result < SCALE * limit)

    total = 2 * dot(case, SCORE)
    require(total < 10 * 9)
    number = CASES.index(case) + 1
    negative = [-x for x in score]
    if number <= 2:
        (weights,) = certificate
        prove(negative, -6, weights)
        print(number, 'total', total, 'all local scores at least 9')
        return

    minimum, zeros, degree, cuts, final = certificate
    prove(negative, -5, minimum)
    rows.append(score)
    rhs.append(6)
    prove([sum(col) for col in zip(local[0], local[1], local[6])], 1, zeros)
    prove(local[3], 6 if number == 3 else 3, degree)

    # In case 3 a low-score vertex with three odd incident pairs must
    # exist. Otherwise all low-score vertices have degree zero.
    if number == 3:
        required = (90 - total + 2) // 3
        require(comb(10 - required, 2) < case[3])
        incident = (0, 0, 0, 3, 6, 0, 0, 0, 1, 3, 0, 0, 5)
    else:
        incident = (0, 0, 0, 0, 9, 0, 0, 0, 2, 0, 0, 0, 7)

    # Insert the incident counts among the equality rows, keeping the
    # score upper bound after all original inequalities.
    rows[len(totals):len(totals)] = local
    rhs[len(totals):len(totals)] = incident
    m += len(local)
    for objective, upper, weights in cuts:
        require(type(upper) is int)
        g = expand(objective, size)
        prove(g, upper + 1, weights)
        rows.append(g)
        rhs.append(upper)
    prove([0] * size, 0, final)
    print(number, 'total', total, 'rounded inequalities', len(cuts), 'excluded')


if __name__ == '__main__':
    folder = Path(__file__).resolve().parent
    prior = json.loads((folder / 'hot11.json').read_text())
    require(set(check(prior)) == set(CASES))
    data = json.loads((folder / 'score.json').read_text())
    for case, certificate in zip(CASES, data, strict=True):
        verify(case, certificate)
