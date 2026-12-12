"""Usage: python verify.py CSW24.txt. Standard library only."""
from hashlib import sha256
from itertools import combinations, permutations
from pathlib import Path
from string import ascii_uppercase as ABC
import sys

grid = "HLSZY" "KDRCG" "MWBJE" "XNFQI" "PTVUO"
words = sorted(Path(sys.argv[1]).read_text(encoding="utf-8-sig").upper().split())
digest = sha256("\n".join(words).encode()).hexdigest()
if digest != "7d8c3a9ae8285f4c8bfa6b30fe3f08a1946985111cd316b5f8dfa0d91fa77461":
    raise ValueError("Different dictionary: " + digest)
if sorted(grid) != list(ABC[1:]):
    raise ValueError("Expected B through Z once each")
pos = {c: divmod(i, 5) for i, c in enumerate(grid)}


def adjacent(a, b):
    if a not in pos or b not in pos:
        return False
    r, c = pos[a]
    s, d = pos[b]
    return max(abs(r-s), abs(c-d)) == 1


found = [w for w in words if all(map(adjacent, w, w[1:]))]
print(len(words), "words checked. All matches:", found)
if found != ["IO", "OI", "OU", "QI"]:
    raise ValueError("Unexpected matches")

# Every permutation of any two or three cells in a 2 x 2 is a legal path.
short = {w for w in words if len(w) in (2, 3)}
for pivot, excluded, expected in [("A", "", []), ("O", "A", ["COQV"]), ("E", "ACQV", [])]:
    available = sorted(set(ABC) - set(excluded + pivot))
    possible = []
    for trio in combinations(available, 3):
        group = (pivot,) + trio
        if not any("".join(p) in short for n in (2, 3) for p in permutations(group, n)):
            possible.append("".join(sorted(group)))
    print("Pivot", pivot, "possible blocks", possible)
    if possible != expected:
        raise ValueError("Unexpected block")
