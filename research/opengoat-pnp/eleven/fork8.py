"""Locate the high mixed triple with one red in the eight-red case."""
from itertools import product
import json
from pathlib import Path

import crown8
import red8 as r
from red8 import check, MIX


def single():
    A,b,m,V,K = crown8.system('columns',1)
    K += [[int(sum(s)==3 and s[1] and s[j]==0 and sum(s[3:])==2 and (x,y)==z)
           for s,x,y in V] for j in range(3,6) for z in MIX]
    return A,b,m,V,K


def choices(q):
    for p in product(*(tuple(j for j,v in enumerate(q[k:k+6]) if v) for k in (54,72,90))):
        yield q+sum((r.eight56.unit(j)[:6] for j in p),())


def refined(stage):
    P = (2,1,1,4,1,1,1) if stage=='outside' else (1,1,1,5,1,1,1)
    A,b,m,V = r.eight56.system(P,(1,1,1,1,0,0,0))
    _,_,_,U,T = crown8.system('columns',1)
    h = {v:j for j,v in enumerate(U)}
    def shrink(s):
        if stage=='outside':
            return (s[0],s[1],s[2]+s[3],*s[4:])
        return (s[0]+s[1],*s[2:])
    idx = [h[(shrink(s),x,y)] for s,x,y in V]
    K = [[row[j] for j in idx] for row in T]
    if stage=='outside':
        K.append([int(s==(0,0,1,0,0,1,1) and (x,y)==(3,6)) for s,x,y in V])
    else:
        K.append([int(s==(1,0,0,0,0,1,1) and (x,y)==(3,6)) for s,x,y in V])
        K.append([int(s[0] and sum(s)==2 and (x,y)==(0,1)) for s,x,y in V])
        if stage=='opposite':
            K.append([int(s==(0,1,0,0,0,1,1) and x==1) for s,x,y in V])
            K.append([int(s[2]==1 and sum(s)==2 and (x,y)==(0,1)) for s,x,y in V])
    return A,b,m,V,K


def run(W):
    check(all(z[59]==1 and z[77]==z[95]==0 for z in W))
    Q = [v for z in W for v in choices(z) if v[107]]
    Q = r.screen('single',single(),Q)
    check(not Q)
    check(not r.screen('outside',refined('outside'),[z+(1,) for z in W]))
    D = [z+(1,t) for z in W for t in range(z[32]+1)]
    D = r.screen('ends',refined('ends'),D)
    check(all(z[24:30]==(0,0,11,12,0,1) for z in D))
    U = [z+(x,a) for z in D for x in range(1+bool(z[56])) for a in range(3)]
    U = r.screen('opposite',refined('opposite'),U)
    check(all(z[-1] in (1,2) for z in U))
    print('Remaining allocations and cases',len({z[:102] for z in U}),len({z[:47] for z in U}))
    return U


def main():
    W = crown8.main()
    r.DATA.update(json.loads(Path(__file__).with_suffix('.json').read_bytes()))
    return run(W)


if __name__=='__main__':
    main()
