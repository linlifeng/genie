"""Entry 035 open time: how rare are nine-square starts that never build a highway?
2,000 random 9-square starts in an 8x14 box around the ant (seed 20270102); those with no
highway by 50k steps are run to 2M. Usage: python3 035-rare.py 9 2000"""
import random,sys
DIRS=[(0,1),(1,0),(0,-1),(-1,0)]
def hw(bl,n=50000,w=3000):
    bl=set(bl);x=y=0;h=0;tr=bytearray(n)
    for t in range(n):
        if (x,y) in bl: bl.discard((x,y));h=(h-1)%4
        else: bl.add((x,y));h=(h+1)%4;tr[t]=1
        dx,dy=DIRS[h];x+=dx;y+=dy
    return tr[n-w:]==tr[n-w-104:n-104]
rng=random.Random(int(sys.argv[3]) if len(sys.argv)>3 else 20270102)
cells=[(x,y) for x in range(-4,4) for y in range(-7,7)]
K=int(sys.argv[1]); N=int(sys.argv[2]); miss=[]
for i in range(N):
    s=rng.sample(cells,9)
    if not hw(s): miss.append(s)
print(N,"random 9-square starts in an 8x14 box around the ant: no highway by 50k steps:",len(miss))
for s in miss[:5]: print(" ",sorted(s))
import math
def long(bl,n=2_000_000,w=20000):
    bl=set(bl);x=y=0;h=0;tr=bytearray(n);lo=hi=0;W=[]
    for t in range(n):
        if (x,y) in bl: bl.discard((x,y));h=(h-1)%4
        else: bl.add((x,y));h=(h+1)%4;tr[t]=1
        dx,dy=DIRS[h];x+=dx;y+=dy
        if x<lo:lo=x
        if x>hi:hi=x
        if t+1 in (n//4,n): W.append(hi-lo+1)
    per=tr[n-w:]==tr[n-w-104:n-104]
    return per,W
for s in miss:
    per,W=long(s); print("  highway by 2M:",per,"width",W, "exponent %.2f"%(math.log(W[1]/W[0])/math.log(4)))
