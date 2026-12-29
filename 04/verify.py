"""Issue 04: verify published coordinates, an insertion and the 168 recorded constraints.
For the universal exclusion up to ten losses, also compile and run border.rs.
Python 3.10+. No network, packages, external commands or input other than the data files.
"""
from pathlib import Path
import itertools, json, math
D = Path(__file__).resolve().parent
def read(name):
    return json.loads((D/name).read_bytes())
def aligned(p, q, r):
    x,y=p
    u,v=q
    a,b=r
    return (u-x)*(b-y)==(a-x)*(v-y)
def symmetries(board):
    for swapped in (False,True):
        b={(y,x) if swapped else (x,y) for x,y in board}
        for _ in range(4):
            yield b
            b={(78-y,x) for x,y in b}
def group(pair):
    a,b=pair
    assert 1<=a<=39 and 0<=b<=39
    g={(a,b),(-a,-b)}
    if a!=b:g|={(-b,a),(b,-a)}
    return {(x+39,y+39) for x,y in g}
def main():
    if not __debug__:raise SystemExit('Enable Python assertions.')
    rows=read('catalogue.json')['examples']
    assert [r['n'] for r in rows]==[75,79]
    boards=[]
    for item in rows:
        n=item['n']
        b={tuple(pair) for pair in item['points']}
        assert len(b)==len(item['points'])==2*n
        assert all(type(i)==int and 0<=i<n for p in b for i in p)
        assert not any(aligned(*t) for t in itertools.combinations(b,3))
        print(n,len(b),math.comb(len(b),3),'triples checked, none collinear')
        boards.append(b)
    p,q=boards
    raw=[tuple(map(int,t.split())) for t in (D/'seed75.txt').read_text('ascii').splitlines()]
    assert len(raw)==150 and set(raw)==p
    z=(75,75)
    pairs=[(a,b) for a,b in itertools.combinations(sorted(p),2) if aligned(a,b,z)]
    assert len(set(itertools.chain.from_iterable(pairs)))==10 and len(pairs)==5
    kept=(p-{a for a,b in pairs})|{z}
    assert len(kept)==146 and not any(aligned(*t) for t in itertools.combinations(kept,3))
    print('Insertion (75,75):',pairs)
    orientations=list(symmetries(q))
    common=[len({(x+i,y+j) for x,y in p}&t) for i,j in itertools.product(range(5),repeat=2) for t in orientations]
    assert len(common)==200 and max(common)==8
    print('Maximum common positions of these two examples:',max(common))
    versions={frozenset(b) for b in orientations if (8,8) in b and (70,70) in b}
    assert len(versions)==2
    domain=[group((i,j)) for i in range(1,40) for j in range(40)]
    for b in versions:
        chosen=[g for g in domain if g<=b]
        assert len(chosen)==40 and set.union(*chosen)==b
    cases=read('experiment.json')['required']
    assert len(cases)==len({tuple(sorted(map(tuple,r))) for r in cases})==168
    audit=[]
    for req in cases:
        assert len(req)==len(set(map(tuple,req)))
        size=len(req)
        count=max(sum(group(pair)<=b for pair in req) for b in versions)
        audit.append((size,count,size-count))
    lo=min(r[0] for r in audit);hi=max(r[0] for r in audit)
    best=max(r[1] for r in audit);missing=min(r[2] for r in audit)
    assert (lo,hi,best,missing)==(27,34,3,26)
    print('Round 18:',len(audit),'queries, required',lo,'to',hi,'matched at most',best,'missing at least',missing)
    print('Run border.rs separately for the lower bound of 11.')
if __name__=='__main__':main()
