# Published by 宋尚儒 (Shangru Song). Proof and code by OpenAI Codex.
"""Population certificates excluding inventories 40 and 45."""
import json
from pathlib import Path
import blueeven as be
from flowproof import pred, require, system
from fourth2 import case
from quiet2 import Q, RED, S, BLUE, inventories, join, blue_extensions

def model(j, stage):
    # Initial blue blocks designate the pair E.
    split = stage>=2
    sizes = (1,1,7,1,1) if split else (2,7,1,1)
    colors = (0,)*(len(sizes)-2)+(1,1)
    rows, rhs, m, states = system(2,'custom',(sizes,colors,7),True)
    low = case(j)
    def keep(t,x,y):
        k=sum(t)
        a=sum(t[-2:])
        at=sum(t[:-3])
        if k==2:
            if a:
                return (x,y)==(a,5-a)
            return (x,y) in ((0,5),(2,1))
        if k==3:
            if not low.get(((a,3-a),x,y)):
                return False
            if t[-2:]==(1,0):
                return (x,y) in ((1,4),(3,0))
            if t[-2:]==(0,1):
                return (x,y)==(0,7) if at==2 else (x,y) in ((0,1),(1,4),(2,3))
        if k==4:
            if a==2:
                return (x,y) in Q and (at!=2 or pred(4,x,y)==1)
            if t[-2:]==(1,0):
                return pred(4,x,y)!=2
        return True
    ix = [k for k,v in enumerate(states) if keep(*v)]
    fields = [(t,x,y,sum(t),sum(t[-2:]),sum(t[:-3])) for k in ix for t,x,y in [states[k]]]
    rows = [[row[k] for k in ix] for row in rows]
    fixed = []
    def add(test,target):
        fixed.append([int(test(t,x,y,k,a,d)) for t,x,y,k,a,d in fields])
        values.append(target)
    values = []
    add(lambda t,x,y,k,a,d:k==2 and (x,y)==(2,1),3)
    for (u,X,Y),n in low.items():
        if u==(0,3) and n:
            add(lambda t,x,y,k,a,d:k==3 and a==0 and (x,y)==(X,Y),n)
    add(lambda t,x,y,k,a,d:k==3 and a==2 and (x,y)==(0,1),1)
    for color,counts in enumerate(RED):
        for (X,Y),n in zip(S,counts,strict=True):
            if n:
                add(lambda t,x,y,k,a,d:k==3 and a==1 and t[-2+color] and (x,y)==(X,Y),n)
    for blue in sorted(set(t[:-2]for t,x,y,k,a,d in fields if k==3 and not a)):
        add(lambda t,x,y,k,a,d:
            int(t[:-2]==blue)*(int(t[-2:]==(1,0)and pred(4,x,y)==1)
                              -int(a==0 and x%2)),0)

    def profile(weight):
        mat = [[int(k==4 and a==2 and (x,y)==v)*weight(t,d)
                for t,x,y,k,a,d in fields] for v in Q]
        for test in [
            lambda t,x,y,k,a:k==3 and a==2 and (x,y)==(0,1),
            lambda t,x,y,k,a:k==2 and (x,y)==(2,1),
            lambda t,x,y,k,a:k==3 and a==1 and (x,y)==(0,1),
            lambda t,x,y,k,a:k==3 and a==1 and (x,y)==(3,0),
            lambda t,x,y,k,a:k==3 and a==1 and x%2==0]:
            mat.append([int(test(t,x,y,k,a))*weight(t,d) for t,x,y,k,a,d in fields])
        return mat

    ext = profile(lambda t,d:1)[:len(Q)]
    if stage>=1:
        ext += profile(lambda t,d:d)
        ext += profile(lambda t,d:int(d==2))[:len(Q)]
        ext.append([int(k==2 and d==2 and (x,y)==(2,1)) for t,x,y,k,a,d in fields])
    if stage>=2:
        ext += profile(lambda t,d:t[0])
    if stage>=3:
        for mask in (0,1,2):
            ext += [[int(k==3 and not a and (x,y)==state and
                         (t[mask] if mask<2 else d==2))
                     for t,x,y,k,a,d in fields] for state in BLUE]
    return ext+fixed+rows,[0]*len(ext)+values+rhs,len(ext)+len(fixed)+m,len(ext)

def screen(j,stage,pool,cuts):
    rows,b,m,n=model(j,stage)
    require(all(len(v)==n for v in pool))
    size=len(pool)
    for cut in cuts:
        weights=be.expand(cut,len(rows))
        require(min(weights[m:])>=0)
        total=[0]*len(rows[0])
        for k,x in cut:
            total=[a+x*r for a,r in zip(total,rows[k],strict=True)]
        gap=be.dot(weights,b)-1024*min(total)
        pool=[v for v in pool if gap+be.dot(weights[:n],v)>=0]
    print(j,stage,size,len(cuts),len(pool))
    return pool

def verify():
    data=json.loads(Path(__file__).with_suffix('.json').read_text())
    base=list(inventories())
    require(len(base)==57)
    for j in (40,45):
        cuts=data[str(j)]
        left=screen(j,0,base,cuts[0])
        if j==45:
            choices={}
            for v in left:
                choices.update(join(v))
            combined=screen(j,1,list(choices),cuts[1])
            divided=[row+u for row in combined for u in sorted(choices[row])]
            left=screen(j,2,divided,cuts[2])
            extended=[v for row in left for v in blue_extensions(j,row)]
            left=screen(j,3,extended,cuts[3])
        require(not left)

if __name__=='__main__':
    verify()
