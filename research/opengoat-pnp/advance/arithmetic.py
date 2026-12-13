"""Verify finite arithmetic in even16.md, using integers only."""
from math import comb


def check(ok):
    if not ok:
        raise ArithmeticError("central calculation failed")


def main():
    upper = sum(comb(512,j)*3**j for j in range(17))
    print("Value bound on first upper row",upper)
    check(upper < 64**21)
    for m in (6,8,10,12,14,16):
        for i in range(m):
            gap = 2*m-2*i
            if gap%6:
                continue
            for z in (1,3,7,15,31):
                if gap*z%63==0:
                    check(gap==18 and z==7 and 7*(i+1)<63)
        for t in range(-2,(m-1)//6+1):
            for v in range(-2,21):
                if (t+2*v)%63==0:
                    check(t==-2*v and t in (-2,0,2))
        diffs = {64**v-64**t for t in range(23) for v in range(23)}
        possible = [(x,y) for x in range(m+1) for y in range(m+1-x)
                    if (x-64*y)*(64**3-1) in diffs]
        check(possible==[(0,0),(0,1),(1,0)])
        print("m, (x,y)",m,possible)
    check([i.bit_count() for i in (447,446,444)]==[8,7,6])
    check(sum([4,8,16,32,128,256])==444)
    print("All checks passed.")


if __name__=="__main__":
    main()
