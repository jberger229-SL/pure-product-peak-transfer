"""Exact copy/pin conversion to pure C4 or P6 support; all-cut audits."""
from itertools import product,combinations
from collections import Counter,defaultdict
from random import Random
from time import monotonic

def sat(ps,x):
    return all(sum((a&x)==a for a in p)%2==0 for p in ps)
def mobius(vals,n):
    a=list(vals)
    for i in range(n):
        for j in range(1<<n):
            if j>>i&1:a[j]^=a[j^(1<<i)]
    return [j for j,v in enumerate(a) if v]
def lift(n,F,mode):
    # The ordered input list is fixed; zero equations are dropped.
    # Within each equation, increasing integer monomial masks give a
    # canonical scan order. Group chains follow allocation order.
    if mode not in ('C4','P6'):
        raise ValueError('mode must be C4 or P6')
    if n<0:
        raise ValueError('negative coordinate count')
    groups=[[] for _ in range(n)];pins=[];ps=[];N=0;read={}
    def alloc(k):
        nonlocal N
        a=list(range(N,N+k));N+=k;return a
    def pin(a,b):
        pins.extend([a,b]);ps.append(frozenset([0,(1<<a)|(1<<b)]))
    def raw(x,u,a):
        groups[x].append(u);read[u]=(1<<u)|(1<<a)
    for f in F:
        if not f:
            continue
        q=[]
        for mon in sorted(f):
            if mon<0 or mon>=1<<n:
                raise ValueError('monomial mask outside coordinate set')
            ids=[i for i in range(n) if mon>>i&1]
            if len(ids)==0:q.append(0)
            elif len(ids)==1:
                u,a,b=alloc(3);pin(a,b);raw(ids[0],u,a);q.append(read[u])
            elif len(ids)==2:
                if mode=='C4':
                    a,u,v,b=alloc(4);pin(a,b);raw(ids[0],u,a);raw(ids[1],v,b)
                else:
                    b,a,u,v,c,d=alloc(6);pin(a,b);pin(c,d);raw(ids[0],u,a);raw(ids[1],v,c)
                q.append((1<<u)|(1<<v))
            else:raise ValueError('not quadratic')
        ps.append(frozenset(q))
    for x,g in enumerate(groups):
        if not g:
            u=alloc(1)[0];g.append(u)
        for a,b in zip(g,g[1:]):ps.append(frozenset([read[a],read[b]]))
    assert all(mon==0 or mon.bit_count()==2 for p in ps for mon in p)
    # independently verify support graph components and degrees.
    adj=[set() for _ in range(N)];occ=Counter()
    for f in ps:
        occ.update({i for mon in f for i in range(N) if mon>>i&1})
        for mon in f:
            if not mon:continue
            u=(mon&-mon).bit_length()-1;v=(mon^(1<<u)).bit_length()-1
            adj[u].add(v);adj[v].add(u)
    left=set(range(N));largest=0
    while left:
        u=min(left);left.remove(u);C=[u]
        for u in C:
            for v in adj[u]:
                if v in left:left.remove(v);C.append(v)
        largest=max(largest,len(C))
        assert all(len(adj[u])<=2 for u in C)
        if mode=='C4':
            assert len(C)<=4
            if sum(len(adj[u]) for u in C)==2*len(C):assert len(C)==4
        else:
            assert len(C)<=6 and sum(len(adj[u]) for u in C)==2*(len(C)-1)
    assert max(occ.values(),default=0)<=4
    return N,groups,pins,ps,largest

def extension(x,groups,pins):
    return sum(1<<i for i in pins)+sum(1<<u for i,g in enumerate(groups) if x>>i&1 for u in g)

def cut_compile(n,basegood,R,groups,pins):
    live=[i for i,g in enumerate(groups) if any(R>>u&1 for u in g)]
    L=sum(1<<i for i in live)
    B={x&L for x in basegood}
    gs=[[u for u in groups[i] if R>>u&1] for i in live]
    # one exact characteristic polynomial on logical projection, not necessarily minimum
    ex=[sum((a>>j&1)<<i for j,i in enumerate(live)) not in B for a in range(1<<len(live))]
    mono=mobius(ex,len(live));rep=[g[0] for g in gs]
    f=frozenset(sum(1<<rep[j] for j in range(len(rep)) if a>>j&1) for a in mono)
    ps=[f]
    for g in gs:
        for v in g[1:]:ps.append(frozenset([1<<g[0],1<<v]))
    for i in pins:
        if R>>i&1:ps.append(frozenset([0,1<<i]))
    assert sum(map(len,ps))==len(mono)+2*(R.bit_count()-len(live))
    # Independently substitute duplicate raw coordinates and pins into every formal polynomial.
    rev={u:i for i,g in enumerate(groups) for u in g};pinset=set(pins);out=[]
    for p in ps:
        q=set()
        for mon in p:
            dest=0
            for u in range(R.bit_length()):
                if mon>>u&1 and u not in pinset:dest|=1<<rev[u]
            if dest in q:q.remove(dest)
            else:q.add(dest)
        out.append(frozenset(q))
    assert sum(map(len,out))<=sum(map(len,ps))
    X=L
    while True:
        assert sat(out,X)==(X in B)
        if not X:break
        X=(X-1)&L
    return ps,live,L

def run():
    rng=Random(20261231);ct=Counter();t=monotonic()
    cases=[(2,[{3,0}]),(3,[{3,6}]),(2,[{1,2,0}]),(2,[{3},{1,0}]),(3,[{3,6,5}]),(2,[{1,0},{1}]),(3,[{0}]),(3,[])]
    for _ in range(30):
        n=rng.randrange(1,5);mon=[1<<i for i in range(n)]+[(1<<i)|(1<<j) for i,j in combinations(range(n),2)]
        fs=[]
        for j in range(rng.randrange(1,3)):
            p=set(rng.sample(mon,rng.randrange(1,min(3,len(mon))+1)))
            if rng.random()<.5:p.add(0)
            fs.append(p)
        cases.append((n,fs))
    for n,F in cases:
        basegood={x for x in range(1<<n) if sat(F,x)}
        for mode in ('C4','P6'):
            N,gs,pins,ps,largest=lift(n,F,mode)
            expected={extension(x,gs,pins) for x in basegood}
            assert len(expected)==len(basegood)
            for x in expected:assert sat(ps,x)
            if N<=14:
                rawgood={x for x in range(1<<N) if sat(ps,x)};assert rawgood==expected
                ct['full_truth_table_systems']+=1;ct['full_truth_table_assignments']+=1<<N
            else:
                rawgood=expected
                # large systems: direct evaluate pinned arbitrary raw assignments against base & copy consistency
                for _ in range(200):
                    x=(rng.randrange(1<<N) | sum(1<<p for p in pins)) if _%2 else rng.randrange(1<<N)
                    assert sat(ps,x)==(x in expected)
                    ct['large_full_assignment_samples']+=1
            if N<=8:cuts=range(1<<N)
            elif N<=14:cuts=rng.sample(range(1<<N),64)
            else:cuts=[rng.randrange(1<<N) for _ in range(60)]
            for R in cuts:
                ps2,live,L=cut_compile(n,basegood,R,gs,pins)
                proj={x&R for x in rawgood}
                # Compare original-coordinate exact emitted relation on every surviving assignment for small cut,
                # sampled assignments + all true assignments otherwise.
                if R.bit_count()<=10:
                    vals=[];a=R
                    while True:
                        vals.append(a)
                        if not a:break
                        a=(a-1)&R
                else:vals=[rng.randrange(1<<N)&R for _ in range(160)]+list(proj)
                for a in vals:
                    assert sat(ps2,a)==(a in proj),(mode,n,F,R,a)
                    ct['cut_assignment_checks']+=1
                ct['cut_checks']+=1
            # Every random order of last-copy events traces a whole base ordering; emit actual upper systems.
            for _ in range(30):
                O=list(range(N));rng.shuffle(O);R=(1<<N)-1;last=n;seq=[]
                for u in O:
                    R^=1<<u
                    live=[i for i,g in enumerate(gs) if any(R>>v&1 for v in g)]
                    assert len(live)<=last and last-len(live)<=1
                    seq.append(len(live));last=len(live)
                    ct['ordered_prefixes']+=1
                assert last==0 and set(seq)|{n}==set(range(n+1))
            ct['systems']+=1;ct['max_'+mode+'_variables']=max(ct['max_'+mode+'_variables'],N)
            ct['max_'+mode+'_component']=max(ct['max_'+mode+'_component'],largest)
    # Force actual C4 and P6 components with both logical copies repeated elsewhere.
    F=[{3},{1,0},{2,0}]
    for mode in ('C4','P6'):
        N,gs,pins,ps,L=lift(2,F,mode)
        assert L==(4 if mode=='C4' else 6)
    print('pure product transfer audits',dict(ct),'elapsed',round(monotonic()-t,3),flush=True)
if __name__=='__main__':run()
