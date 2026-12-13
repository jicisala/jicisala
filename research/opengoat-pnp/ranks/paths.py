"""Check the height estimate and every possible arrow from paths.md."""
from math import comb

height = sum(comb(2048,j)*3**j for j in range(33))
assert height < 2**285 < 64**48
assert 33 < 64
print("height bound",height)
arrows = [(u,v) for u in range(-5,6) for v in range(-5,48)
          if (u+2*v)%63 == 0 and (u or v)]
print("arrows",arrows)
assert len(arrows)==len(dict(arrows))==len({v for _,v in arrows})==10
for u,_ in arrows:
    chain = set()
    while u in dict(arrows):
        assert u not in chain
        chain.add(u)
        u = dict(arrows)[u]
print("No directed cycles")
assert sum(comb(2312,j)*3**j for j in range(35)) < 64**52
assert [(u,v) for u in range(-5,6) for v in range(-5,52)
        if (u+2*v)%63 == 0 and (u or v)] == arrows
assert 69*64//63 <= 71 and 64*64//63 == 65
assert [(x,y) for x in range(66) for y in range(66-x)
        if x+y>1 and 64*x-y in (-1,0,64)] == [(1,64)]
print("Degrees 66, 68 and 70 checked at the arithmetic boundaries")
