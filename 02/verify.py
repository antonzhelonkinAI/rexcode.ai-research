"""Exact local test for Issue 02. Python 3.10+, no third-party dependencies."""
from pathlib import Path
from itertools import combinations, product
from collections import Counter
from math import gcd
import json, hashlib

HERE=Path(__file__).resolve().parent

def require(ok,why):
    if not ok:
        raise ValueError(why)

def straight(a,b,c):
    return (a[0]-c[0])*(b[1]-c[1]) == (b[0]-c[0])*(a[1]-c[1])

def check(points,n,k):
    require(len(points)==len(set(points))==k,'count or duplicate')
    require(all(len(p)==2 and all(type(t)==int and 0<=t<n for t in p) for p in points),'grid')
    require(not any(straight(*t) for t in combinations(points,3)),'collinear')

def blockers(s,n):
    # Lines through each candidate, indexed by primitive direction up to sign.
    outside={}
    for p in product(range(n),repeat=2):
        if p in s: continue
        dirs={}
        pairs=[]
        for i,(x,y) in enumerate(s):
            a,b=x-p[0],y-p[1]
            d=gcd(a,b)*(1 if a>0 or (a==0 and b>0) else -1)
            axis=(a//d,b//d)
            if axis in dirs: pairs.append((dirs[axis],i))
            else: dirs[axis]=i
        outside[p]=pairs
    return outside

def profile(s,pairs,limit):
    # One byte per candidate. Bits 0..6 indicate unhit blocking pairs.
    # Bit 7 is reserved for carry/borrow operations. No byte can borrow
    # from its neighbour in the expressions below.
    cells=sorted((len(v),p,v) for p,v in pairs.items() if len(v)<=limit)
    require(limit<=7,'at most seven blockers per byte')
    H=sum(128<<(8*i) for i in range(len(cells)))
    L=H>>7
    intact=0
    strike=[0]*len(s)
    for j,(m,p,edges) in enumerate(cells):
        for i,(a,b) in enumerate(edges):
            bit=1<<(8*j+i)
            strike[a]|=bit
            strike[b]|=bit
            intact|=bit
    best=[-1]*(limit+1)
    witness=[None]*(limit+1)
    hits=set()
    def visit(mask,deleted,top):
        k=deleted.bit_count()
        zero=(H-((mask|H)-L & H)) # high bit iff all seven low bits were zero
        score=zero.bit_count()
        if score>best[k]:
            best[k]=score
            witness[k]=deleted
        if k==limit:
            if limit==7 and score==6: hits.add(deleted)
            return
        # Clear one low bit per nonempty byte, once for each remaining deletion.
        less=mask
        for _ in range(limit-k):
            less &= (less|H)-L
        possible=(((less|H)-L)&H)^H
        possible=(possible ^ zero) & ((1<<(8*top))-1)
        # It suffices to open new cells in descending index order.
        # In a target solution take the greatest still-closed cell that
        # opens there. Each unhit pair has an endpoint in that solution.
        while possible:
            j=(possible.bit_length()-1)//8
            possible^=128<<(8*j)
            edges=cells[j][2]
            needs=(mask>>(8*j))&127
            remaining=[e for i,e in enumerate(edges) if needs&(1<<i)]
            for ends in product(*remaining):
                nxt=mask
                chosen=deleted
                for v in ends:
                    nxt &= ~strike[v]
                    chosen |= 1<<v
                visit(nxt,chosen,j)
    visit(intact,0,len(cells))
    # Extra deletions never close a cell outside S. Thus at most k
    # and exactly k have the same maximum.
    for k in range(1,limit+1):
        if best[k]<=best[k-1]:
            best[k]=best[k-1]
            d=witness[k-1]
            witness[k]=d|((d+1)&~d)
    def decode(d):
        return [v for v in range(len(s)) if d>>v&1]
    return best,[decode(d) for d in witness],sorted(map(decode,hits))

def opens(pairs,D):
    return sorted(p for p,edges in pairs.items() if all(a in D or b in D for a,b in edges))

def self_test():
    check([(0,0),(1,0),(0,1)],2,3)
    for bad in [[(0,0),(0,0)],[(0,0),(1,1),(2,2)],[(1,0),(3,1)],[(1,3),(3,1),(2,2)]]:
        try: check(bad,3,len(bad))
        except ValueError: pass
        else: raise ValueError('invalid control accepted')
    for small in [[(0,0),(3,0),(2,1),(3,3)],[(1,0),(1,3),(0,1),(3,1)]]:
        check(small,4,len(small))
        b=blockers(small,4)
        for p,v in b.items():
            direct={tuple(sorted((i,j))) for i,j in combinations(range(len(small)),2)
                    if straight(small[i],small[j],p)}
            require(set(v)==direct,'reference lines')
        brute=[max(len(opens(b,D)) for D in combinations(range(len(small)),k)) for k in range(4)]
        require(brute==profile(small,b,3)[0],'small grid')

def main():
    self_test()
    data=json.loads((HERE/'experiment.json').read_text('utf-8'))
    cat=json.loads((HERE/'catalogue.json').read_text('utf-8'))
    s=list(map(tuple,data['seed']))
    check(s,75,144)
    require(hashlib.sha256(json.dumps(s,separators=(',',':')).encode()).hexdigest()==
            '97bba5ca714ba382473e72ea8c0d4bbcfce3fb767b09cd14de964ba17a4afcf7','unexpected board or order')
    print('75 x 75 | 144 distinct | 487344 triples | 0 collinear')
    require(set(cat['xs'])=={'72','74','76','78','80'},'catalogue')
    for size,xs in cat['xs'].items():
        n=int(size)
        points=[(x,i//2) for i,x in enumerate(xs)]
        check(points,n,2*n)
        print(f'{n} x {n} | {2*n} verified')
    b=blockers(s,75)
    require(len(b)==5481 and min(map(len,b.values()))==2,'outside')
    cheap=[p for p,v in b.items() if len(v)==2]
    require(len(cheap)==20,'unlocks')
    choices=Counter(frozenset(d) for p in cheap for d in product(*b[p]))
    require(len(choices)==80 and max(choices.values())==1,'two removals')
    require({frozenset((s[u],s[v])) for u,v in b[74,36]}==
            {frozenset(((4,36),(18,36))),frozenset(((74,25),(74,31)))},'corner example')
    print('5481 outside | minimum 2 pairs | 20 cells | 80 ways')
    best,witness,top=profile(s,b,7)
    require(best==data['maxima']==[0,0,1,2,2,3,4,6],'profile')
    require(len(top)==44,'top cases')
    for k,row in enumerate(data['cases']):
        removed=[tuple(p) for p in row['remove']]
        d=[s.index(p) for p in removed]
        require(len(d)==len(set(d))==k,'deletions')
        out=opens(b,d)
        require(out==list(map(tuple,row['open'])) and len(out)==best[k],'witness')
        keep=[p for p in s if p not in removed]
        # Scan only triples containing at least one new point.
        triples=[]
        for i,p in enumerate(out):
            triples.extend([list(q),list(r),list(p)] for q,r in combinations(keep+out[:i],2)
                           if straight(p,q,r))
        require(triples==row['conflicts'],'insertion test')
    require(len(data['cases'])==8,'coverage')
    print('k      0 1 2 3 4 5 6 7')
    print('max   ',*best)
    print('44 seven-deletion sets enable six cells individually')
    print('Different board of size >=144: at most 136 retained')
    print('Target 145: at least 8 removed and 9 added. Necessity only.')

    # Same test on the published 74-board in a 75-grid. No row or column shift.
    ref=[(x,i//2) for i,x in enumerate(cat['xs']['74'])]
    other=blockers(ref,75)
    counts,cases,_=profile(ref,other,7)
    require(counts==[0,0,1,1,2,2,3,4],'reference profile')
    require(sorted(q for q in other if len(other[q])==2)==[(40,74),(74,33)],'orientation')
    seven=data['comparison']
    require(seven['maxima']==counts,'reference table')
    removed=[ref.index(tuple(p)) for p in seven['remove']]
    require(len(set(removed))==len(removed)==7 and
            len(seven['open'])==4 and opens(other,removed)==list(map(tuple,seven['open'])),'reference diagram')
    print('Prellberg 148 on 75 x 75: 0 0 1 1 2 2 3 4')

if __name__=='__main__':
    main()
