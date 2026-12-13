"""Necessary profiles for three wrong pairs, five red singletons."""
import json
from pathlib import Path
from itertools import combinations_with_replacement
from parity import project
from ranks import check, inventories


def verify():
    rows = []
    for indices in combinations_with_replacement(range(4),3):
        q = tuple(indices.count(i) for i in range(4))
        if q[1]+q[3]!=1:
            rows.extend(q+counts for counts in inventories(q))
    check(len(rows)==236)
    weights = json.loads(Path(__file__).with_suffix('.json').read_bytes())
    for i,n in [(-1,27),(0,5)]:
        rows = project(rows,weights[str(i)],i)
        print(i,len(rows))
        check(len(rows)==n)
    check({r[:4] for r in rows}=={(1,0,2,0)})
    check({r[4:] for r in rows}==
          {(13+2*j,3,1,0,0,13-2*j,0,25,0,80-7*j,30+7*j,0,0)
           for j in range(5)})
    print('All remaining profiles have two or three pairs with y=1.')


if __name__=='__main__':
    verify()
