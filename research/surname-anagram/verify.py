"""Check Presson's category anagram and optionally solve it over surname lists.

Python 3.9+, standard library. Run without arguments for three examples.
For exhaustive checks pass a names-only text file, dist.all.last, or a
Census-style CSV file whose first two columns are name and rank.
"""

from collections import Counter
from hashlib import sha256
from itertools import product
from pathlib import Path
import csv
import sys

TARGET = "aaaaaccdddeeeehhhillmmnnoorssstu"
EXAMPLES = [
    ("machado", "cadenhead", "shellito"),
    ("camacho", "hollenshead", "taddei"),
]
CATEGORY = "surnames"
REST = Counter(TARGET) - Counter(CATEGORY)
DIGITS = {letter: 16**i for i, letter in enumerate(sorted(REST))}


def check(condition, message):
    if not condition:
        raise ValueError(message)


def verify(triple):
    check(len(triple) == len(set(triple)) == 3, "Need three distinct names")
    check(Counter(CATEGORY + "".join(triple)) == Counter(TARGET), "Incorrect letters")


def solve(names):
    # No digit of a sum of three candidate signatures exceeds 3 * 4.
    # Hence base 16 addition is coordinatewise, without carries.
    target = sum(DIGITS[c] * n for c, n in REST.items())
    buckets = {}
    for name in names:
        if not name or not set(name) <= REST.keys() or Counter(name) - REST:
            continue
        key = sum(DIGITS[c] for c in name)
        buckets.setdefault(key, []).append(name)
    keys = sorted(buckets)
    for i, x in enumerate(keys):
        for j in range(i, len(keys)):
            y = keys[j]
            z = target - x - y
            if z < y:
                break
            if z not in buckets:
                continue
            for a, b, c in product(buckets[x], buckets[y], buckets[z]):
                if (x == y and a >= b) or (y == z and b >= c):
                    continue
                triple = tuple(sorted((a, b, c)))
                verify(triple)
                yield triple


def by_deletion(names):
    # An independent search based on string deletion and length ordering.
    def remove(word, available):
        for c in word:
            if c not in available:
                return None
            available = available.replace(c, "", 1)
        return available

    need = remove(CATEGORY, "".join(sorted(TARGET)))
    groups = {}
    for word in names:
        if remove(word, need) is not None:
            groups.setdefault("".join(sorted(word)), []).append(word)
    results = set()
    for a in groups:
        if 3 * len(a) > len(need):
            continue
        left = remove(a, need)
        for b in groups:
            if len(b) < len(a) or 2 * len(b) > len(left):
                continue
            c = remove(b, left)
            if c in groups:
                for t in product(groups[a], groups[b], groups[c]):
                    if len(set(t)) == 3:
                        results.add(tuple(sorted(t)))
    return results


def load(path):
    lines = path.read_bytes().decode("utf-8-sig").splitlines()
    if lines[0].lower().startswith("name,"):
        rows = list(csv.reader(lines))[1:]
        return {r[0].lower(): int(r[1]) for r in rows if r[0].isalpha()}
    return {r.split()[0].lower(): i for i, r in enumerate(lines, 1) if r.strip()}


def main():
    nouns = ("nouns", "academies", "headaches", "thralldom")
    check(Counter("".join(nouns)) == Counter(TARGET), "Noun solution failed")
    print("Exact letters:", *nouns)
    for triple in EXAMPLES:
        verify(triple)
        print("Exact letters:", CATEGORY, *triple)
    all_sets = []
    for arg in sys.argv[1:]:
        names = load(Path(arg))
        print(len(names), "names, ordered lowercase names with LF, SHA-256:")
        print(sha256("".join(w + "\n" for w in names).encode()).hexdigest())
        results = list(solve(names))
        unique = set(results)
        check(len(results) == len(unique), "Duplicate result")
        check(unique == by_deletion(names), "Independent search disagrees")
        all_sets.append(unique)
        print("Distinct unordered triples:", len(results))
        for triple in EXAMPLES:
            print(triple, "present:", tuple(sorted(triple)) in unique)
        if results:
            best = min(max(names[n] for n in t) for t in results)
            print("Smallest worst rank:", best)
            for t in results:
                if max(names[n] for n in t) == best:
                    print("  ", [(n, names[n]) for n in t])
    if len(all_sets) > 1:
        print("Intersection:", len(set.intersection(*all_sets)))
        print("Union:", len(set.union(*all_sets)))


if __name__ == "__main__":
    main()
