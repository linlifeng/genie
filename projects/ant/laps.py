"""Laps of the small counterexamples (data: nasqret/langton data/boards.json, not in this repo).
    python3 laps.py path/to/boards.json
The ant sets a new eastmost record twice per lap (10 steps apart); the gaps between
records give lap lengths. Groups starts whose last 40 gaps are identical (same late history)."""
import json,sys
DIRS=[(0,1),(1,0),(0,-1),(-1,0)]
def rec(black,ant,h,n=1_000_000):
    bl=set(map(tuple,black)); x,y=ant; mx=x; times=[]
    for t in range(n):
        if (x,y) in bl: bl.discard((x,y)); h=(h-1)%4
        else: bl.add((x,y)); h=(h+1)%4
        dx,dy=DIRS[h]; x+=dx; y+=dy
        if x>mx: mx=x; times.append((t,x))
    return times
b=json.load(open(sys.argv[1]))['boards']
for B in sorted(b,key=lambda x:x['count'])[:14]:
    T=rec(B['black'],B['ant'],B['heading'])
    late=[t for t,x in T][-8:]
    gaps=[late[i+1]-late[i] for i in range(len(late)-1)]
    xs=[x for t,x in T][-8:]
    print(f"{B['id']:>4} east record steps apart {gaps}  record grows by {[xs[i+1]-xs[i] for i in range(len(xs)-1)]}")
from collections import defaultdict
g=defaultdict(list); off={}
for B in sorted(b,key=lambda x:x['count'])[:14]:
    T=[t for t,x in rec(B['black'],B['ant'],B['heading'])]
    gaps=tuple(T[i+1]-T[i] for i in range(len(T)-40,len(T)-1))
    g[gaps].append((B['id'],T[-1]))
print("families by identical last 40 east-record gaps:")
for k,v in g.items(): print("  ",v, " two-lap sums:", [k[i]+k[i+1]+k[i+2]+k[i+3] for i in range(len(k)-8,len(k)-3,4)][:2])
