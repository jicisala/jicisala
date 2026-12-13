"""An obstruction to a blue (3,8) triple extending the (2,7) pair."""
import json
from pathlib import Path
from parity import base, bound, SCALE
from ranks import check


def verify():
    # The blocks are D, H minus D, the other blues, and all reds.
    A,b,m,states = base((2,1,3,5),(0,0,0,1))
    pairs = [[int(sum(s)==2 and s[3]==i and (x,y)==(2-i,t))
              for s,x,y in states] for i in (0,2) for t in (1,7)]
    cost = [int((s==(2,1,0,0) and (x,y)==(3,8)) or
                (s==(2,0,0,0) and (x,y)==(2,7))) for s,x,y in states]
    w = json.loads(Path(__file__).with_suffix('.json').read_bytes())
    upper = bound(pairs+A,[1,1,0,0]+b,m+4,w,cost)
    print('blue pair and triple',upper,'/',SCALE)
    check(upper<2*SCALE)


if __name__=='__main__':
    verify()
