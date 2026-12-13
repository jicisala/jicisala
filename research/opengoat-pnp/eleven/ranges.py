from pathlib import Path
from itertools import combinations
import json
from parity import divisions, project
from same import marked, screen
from ranks import check
import three


def budgets(q):
    """Possible blue counts under elementary incidence bounds when W=3."""
    W,U = q[26],q[24]
    check(W==3 and q[19]==0)
    H = (0,1,2)
    blues = range(6)
    rest = [t for t in combinations(blues,3) if t!=H]
    n1,n3 = q[5]-q[18],q[9]-q[22]
    for L in combinations(rest,n1):
        for T in combinations([t for t in rest if t not in L],n3):
            odd = (H,)+L+T
            c = [sum(v in t for t in odd) for v in blues]
            if sum(x%3 for x in c)>W:
                continue
            d0 = [sum(sum(v in t and u in t for t in odd)%3
                      for u in blues if u!=v) for v in blues]
            R = [35+10*sum(v in t for t in L)+7*sum(v in t for t in T)
                 -11*(v in H) for v in blues]
            for E in combinations(blues,2):
                partial = {(0,0,0)}
                for v in blues:
                    choices = []
                    for a in range(c[v]%3,W+1,3):
                        for d in range(d0[v],9+W+1,3):
                            r = 2*a+50-2*d-R[v]+45*(v in E)
                            if r<0 or r%3:
                                continue
                            low = r//3
                            for z in range(11-a):
                                u = low-z
                                if 0<=u<=25-U and 0<=d-u<=9+W-(25-U):
                                    choices.append((a,d,z))
                    partial = {(i+a,j+d,k+z) for i,j,k in partial
                               for a,d,z in choices
                               if i+a<=W and j+d<=2*(9+W) and k+z<=U}
                    if not partial:
                        break
                if (W,2*(9+W),U) in partial:
                    return True
    return False


def verify():
    three.verify()
    data = json.loads(Path(__file__).with_suffix('.json').read_bytes())
    q = (1,0,2,0,17,3,1,0,0,9,0,25,0,66,44,0,0)
    rows = list(divisions(q))
    check(len(rows)==49)
    rows = project(rows,data['split'],-2)
    check(len(rows)==29)
    A,b,m,V,K = marked((2,5,4),(0,1,0),0,[(0,0)])
    rows = screen([r+(1,0) for r in rows],(A,b,m,V,K[:32]),
                  'blue',data,(29,25))
    check(all(r[17]<=2 for r in rows))
    out = []
    for r in rows:
        n,W = r[17],r[26]
        if W<3*n:
            continue
        check(r[19]==0 and n<=1 and W>=3)
        if W==3:
            check(not budgets(r))
            continue
        out.append(r[:30])
    print('Remaining divisions',len(out))
    counts = sorted({12+2*(r[17]+r[26]) for r in out})
    print('Triple parity errors',counts)
    check(counts==[24,26,30,32,36,38,42,48,54])
    return out


if __name__=='__main__':
    verify()
