"""Verify the three-pair parity counts for the two- and eight-red branches."""
import json
from pathlib import Path

def check(ok):
    if not ok:
        raise ArithmeticError("incorrect count")

def verify():
    data = json.loads(Path(__file__).with_name("three2.json").read_bytes())
    minima = []
    check([len(d["remaining"]) for d in data] == [8,5,50])
    for row in data:
        sums = [sum(q[i] for i in (2,3,6,7,8,9,10,15,16,17))
                for q in row["remaining"]]
        minima.append(min(sums))
    print("Two-red lower bounds", minima)
    check(minima == [37,46,31])

    # Consequences of crown8.md and fork8.md, in the order of ranks.md.
    mono = (1,1,6,9,1,39,0)
    mixed = (11,1,27,66,0,3)
    abb = (0,0,11,12,0,1)
    aab = tuple(x-y for x,y in zip(mixed,abb))
    n = mono[0] + mono[3] + mono[4]   # BBB is (1,6)
    s = 1
    w = aab[2]+aab[4]+aab[5]
    d = abb[0]+abb[1]+abb[3]
    check((n,s,w,d)==(11,1,18,12))
    print("Eight-red parity changes",n+s+w+d)

if __name__ == "__main__":
    verify()
