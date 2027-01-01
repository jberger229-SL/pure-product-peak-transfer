"""Linear-allowed matching-support baseline and preprocessing regression tests."""
from collections import Counter
from itertools import combinations
from pure_product_peak_transfer import lift, sat, extension

def mixed_lift(n,F):
    """Split every nonconstant occurrence; use linear equality chains."""
    groups=[[] for _ in range(n)]
    N=0
    H=[]
    for eq in F:
        if not eq:
            continue
        q=set()
        for m in sorted(eq):
            assert 0<=m<1<<n and m.bit_count()<=2
            reps=[]
            for i in range(n):
                if m>>i&1:
                    reps.append(N)
                    groups[i].append(N)
                    N+=1
            q.add(sum(1<<j for j in reps)) # constant if reps is empty
        H.append(frozenset(q))
    for g in groups:
        if not g:
            g.append(N)
            N+=1
        for u,v in zip(g,g[1:]):
            H.append(frozenset((1<<u,1<<v)))
    return N,groups,H

def sizes(n,F):
    m=Counter(t.bit_count() for eq in F for t in eq)
    used={i for eq in F for t in eq for i in range(n) if t>>i&1}
    return m[0],m[1],m[2],len(used)

def run():
    counts=Counter()
    jobs=[]
    # All single canonical quadratic-or-lower equations on <=3 bits.
    for n in range(4):
        terms=[0]+[1<<i for i in range(n)]
        terms += [(1<<u)|(1<<v) for u,v in combinations(range(n),2)]
        for mask in range(1<<len(terms)):
            jobs.append((n,[{t for j,t in enumerate(terms) if mask>>j&1}]))
    # Repeated and zero equations, unused variables, and contradiction.
    extra=[(0,[set(),{0}]),(3,[set()]),(3,[]),(2,[{3},{3}]),
           (2,[{1,2,0},set(),{1,2,0}]),(3,[{0,1,2,4},{3},{5},{6}]),
           (3,[{3},{4,0},set()]),(2,[{1},{0,1}])]
    jobs+=extra
    for n,F in jobs:
        N,groups,H=mixed_lift(n,F)
        m0,m1,m2,r=sizes(n,F)
        D=m1+2*m2-r
        assert N==m1+2*m2+n-r
        assert sum(map(len,H))==m0+m1+m2+2*D
        occ=Counter()
        edges=set()
        for eq in H:
            occ.update({i for t in eq for i in range(N) if t>>i&1})
            edges.update(t for t in eq if t.bit_count()==2)
        assert max(occ.values(),default=0)<=3
        degrees=Counter(i for t in edges for i in range(N) if t>>i&1)
        assert max(degrees.values(),default=0)<=1
        expected={extension(x,groups,[]) for x in range(1<<n) if sat(F,x)}
        observed={y for y in range(1<<N) if sat(H,y)}
        assert observed==expected
        counts['matching_systems']+=1
        counts['matching_truth_assignments']+=1<<N
    for n,F in extra:
        nozero=[eq for eq in F if eq]
        withzero=[set()]+F+[set()]
        m0,m1,m2,r=sizes(n,F)
        D=m1+2*m2-r
        for mode in ('C4','P6'):
            a=lift(n,F,mode)
            assert a==lift(n,nozero,mode)==lift(n,withzero,mode)
            N,groups,pins,H,_=a
            assert N==(4 if mode=='C4' else 6)*m2+3*m1+n-r
            assert sum(map(len,H))==m0+5*m1+(7 if mode=='C4' else 9)*m2-2*r
            assert sum(len(g)-1 for g in groups)==D
            assert all(H)
            # Check all coherent assignments, including the nonsolutions.
            for x in range(1<<n):
                assert sat(H,extension(x,groups,pins))==sat(F,x)
                counts['pure_coherent_assignments']+=1
            counts['pure_preprocessing_size_cases']+=1
    print('linear baseline and preprocessing:',dict(counts))

if __name__=='__main__':
    run()
