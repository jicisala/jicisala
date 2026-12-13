"""Check the deletion and exchange bounds for caps 21 and 23."""
from math import gcd


def test(a):
    remaining = []
    for p in range(a+1):
        if (p-a)%3 or (2**p+2**(a-p)-1-2**a)%63:
            continue
        c = [2**(a-j)-2**j for j in range(p+1)]
        possible = {p}
        upper = {}
        for i in range(p-1,-1,-1):
            v_range = range(a-i+1) if i+1 in possible else (0,)
            upper[i] = {u for u in range(1,i+2)
                        if any((u*c[i]+(v-w)*c[i+1])%63==0
                               for v in v_range for w in (0,1))}
            if upper[i]:
                possible.add(i)
        print("a, p, least passing red count",a,p,min(possible))
        if p==0:
            if a!=21:
                raise ValueError("unexpected zero red case")
            continue
        if 0 in possible:
            raise ValueError("blue flip")
        if p<a:
            continue
        for i in sorted(possible):
            if 2*i>a:
                break
            modulus = 63//gcd(c[i],63)
            n = a-i
            largest = (n+1)//modulus*modulus
            if largest==0 or n*(min(upper[i])-1)>i*(largest-1):
                continue
            remaining.append((i,modulus,largest,sorted(upper[i])))
    print("remaining",remaining)
    if remaining!=[((a-3)//2,9,9,[7,9])]:
        raise ValueError("unexpected exchange case")


if __name__=="__main__":
    for a in (21,23):
        test(a)
