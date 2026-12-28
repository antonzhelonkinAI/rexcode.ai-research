"""Read-only check of the examples in Issue 03. Needs Python 3.10+ and no packages."""
import json
from collections import Counter
from itertools import combinations, product
from pathlib import Path

root=Path(__file__).resolve().parent
data=json.loads((root/'experiment.json').read_bytes())


def require(condition, label):
    if not condition:
        raise ValueError(label)


def points(key,n):
    p=set(map(tuple,data[key]))
    require(len(p)==len(data[key])==n and
            all(len(z)==2 and all(type(v) is int and 0<=v<75 for v in z) for z in p),key)
    return p


def triples(p):
    return [(a,b,c) for a,b,c in combinations(sorted(p),3)
            if (b[0]-a[0])*(c[1]-a[1])==(b[1]-a[1])*(c[0]-a[0])]


seed=points('seed',144)
answer=points('Samridh',150)
require(not triples(answer) and not triples(seed),'valid boards')
require(all(set(Counter(z[i] for z in answer).values())=={2} for i in (0,1)),'axes')
print('No violations in the 144-point seed or the published optimum of 150.')

s=set()
a=0
seq=data['recovered']
require(sorted(map(abs,seq))==list(range(1,38)),'signed encoding')
for b in seq:
    s.update({(37+a,37+b),(37-b,37+a),(37-a,37-b),(37+b,37-a)})
    a=abs(b)
s.update({(37-a,37-a),(37+a,37+a)})
require(s==answer,'reconstruction')
counts=[]
for swap,fx,fy in product((0,1),repeat=3):
    pts=((v,u) if swap else (u,v) for u,v in answer)
    counts.append(len(seed&{(74-x if fx else x,74-y if fy else y) for x,y in pts}))
require(counts==[0,12,12,0,12,0,0,12],'orientations')
print('Reconstruction and overlap:',counts)

for label,expected in [('A',(20,26)),('B',(24,24))]:
    p=points(label,150)
    pair={(9,9),(65,65)}
    require(pair<=p and (len(triples(p-pair)),len(triples(p)))==expected,label)
    print(label,expected)

for label,n,k in [('first',148,4),('M2',150,6)]:
    p=points(label,n)
    ts=triples(p)
    require(len(ts)==8,label)
    covers={frozenset(row) for row in product(*ts)}
    best=min(map(len,covers))
    ways=sum(len(c)==best for c in covers)
    require(best==k and n-best==144,label)
    if label=='M2':
        require(ways==81,'six deletions')
    else:
        require(seed<=p,'the first set')
    print(label,'minimum deletions',best,'distinct minimum sets',ways)

ts=triples(points('weights',150))
require(len(ts)==14 and len(set().union(*ts))==42,'14 disjoint triples')
examples={frozenset(points('clean141_'+str(i),141)) for i in range(9)}
require(len(examples)==9 and not any(triples(p) for p in examples),'nine clean sets')

ts=triples(points('F42',150))
require(len(ts)==13524 and all(3*(b[0]-a[0])==b[1]-a[1] for a,b,c in ts),'single failing direction')
for p,d,g in ((answer,107,219),(points('F50',150),64,164)):
    def score(m):
        return sum(((x-y+sign*(u-v))%m)==0 for (x,u),(y,v) in combinations(p,2) for sign in (-1,1))
    require((score(1000),score(75))==(d,g),'diagonal counts')
require(len(triples(points('F50',150)))==248,'late example')
# Each triple contributes once, at its lexicographically first point.
from math import gcd, comb

def line_count(p):
    pts=sorted(p)
    count=0
    for t,(x,y) in enumerate(pts):
        lines=Counter()
        for u,v in pts[t+1:]:
            k=gcd(u-x,v-y)
            direction=((u-x)//k,(v-y)//k)
            count+=lines[direction]
            lines[direction]+=1
    return count

def turn(x,y):
    require(type(x)==type(y)==int and 1<=x<=37 and 0<=y<=37 and x!=y,'offset')
    return {(37+x,37+y),(37-y,37+x),(37-x,37-y),(37+y,37-x)}

pair={(5,5),(69,69)}
core=answer-pair
trials=set()
moved=blocked=moved_blocked=0
example=0
for old,new,h,n,narrow,wide in data['controls']:
    u,v=turn(*old),turn(*new)
    require(u<=core and not v&core and type(h)==int and 1<=h<=37,'replacement')
    four=(core-u)|v
    board=four|{(37-h,37-h),(37+h,37+h)}
    require(len(board)==150 and all(set(Counter(z[i] for z in board).values())=={2} for i in (0,1)),'axes')
    require(line_count(board)==n>0 and (four-v)|u|pair==answer,'return')
    require(narrow in (0,1) and wide in (0,1),'reported rank flags')
    trials.add(frozenset(board))
    moved+=h!=32
    blocked+=not (narrow or wide)
    moved_blocked+=h!=32 and not (narrow or wide)
    if old==[14,36] and new==[36,14]:
        require(n==8 and len(triples(board))==8 and h==32 and not narrow and not wide,'illustration')
        example+=1
require(len(data['controls'])==len(trials)==176 and moved==140 and blocked==16,'controls')
require(moved_blocked==0 and example==1,'control groups')
print('Checked',comb(len(answer),3),'triples in the published solution.')
print('176 distinct controls. Diagonal pair moved in',moved,'cases.')
print('Both filters rejected the return in',blocked,'cases according to the recorded flags.')
print('Both rejected: 16 of 36 with the pair fixed, 0 of 140 with the pair moved.')
print('Illustrated replacement (36,14) back to (14,36): 8 triples to 0.')
print('OK. The filter code, search logs and step 43 enumeration are not replayed.')
