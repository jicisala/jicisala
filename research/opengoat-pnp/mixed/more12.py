"""Additional exact projections for twelve coordinates with pair agreement."""
from twelve import SCALE, system, certificate
from pathlib import Path
import json


def cube(a,p,prefix,mark=(0,0),keep=lambda s,x,y: True):
    A,B,tags = system(a,p,L=2,prefix=prefix,mark=mark,labels=True)
    I = [j for j,w in enumerate(tags) if keep(*w)]
    return [[row[j] for j in I] for row in A],B,[tags[j] for j in I]


def test(name, cube_data, limit=0, cost=lambda s,x,y: 0, extra=()):
    A,B,tags = cube_data
    for f,v in extra:
        A = A+[[int(f(*w)) for w in tags]]
        B = B+[v]
    return name,A,B,[int(cost(*w)) for w in tags],limit


def preliminary(a,p,stop):
    for k in range(stop+1):
        yield test(f'{p} k{k}',cube(a,p,k-1),1,
                   lambda s,x,y:sum(s)==k and x+y!=a)


def cases():
    for p in (8,11):
        yield test(f'{p} full',cube(5,p,-1,keep=lambda s,x,y:sum(s)>0 or y==11))
        yield test(f'{p} single',cube(5,p,0),2,lambda s,x,y:sum(s)==1 and x+y!=5)
        yield test(f'{p} blue',cube(5,p,0,(0,1),lambda s,x,y:s!=(0,1,0,0) or y==11))
        def unique(s,x,y):
            return sum(s)!=1 or y==5-x+6*s[0]
        def heavy(s,x,y):
            return sum(s)==2 and y==10 and s[0]==1
        U = cube(5,p,0,(1,0),unique)
        if p==8:
            yield test('8 lower',U,-2,lambda *w:-heavy(*w))
            H = cube(5,p,0,(1,1),lambda s,x,y:unique(s,x,y)
                     and (s!=(1,1,0,0) or y==10))
            yield test('8 upper',H,3,heavy)
        else:
            def spokes(s,x,y):
                return sum(s)==2 and s[0]==1 and x+y!=5
            def others(s,x,y):
                return sum(s)==2 and s[0]==0 and x+y!=5
            yield test('11 spokes',U,-10,lambda *w:-spokes(*w))
            yield test('11 rest lower',U,-1,lambda *w:-others(*w))
            yield test('11 rest upper',U,3,others)
            yield test('11 unique',U,extra=[(spokes,11),(others,2)])
        yield test(f'{p} pairs',cube(5,p,1),1,lambda s,x,y:sum(s)==2 and x+y!=5)
        yield test(f'{p} end',cube(5,p,2))

    yield from preliminary(6,3,0)
    for m in [0,1]:
        yield test(f'3 single {m}',cube(6,3,0,(m,1-m),
                   lambda s,x,y:s!=(m,1-m,0,0) or x+y!=6))
    yield test('3 pairs',cube(6,3,1),3,lambda s,x,y:sum(s)==2 and x+y!=6)
    yield test('3 red',cube(6,3,1,(2,0),
               lambda s,x,y:s!=(2,0,0,0) or y==10))
    yield test('3 end',cube(6,3,2))
    def edge(s,x,y):
        return sum(s)==2 and y==0
    for m in [2,3]:
        V = cube(6,3,1,(0,m),lambda s,x,y:sum(s)!=2 or x+y==6
                 or (s[1]==2 and y==0))
        yield test(f'3 span {m}',V,extra=[(edge,m-1)])
    def disjoint(s,x,y):
        if sum(s)!=2:
            return True
        if s[1]==2:
            return y==0
        return x+y==6 or (not s[1] and y==0)
    yield test('3 disjoint',cube(6,3,1,(0,2),disjoint),extra=[(edge,2)])


if __name__ == '__main__':
    D = json.loads(Path(__file__).with_suffix('.json').read_text())
    for name,A,B,c,limit in cases():
        n = certificate(A,B,c,D[name])
        if n>=limit*SCALE:
            raise ValueError(name)
        print(name,n,'<',limit*SCALE)
