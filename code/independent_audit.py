"""Stdlib exact finite audit for copy/pin transfer and forest obstruction.
Run python independent_audit.py. Integer truth masks; bit x indexes assignment x.
"""
from itertools import combinations,product
from functools import lru_cache
from collections import Counter

def full(n): return (1<<(1<<n))-1

def mobius(mask,n):
    for i in range(n):
        for x in range(1<<n):
            if x>>i&1 and mask>>(x^(1<<i))&1: mask ^= 1<<x
    return mask

@lru_cache(None)
def mon_truth(n):
    return tuple(sum(1<<x for x in range(1<<n) if x&m==m) for m in range(1<<n))

@lru_cache(None)
def candidates(n,maxweight):
    # Enumerate the actual equations, not just input quadratic equations.
    if n<=4:
        return tuple((p,mobius(p,n).bit_count()) for p in range(1,full(n)+1)
                     if mobius(p,n).bit_count()<=maxweight)
    out=[]
    for k in range(1,maxweight+1):
        for terms in combinations(mon_truth(n),k):
            p=0
            for t in terms:p^=t
            out.append((p,k))
    return tuple(out)

@lru_cache(None)
def minimum(n,S):
    B=full(n)^S
    if B==0:return 0
    if S==0:return 1
    cap=mobius(B,n).bit_count()
    # Independent greedy explicit upper certificate; remaining uncovered
    # points are covered by their single characteristic polynomial.
    equations=([(p,mobius(p,n).bit_count()) for p in submasks(B) if p] if n<=4
               else [(p,w) for p,w in candidates(n,2) if not p&S])
    left=B;c=0
    while left and equations:
        p,w=max(equations,key=lambda pw:(pw[0]&left).bit_count()/pw[1])
        if not p&left:break
        left&=~p;c+=w
    cap=min(cap,c+mobius(left,n).bit_count())
    if cap==1:return 1
    # It suffices to consider equations of cost < a witnessed upper bound.
    if n<=4:
        good=[(p,mobius(p,n).bit_count()) for p in submasks(B) if p and mobius(p,n).bit_count()<cap]
    else:
        good=[(p,w) for p,w in candidates(n,cap-1) if not p&S]
    bybit={i:[] for i in range(1<<n) if B>>i&1}
    for p,w in good:
        for i in bybit:
            if p>>i&1:bybit[i].append((p,w))
    for l in bybit.values():l.sort(key=lambda pw:pw[1])
    @lru_cache(None)
    def improve(left,budget):
        if not left:return 0
        if budget<=0:return None
        bit=min((i for i in bybit if left>>i&1),key=lambda i:len(bybit[i]))
        best=None
        for p,w in bybit[bit]:
            if w>budget:break
            q=improve(left&~p,budget-w)
            if q is not None:
                best=w+q;budget=best-1
        return best
    ans=improve(B,cap-1)
    return cap if ans is None else ans

def submasks(B):
    p=B
    while True:
        yield p
        if not p:break
        p=(p-1)&B

def project(n,S,T):
    ids=[i for i in range(n) if T>>i&1]
    ans=0
    for x in range(1<<n):
        if S>>x&1:
            y=sum(((x>>i)&1)<<j for j,i in enumerate(ids));ans|=1<<y
    return ans

def lift(n,S,coords):
    # coords -1 are pins; all others are raw group labels.
    out=0
    for x in range(1<<n):
        if S>>x&1:
            y=sum((1 if i<0 else (x>>i)&1)<<j for j,i in enumerate(coords))
            out|=1<<y
    return out

def peak(n,S,cost):
    @lru_cache(None)
    def dp(T):
        a=cost(T)
        if not T:return a
        return max(a,min(dp(T^(1<<i)) for i in range(n) if T>>i&1))
    return dp((1<<n)-1)

def audit_copies():
    counts=Counter();maxgap=0;sharp=None
    jobs=[]
    for n in range(1,4):
        patterns=[tuple(range(n))+(0,)] 
        if n<=2:patterns += [tuple(range(n))+(-1,),tuple(range(n))+(0,-1),tuple(range(n))+(-1,-1)]
        for S in range(full(n)+1):
            for coords in patterns:jobs.append((n,S,coords))
    # Actual term-block coordinate types, including six-vertex construction.
    jobs += [(2,S,(0,1,-1,-1,-1,-1)) for S in (7,8,15,0)]
    jobs += [(2,9,(0,1,-1,-1,-1,-1))]
    for n,S,coords in jobs:
        N=len(coords);L=lift(n,S,coords);base={}
        for R in range(1<<n):base[R]=minimum(R.bit_count(),project(n,S,R))
        lc={}
        for T in range(1<<N):
            live=[coords[j] for j in range(N) if T>>j&1]
            R=sum(1<<i for i in set(live) if i>=0)
            d=sum(i>=0 for i in live)-R.bit_count();a=live.count(-1)
            cap=base[R]+2*d+2*(a>0)
            # On empty relations the cap remains >=1.
            lc[T]=minimum(T.bit_count(),project(N,L,T))
            assert base[R]<=lc[T]<=cap,(n,S,coords,T,base[R],lc[T],cap)
            counts['cut_sandwiches']+=1
        p=peak(n,S,base.__getitem__);q=peak(N,L,lc.__getitem__)
        d=sum(i>=0 for i in coords)-n;a=coords.count(-1)
        assert p<=q<=p+2*d+2*(a>0)
        assert q==max(p,lc[(1<<N)-1]),(n,S,coords,p,q)
        for T in range(1<<N):
            for i in range(N):
                if T>>i&1 and (coords[i]<0 or any(j!=i and T>>j&1 and coords[j]==coords[i] for j in range(N))):
                    assert lc[T^(1<<i)]<=lc[T]
                    counts['redundant_deletion_checks']+=1
        counts['exact_peak_pairs']+=1
        if q-p>maxgap:maxgap=q-p;sharp=(n,S,coords,p,q)
    print('copy/pin exact intrinsic cost audit',dict(counts),'max peak gap',maxgap,'witness',sharp)
    print('minimum cache',minimum.cache_info())

@lru_cache(None)
def affine_sets(m):
    # All linear subspaces by closure under adding a single vector, then all cosets.
    V=1<<m;spaces={frozenset([0])};todo=list(spaces)
    while todo:
        W=todo.pop()
        for v in range(V):
            if v not in W:
                U=W|frozenset(w^v for w in W)
                if U not in spaces:spaces.add(U);todo.append(U)
    return {frozenset(w^v for w in W) for W in spaces for v in range(V)}|{frozenset()}

def is_affine(xs):
    if not xs:return True
    a=min(xs);W={x^a for x in xs}
    return all(x^y in W for x in W for y in W)

def forest_audit():
    ct=Counter()
    for n in range(1,6):
        E=list(combinations(range(n),2))
        for g in range(1<<len(E)):
            es=[e for i,e in enumerate(E) if g>>i&1]
            parent=list(range(n))
            def find(u):
                while parent[u]!=u:u=parent[u]
                return u
            for u,v in es:
                a,b=find(u),find(v)
                if a==b:break
                parent[a]=b
            else:
                ct['forests']+=1;m=len(es)
                z=[sum(1<<i for i,(u,v) in enumerate(es) if (x>>u&1) and (x>>v&1)) for x in range(1<<n)]
                deg=[0]*n
                for u,v in es:deg[u]+=1;deg[v]+=1
                K={v for u,v in es if deg[u]==1}|{u for u,v in es if deg[v]==1}
                assert all(u in K or v in K for u,v in es)
                for A in affine_sets(m):
                    S={x for x in range(1<<n) if z[x] in A}
                    ct['affine_feature_systems']+=1
                    independent=all((x^(1<<i)) not in S for x in S for i in range(n))
                    if independent:
                        ct['no_adjacent_solution_systems']+=1
                        assert is_affine(S)
                        assert all(all(x>>i&1 for i in K) for x in S)
    # Explicit pairwise-full quadratic no-distance-one witness on 5 bits.
    S={x for x in range(32) if ((x&1)*((x>>1)&1))==(((x>>2)&1)*((x>>3)&1)) and x.bit_count()%2==0}
    assert len(S)==10 and not is_affine(S)
    assert all((x^(1<<i)) not in S for x in S for i in range(5))
    assert all({((x>>i)&1,(x>>j)&1) for x in S}==set(product(range(2),repeat=2)) for i,j in combinations(range(5),2))
    print('forest affine obstruction',dict(ct),'witness',sorted(S))

if __name__=='__main__':
    audit_copies();forest_audit()
