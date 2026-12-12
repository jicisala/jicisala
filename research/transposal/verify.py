"""Independent checks of the grids and the two counterexamples. Python 3.9+.

All checks are offline. The grades are recorded observations, not inferred
from spelling. See the README for live links to the archive's Word Check.
"""
from collections import Counter
from itertools import combinations
from pathlib import Path
import json


def require(condition, message):
    if not condition:
        raise ValueError(message)


def signature(line):
    return "".join(sorted(line))


def verify_board(key, board, grades):
    height, width = map(int, key.split("x"))
    grid, rows, cols = (board[k] for k in ("grid", "rows", "columns"))
    require(len(grid) == len(rows) == height, "wrong height")
    require(len(cols) == width and all(len(s) == width for s in grid), "wrong width")
    require(all(w.isascii() and w.isalpha() and w.islower() for w in grid+rows+cols),
            "invalid character")
    for name, lines, words in (("row", grid, rows), ("column", zip(*grid), cols)):
        for i, (line, word) in enumerate(zip(lines, words), 1):
            require(Counter(line) == Counter(word), f"{key}, {name} {i} != {word}")
    words = rows+cols
    require(len(set(map(signature, words))) == height+width, "anagram collision")
    require(all(grades[w] in (0, 1) for w in words), "outside recorded grade range")
    counts = Counter(grades[w] for w in words)
    print(f"{key}: {height*width} cells, {len(words)} distinct signatures, "
          f"recorded grade 0/1 counts {counts[0]}/{counts[1]}")


def symmetric_completion(words):
    # These particular words have no repeated letters within a row.
    # Assign one common unused letter to each unordered pair of rows.
    # Each row then has exactly one remaining letter for its diagonal.
    edges = list(combinations(range(len(words)), 2))

    def visit(k, left):
        if k == len(edges):
            return True
        i, j = edges[k]
        for letter in sorted(left[i] & left[j]):
            other = left.copy()
            other[i] = other[i] - {letter}
            other[j] = other[j] - {letter}
            if visit(k+1, other):
                return True
        return False

    return visit(0, [set(w) for w in words])


def counterexample(words, grades, diagonal=None):
    n = len(words)
    require(len(set(map(signature, words))) == n, "duplicate signatures")
    require(all(len(w) == len(set(w)) == n and grades[w] == 0 for w in words),
            "examples must have n different letters and recorded grade 0")
    tests = 0
    for w in words:
        for k in range(1, n):
            for others in combinations([v for v in words if v != w], k):
                require(len(set(w) & set("".join(others))) >= k, "local test failed")
                tests += 1
    totals = Counter("".join(words))
    odd = {c for c, count in totals.items() if count % 2}
    if diagonal:
        require(len(diagonal) == n and all(c in w for c, w in zip(diagonal, words)),
                "diagonal uses an absent letter")
        require(odd == set(diagonal) and len(odd) == n, "wrong odd counts")
        require(min(totals.values()) >= 2, "private letter")
    else:
        require(len(odd) > n, "parity obstruction missing")
    require(not symmetric_completion(words), "symmetric completion exists")
    print(f"{', '.join(words)}: {tests} subset tests passed, no symmetric square")


if __name__ == "__main__":
    record = json.loads(Path(__file__).with_name("boards.json").read_text(encoding="utf-8"))
    grades = record["grades"]
    require(set(record["boards"]) == {"21x21", "22x22", "23x23", "22x23", "22x24"},
            "unexpected board set")
    for key, board in record["boards"].items():
        verify_board(key, board, grades)
    counterexample(["bat", "cab", "dab"], grades)
    counterexample(["laser", "arose", "wares", "bowel", "bowls"], grades, "rawlo")
