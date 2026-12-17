"""Triple height restrictions at five reds, using integer weights."""
import json
from pathlib import Path
from parity import base
from ranks import check, inventories, PURE, MIX
import red8


def model(i, marked):
    if marked:
        P, C = (2,1,5-3*i,3+3*i), (i,i,1,0)
    else:
        P, C = (3,5-3*i,3+3*i), (i,1,0)
    A,b,m,V = base(P,C)
    K = [[int(sum(s)==2 and y==t) for s,x,y in V] for t in (1,7)]
    if marked:
        K += [[int(sum(s)==2 and s[0]==2 and y==7) for s,x,y in V],
              [int(sum(s)==3 and s[0]==2 and s[1]==1 and y==8) for s,x,y in V]]
    else:
        K += [[int(sum(s)==3 and s[0]==3 and y==8) for s,x,y in V],
              [int(sum(s)==2 and s[0]==2 and y==7) for s,x,y in V]]
    return A,b,m,V,K


def refine(triples):
    A,b,m,V,K = model(0,True)
    K += [[int(sum(s)==2 and s[2]==2 and y==1) for s,x,y in V],
          [int(sum(s)==2 and s[0]==1 and s[1]==1 and y==1) for s,x,y in V],
          [int(sum(s)==2 and s[0]==1 and s[3]==1 and y==1) for s,x,y in V]]
    if triples:
        K += [[int(sum(s)==3 and (x,y)==u) for s,x,y in V] for u in PURE+MIX]
    return A,b,m,V,K


def verify():
    red8.DATA.update(json.loads(Path(__file__).with_suffix('.json').read_bytes()))
    Z = [(a,b,1,c) for b in range(11) for a in range(11-b) for c in range(min(b,3)+1)]
    out = []
    for i in range(2):
        Y = red8.screen('place'+str(i), model(i,False), Z)
        check(all(1<=b<=5 and (c or b>=3+i) for a,b,t,c in Y))
        out.append(Y)
        U = [(a,b,1,1) for a,b,t,c in Y if b==1]
        W = red8.screen('unique'+str(i),model(i,True),U)
        check(all(i==0 and a in (3,4) for a,b,u,v in W))
    Z = [(h,1,1,1,r,a,b) for h in (3,4) for r in range(h+1)
         for a in range(min(2,h-r)+1) for b in range(h-r-a+1)]
    Y = red8.screen('incidence',refine(False),Z)
    check(all(v[4:] == (v[0]-1,0,1) for v in Y))
    W = []
    for h in (3,4):
        q = (1,1,h-1,0)
        for x in inventories(q):
            if x[6] and (x[9]+x[11]+x[12])%3==0:
                W.append((h,1,1,1,h-1,0,1)+x)
    check(len(W)==2312)
    check(not red8.screen('counts',refine(True),W))
    return out


if __name__=='__main__':
    verify()
    print('Every triple of complementary exponent eight requires two to five pairs of complementary exponent seven.')
