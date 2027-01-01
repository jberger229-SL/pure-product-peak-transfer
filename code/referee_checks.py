"""Independent small oracle and direct injective-fiber checks.
No third-party dependencies. Run with Python 3.10+.
"""
from itertools import combinations
from collections import Counter
from independent_audit import minimum, affine_sets, is_affine
from pure_product_peak_transfer import lift, sat, extension

def direct_oracle(n,S):
    """Different minimum-cost cover algorithm: bottom-up DP over false subsets.
    Obtain ANF coefficients from explicit parity of subassignments, not the
    iterative Moebius transform used in independent_audit.py.
    """
    B=((1<<(1<<n))-1)^S
    masks=[i for i in range(B+1) if i&B==i]
    def weight(p):
        return sum(sum((p>>x)&1 for x in range(1<<n) if x&m==x)%2
                   for m in range(1<<n))
    costs={p:weight(p) for p in masks if p}
    dp={0:0}
    # For an uncovered subset T, choose any equation that covers its low bit.
    # T minus its covered points is strictly smaller even if another point
    # is also covered by a previously chosen equation.
    for T in masks[1:]:
        b=T&-T
        dp[T]=min(w+dp[T&~p] for p,w in costs.items() if p&b)
    return dp[B]

def oracle_checks():
    num=0
    for n in range(4):
        for S in range(1<<(1<<n)):
            assert direct_oracle(n,S)==minimum(n,S),(n,S)
            num+=1
    print("independent exact-cost oracle: relations=",num,sep="")

def injectivity_checks():
    # Enumerate forests independently via incremental reachability.
    c=Counter()
    for n in range(1,6):
        edges=list(combinations(range(n),2))
        for g in range(1<<len(edges)):
            es=[edge for i,edge in enumerate(edges) if g>>i&1]
            reached=[{i} for i in range(n)]
            for u,v in es:
                if v in reached[u]:break
                component=reached[u]|reached[v]
                for x in component:reached[x]=component
            else:
                c['forests']+=1
                features=[tuple(((x>>u)&1)*((x>>v)&1) for u,v in es)
                          for x in range(1<<n)]
                vals=[sum(y<<j for j,y in enumerate(z)) for z in features]
                for A in affine_sets(len(es)):
                    Q={x for x in range(1<<n) if vals[x] in A}
                    c['systems']+=1
                    if len({features[x] for x in Q})==len(Q):
                        c['injective']+=1
                        assert is_affine(Q)
                        if any(x^(1<<i) in Q for x in Q for i in range(n)):
                            c['injective_with_adjacent']+=1
    print("injective-feature affine check:",dict(c))

def onehot():
    # 1+x1+x2+x3=0, x1*x2=x1*x3=x2*x3=0
    F=[{0,1,2,4},{3},{5},{6}]
    truth={x for x in range(8) if sat(F,x)}
    assert truth=={1,2,4}
    for mode in ('C4','P6'):
        N,groups,pins,H,maxcomp=lift(3,F,mode)
        for x in range(8):
            assert sat(H,extension(x,groups,pins))==(x in truth)
        # Each satisfying extension has no Hamming-distance-one neighbor
        # because every raw logical bit is duplicated and every pin is fixed.
        for x in truth:
            y=extension(x,groups,pins)
            assert all(not sat(H,y^(1<<i)) for i in range(N))
        print("one-hot witness:",mode,"N=",N,"monomials=",sum(map(len,H)),
              "max component=",maxcomp,"adjacent flips excluded=",N*len(truth))

if __name__=='__main__':
    oracle_checks();injectivity_checks();onehot()
