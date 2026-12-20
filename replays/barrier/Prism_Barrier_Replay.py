"""Finite checks for the prescribed-word comparison. Python 3.10+ suffices."""
from fractions import Fraction as F
from collections import Counter
from itertools import permutations, product, combinations
from math import comb, factorial, isqrt

def primes(B):
    good = bytearray([1])*(B+1)
    good[:2] = bytes(2)
    for i in range(2,isqrt(B)+1):
        if good[i]:
            good[i*i::i] = bytes(1+(B-i*i)//i)
    return [j for j in range(2,B+1) if good[j]]

def test(h):
    # Fix all but two rows, enumerate every ordered distinct last pair.
    n,Y=2**h,h**3
    pp=primes(360*n)
    pool=[p for p in pp if Y<p<=2*Y]
    cols=[l for l in pp if l%32==17 and not Y<l<=2*Y][:n]
    assert len(cols)==n
    prefix,pool=pool[:h-2],pool[h-2:]
    M=len(pool)
    def bit(p,l):
        return int(pow(l,(p-1)//2,p)==1)
    fibers={}
    for l in cols:
        y=tuple(bit(p,l) for p in prefix)
        fibers.setdefault(y,[]).append(l)
    # Choose the densest prefix after observing it. This is a stress test.
    y=max(sorted(fibers),key=lambda x:len(fibers[x]))
    candidates=fibers[y]
    cuts=[tuple(bit(p,l) for l in candidates) for p in pool]
    # Two distinct words sharing a prefix, with suffixes 00 and 01.
    bins=Counter()
    for i,j in permutations(range(M),2):
        a,b=cuts[i],cuts[j]
        bins[(sum(1 for u,v in zip(a,b) if u==v==0),
              sum(1 for u,v in zip(a,b) if u==0 and v==1))]+=1
    assert sum(bins.values())==M*(M-1)
    s=3
    roster=list(permutations(range(len(candidates)),s))
    assert roster
    # Slot requests on a triple of distinct positions for the words 00,00,01.
    patt=((0,0,0),(0,0,1))
    main,linear,quad,full=0,0,0,0
    for tup in roster:
        masks=[tuple(v[t] for t in tup) for v in cuts]
        loads=[masks.count(z) for z in patt]
        both=loads[0]*loads[1]-int(patt[0]==patt[1])*loads[0]
        # Independent coefficient extraction for the injective expansion.
        a=b=c=0
        for v in masks:
            u=2**s*int(v==patt[0])-1
            w=2**s*int(v==patt[1])-1
            c+=a*w+b*u
            a+=u
            b+=w
        assert M*(M-1)+(M-1)*(a+b)+c==2**(2*s)*both
        main+=M*(M-1)
        linear+=(M-1)*(a+b)
        quad+=c
        full+=both
    direct=sum(x*(x-1)*y*weight for (x,y),weight in bins.items())
    assert full==direct and main+linear+quad==2**(2*s)*direct
    # A second check with identical requested suffixes verifies the diagonal.
    compare=sum(sum(1 for i in range(M) if all(cuts[i][a]==0 for a in t))*
                (sum(1 for i in range(M) if all(cuts[i][a]==0 for a in t))-1)
                for t in combinations(range(len(candidates)),2))
    assert compare==sum(comb(x,2)*c for (x,y),c in bins.items())
    # No division by a rare zero event.
    print("h",h,"prefix_size",len(candidates),"pairs",M*(M-1),
          "triple_incidences",full,"equal_pair_incidences",compare)

def charlier():
    # Coefficients of Q_d in the falling-factorial basis.
    checks=0
    for lam in [F(1,3),F(1),F(3,2),F(4),F(10)]:
        for d in range(13):
            A=sum(lam**j/factorial(j) for j in range(d+1))
            coeff=[(-1)**i*sum(lam**(j-i)/factorial(j-i)
                         for j in range(i,d+1))/factorial(i) for i in range(d+1)]
            norm=weighted=F(0)
            for i,j in product(range(d+1),repeat=2):
                for v in range(min(i,j)+1):
                    t=i+j-v
                    b=coeff[i]*coeff[j]*comb(i,v)*comb(j,v)*factorial(v)*lam**t
                    norm+=b
                    weighted+=b*(lam+t)
            assert coeff[0]==A and norm==A and weighted==lam**(d+1)/factorial(d)
            checks+=1
    print("Poisson polynomial identity pairs",checks)

def terminal_trace(h):
    # Deterministic targets include both constants and very unbalanced signs.
    Y,n=h**3,2**h
    pp=primes(2*Y)
    H=[p for p in pp if p>Y][:h]
    assert len(H)==h
    targets={0,n-1,1,2,4,8}
    first={}
    def sq(p,a):
        v=pow(a%p,(p-1)//2,p)
        return -1 if v==p-1 else v
    def trace(p,u):
        # Direct point count, without using the quadratic twist identity.
        return -sum(sq(p,x*(x+u)*(x+4*u)) for x in range(p))
    def isprime(t):
        return all(t%p for p in pp if p*p<=t)
    m=0
    for l in range(17,(2*Y)**2,32):
        if Y<l<=2*Y or not isprime(l):
            continue
        m+=1
        word=sum(1<<i for i,p in enumerate(H) if sq(p,l)==1)
        if word in targets:
            first.setdefault(word,m)
        if len(first)==len(targets):
            break
    assert len(first)==len(targets) and first[word]==m
    for d in (1,17,17*113):  # arbitrary good twists
        for i,p in enumerate(H):
            assert trace(p,d*l)==(2*((word>>i)&1)-1)*trace(p,d)
    print("h",h,"terminal_index",m,"prime",l,"last_label",word,
          "trace_identities",3*h)

def last_set(h,b):
    # Eight labels with deliberately shared suffix fibers. Use T=floor(n log 8).
    # Integers below are certified by a rational series for ln(2).
    n,Y,K=2**h,h**3,8
    u=sum(F(2, (2*i+1)*3**(2*i+1)) for i in range(25))
    rem=F(9,4*3**51)
    low,high=3*n*u,3*n*(u+rem)
    T=low.numerator//low.denominator
    assert T==high.numerator//high.denominator
    pp=primes(400*T)
    H=[p for p in pp if Y<p<=2*Y]
    cols=[l for l in pp if l%32==17 and not Y<l<=2*Y][:T]
    assert len(cols)==T
    j=h-b
    q=2**b
    pre,pool=H[:j],H[j:]
    # Labels 0..7 as binary strings, in most significant bit first order.
    def bit(p,l):
        return int(pow(l,(p-1)//2,p)==1)
    short=[]
    for l in cols:
        y=0
        for p in pre:
            y=2*y+bit(p,l)
            if y>=K//q:
                break
        if y<K//q:
            short.append((y,l))
    sizes=Counter(y for y,l in short)
    # Store masks of column positions exposed by each possible new row.
    signs=[sum(bit(p,l)<<i for i,(y,l) in enumerate(short)) for p in pool]
    fibers=[sum(1<<i for i,(yy,l) in enumerate(short) if yy==y)
            for y in range(K//q)]
    hist=Counter()
    for draw in permutations(range(len(pool)),b):
        leaves=fibers
        for idx in draw:
            v=signs[idx]
            leaves=[z for m in leaves for z in (m&~v,m&v)]
        missing=sum((v==0)<<i for i,v in enumerate(leaves))
        hist[missing]+=1
    total=sum(hist.values())
    assert total==factorial(len(pool))//factorial(len(pool)-b)
    exact=[F(hist[i],total) for i in range(2**K)]
    # The independent suffix reference is distinct from product Bernoulli.
    incl=[]
    weights=[F(q-1,q)**sizes[z//q] for z in range(K)]
    prod=[]
    for A in range(2**K):
        a=F(1)
        for y in range(K//q):
            v=((A>>(q*y))&((1<<q)-1)).bit_count()
            a*=F(q-v,q)**sizes[y]
        incl.append(a)
        a=F(1)
        for i,w in enumerate(weights):
            a*=w if A&(1<<i) else 1-w
        prod.append(a)
    def transform(c,d):
        a=c.copy()
        for i in range(K):
            for A in range(2**K):
                if not A&(1<<i):
                    a[A]+=d*a[A|(1<<i)]
        return a
    ref=transform(incl,-1)
    assert transform(ref,1)==incl
    assert all(min(a)>=0 and sum(a)==1 for a in (ref,prod,exact))
    assert transform(transform(exact,1),-1)==exact
    # Compare exact TV with a bounded likelihood-ratio calculation.
    base=[F(1,K)**i.bit_count()*F(K-1,K)**(K-i.bit_count()) for i in range(2**K)]
    tv=lambda a,b: sum(abs(x-y) for x,y in zip(a,b))/2
    agg=lambda a:[sum(x for i,x in enumerate(a) if i.bit_count()==k)
                  for k in range(K+1)]
    for law in (exact,ref,prod):
        assert tv(law,base)==sum(y*max(F(0),1-x/y) for x,y in zip(law,base))
        assert tv(agg(law),agg(base))<=tv(law,base)
    print("h",h,"rows_left",b,"draws",total,"masks",len(exact),
          "TV_actual_suffix",tv(exact,ref),"TV_suffix_product",tv(ref,prod))

if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Run without -O to retain the assertions")
    for h in (8,10,12,14):
        test(h)
        terminal_trace(h)
        for b in (1,2):
            last_set(h,b)
    charlier()
