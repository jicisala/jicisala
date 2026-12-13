"""Disjoint exceptional red pairs. Output for the six-blue-coordinate test."""
from functools import lru_cache
from pathlib import Path
import json
from same import splits, stars, marked, screen, join, check


@lru_cache(None)
def joint20():
    data = json.loads(Path(__file__).with_name('same.json').read_bytes())
    groups = [q for q in splits() if q[2]==2]
    check(len(groups)==10)
    model = marked((2,3,6),(1,1,0),2,[(0,0)])
    single = [q+(1,0)+s for q in groups for s in stars(q,2)]
    first = screen(single,model,'stage2',data,(551,80))
    model = marked((2,2,1,6),(1,1,1,0),2,[(0,0),(1,1)])
    data = json.loads(Path(__file__).with_suffix('.json').read_bytes())
    result = screen(list(join(first,2,False)),model,'disjoint',data,(438,86))
    check(len({r[:30] for r in result})==5)
    return tuple(result)


if __name__=='__main__':
    for q in sorted({r[:30] for r in joint20()}):
        print(q)
