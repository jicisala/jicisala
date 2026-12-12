"""Re-run the search for an order-23 double transposal square.

Usage: python search23.py questrel-wordlist.txt [--scan]
Tested with python-flint 0.9.0 and ortools 9.15.6755. No network calls.
Input: https://rec-puzzles.org/grawlix/wordlists/questrel-wordlist.txt
Without --scan, start at the published choice of 46 words. --scan also
replays the parity search. The solver may find a different valid grid.
"""
from argparse import ArgumentParser
from collections import Counter, defaultdict
from hashlib import sha256
from itertools import combinations
from pathlib import Path
import re

from flint import fmpz_mat
from ortools.sat.python import cp_model

SOURCE_SHA256 = "6f53a4435b66404241b643587a5fbac52755dd3a2fcf45776271b156ee6eae6c"
OMIT = (4, 6, 7, 9, 10, 11, 14, 21, 25, 32, 38)


def pool(path):
    data = path.read_bytes()
    if sha256(data).hexdigest() != SOURCE_SHA256:
        raise ValueError("Expected the archived version of the Questrel list.")
    scores = {}
    for line in data.split(b"\n")[:583228]:
        m = re.fullmatch(rb"([a-z]{23});([0-9]+)", line.rstrip())
        if m:
            scores.setdefault(m[1].decode("ascii"), int(m[2]))
    ordered = sorted(scores, key=lambda word: -scores[word])
    # Keep the last spelling at the first position for each signature.
    words = list({tuple(sorted(w)): w for w in ordered}.values())
    if len(ordered) != 56 or len(words) != 55:
        raise ValueError("Unexpected candidate count.")
    words.extend(("reinstitutionalisations", "deinstitutionalisations"))
    return words


def exclusions(vectors):
    # Eleven omitted words must have the parity of the whole pool.
    # Always retain the final two words. Split each sorted omission tuple
    # after its fifth member. Fix the first member of the second half so
    # that only eligible first halves have to be stored.
    masks = [sum((v % 2) << i for i, v in enumerate(row)) for row in vectors]
    total = 0
    for mask in masks:
        total ^= mask
    for i in range(5, 50):
        table = defaultdict(list)
        for a, b, c, d, e in combinations(range(i), 5):
            key = total ^ masks[a] ^ masks[b] ^ masks[c] ^ masks[d] ^ masks[e]
            table[key].append((a, b, c, d, e))
        for j, k, l, m, n in combinations(range(i + 1, 55), 5):
            key = masks[i] ^ masks[j] ^ masks[k] ^ masks[l] ^ masks[m] ^ masks[n]
            for prefix in table.get(key, ()):
                yield prefix + (i, j, k, l, m, n)


def splits(words, vectors, omissions):
    ids = [i for i in range(len(words)) if i not in omissions]
    totals = [sum(column) for column in zip(*(vectors[i] for i in ids))]
    if any(count % 2 for count in totals):
        return
    matrix = [
        [2 * (i == j) for j in range(46)] + [100 * x for x in vectors[v]] + [0]
        for i, v in enumerate(ids)
    ]
    matrix.append([-1] * 46 + [-100 * (x // 2) for x in totals] + [2])
    # LLL is a heuristic here. Failure to find a split proves nothing.
    for row in fmpz_mat(matrix).lll(delta=0.97).tolist():
        if abs(row[-1]) != 2 or any(row[46:-1]) or any(abs(x) != 1 for x in row[:46]):
            continue
        left = [words[i] for i, x in zip(ids, row) if x == 1]
        right = [words[i] for i, x in zip(ids, row) if x == -1]
        if len(left) == len(right) == 23 and Counter("".join(left)) == Counter("".join(right)):
            yield left, right


def fill(rows, cols):
    model = cp_model.CpModel()
    by_row, by_col = defaultdict(list), defaultdict(list)
    cells = []
    for i, row in enumerate(rows):
        cells.append([])
        for j, col in enumerate(cols):
            cell = {ch: model.new_bool_var("") for ch in sorted(set(row) & set(col))}
            model.add_exactly_one(cell.values())
            for ch, var in cell.items():
                by_row[i, ch].append(var)
                by_col[j, ch].append(var)
            cells[-1].append(cell)
    for words, groups in ((rows, by_row), (cols, by_col)):
        for i, word in enumerate(words):
            for ch, count in Counter(word).items():
                model.add(sum(groups[i, ch]) == count)
    solver = cp_model.CpSolver()
    solver.parameters.num_workers = 1
    solver.parameters.max_time_in_seconds = 20
    if solver.solve(model) not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return None
    return ["".join(next(ch for ch, v in cell.items() if solver.value(v)) for cell in line)
            for line in cells]


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("wordlist", type=Path)
    parser.add_argument("--scan", action="store_true")
    args = parser.parse_args()
    words = pool(args.wordlist)
    letters = sorted(set("".join(words)))
    vectors = [[w.count(c) for c in letters] for w in words]
    choices = exclusions(vectors) if args.scan else [OMIT]
    for rank, omitted in enumerate(choices, 1):
        for rows, cols in splits(words, vectors, omitted):
            grid = fill(rows, cols)
            if grid:
                if not (len(set(tuple(sorted(w)) for w in rows + cols)) == 46
                        and all(sorted(w) == sorted(line) for w, line in zip(rows, grid))
                        and all(sorted(w) == sorted(line) for w, line in zip(cols, zip(*grid)))):
                    raise ValueError("Grid verification failed.")
                print("Tested", rank, "parity choices. Omitted indices", omitted)
                for triple in zip(grid, rows, cols):
                    print(*triple)
                return
    raise SystemExit("No grid found by this search.")


if __name__ == "__main__":
    main()
