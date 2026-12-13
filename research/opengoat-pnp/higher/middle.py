"""Check the red six-set obstruction in central.md using OR-Tools CP-SAT.
Tested with ortools 9.15.6755. No time limit or external input data.
"""
from itertools import combinations, combinations_with_replacement
from ortools.sat.python import cp_model as cp


def masks(k):
    for sub in combinations(range(12), k):
        yield sum(1 << v for v in sub)


values = [1, 2, 4, 8, 16, 32, 64]
rows = [row for row in combinations_with_replacement(values, 7) if sum(row) == 112]
rare, = [row for row in rows if 1 in row]
assert rare == (1, 1, 2, 4, 8, 32, 64)
model = cp.CpModel()
x = {}
for S in masks(6):
    if S in x:
        continue
    x[S] = [model.new_bool_var("") for v in values]
    model.add_exactly_one(x[S])
    x[S ^ 4095] = x[S]

for U in masks(7):
    incident = [x[U ^ (1 << v)] for v in range(12) if U & (1 << v)]
    selects = [model.new_bool_var("") for row in rows]
    model.add_exactly_one(selects)
    for j, v in enumerate(values):
        model.add(sum(y[j] for y in incident) ==
                  sum(row.count(v) * bit for row, bit in zip(rows, selects)))
    # Redundant consequences to aid propagation.
    model.add_at_most_one([y[-1] for y in incident])
    for y in incident:
        model.add_implication(y[0], selects[rows.index(rare)])

# Choose a six-set of weight 1 and relabel its one-swap neighbors.
K = 63
model.add(x[K][0] == 1)
for j in range(6):
    model.add(x[K ^ (1 << j) ^ (64 << j)][0] == 1)
    w = rare[j + 1]
    model.add(x[K ^ 1 ^ (64 << j)][values.index(w)] == 1)

solver = cp.CpSolver()
solver.parameters.num_search_workers = 5
status = solver.solve(model)
print(len(rows), "seven-entry multisets,", len(x) // 2, "complement pairs,",
      solver.status_name(status))
if status != cp.INFEASIBLE:
    raise RuntimeError("The six-set obstruction has not been verified")
