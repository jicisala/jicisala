"""Further filtering with a changed partner outside E."""
import json
from pathlib import Path

import partner8 as p
import red8 as r
from red8 import check


def run(S):
    Y = p.screen('Y0',p.model(0,0),[z for q in S for z in p.stars(q,0)])
    def rows(q):
        k = q[124]+1
        L = sum(q[129:132])
        check((k,L) in ((7,2),(9,0),(10,2)))
        check(q[102]==1 and q[34]==1)
        for z in p.points(q,0,Y):
            # Six neighbors require six more positive degrees.
            # The number of degrees not divisible by three is at most L.
            if z[-6]==6 and 2*k < 6+3*(6-L)+L:
                continue
            yield z
    D = p.screen('outer',p.model(0,2),[z for q in S for z in rows(q)])
    U = [q for q in S if any(z in D for z in rows(q))]
    for q in U:
        check(q[124]+1==7 and q[128]==8 and q[32]==0)
        check(p.T.crown8.states(4)[q[139:159].index(1)]==(4,7))
        check(q[129]==1)
    check({z[-6:] for z in D}=={(3,0,0,3,0,1),(4,0,1,2,0,1)})
    print('Full records, earlier records and allocations',
          len(U),len({q[:133] for q in U}),len({q[:102] for q in U}))
    check(len(U)==32 and len({q[:133] for q in U})==2 and len({q[:102] for q in U})==1)
    return U


if __name__=='__main__':
    S = p.main()
    r.DATA['outer'] = json.loads(Path(__file__).with_suffix('.json').read_bytes())
    run(S)

