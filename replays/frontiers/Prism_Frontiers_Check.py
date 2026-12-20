"""Reproduce the exact checks and sample statistics in Prism_Two_Frontiers.md."""
from fractions import Fraction as F
from collections import Counter, defaultdict
from itertools import combinations
from math import comb, log, exp, isqrt, prod
from pathlib import Path
import csv
root=Path(__file__).resolve().parent

def floor_log(m,b):
    # floor(2^m ln b) for powers of two b
    assert b>0 and b & (b-1)==0
    z=sum(F(2, (2*i+1)*3**(2*i+1)) for i in range(25))
    j=(1<<m)*(b.bit_length()-1)
    assert int(j*z)==int(j*(z+F(9,4*3**51)))
    return int(j*z)

def faces():
    data=defaultdict(Counter)
    with (root/'face_counts.csv').open() as f:
        for i,h,m,b,g in csv.reader(list(f)[1:]):
            data[int(i),int(h),int(m)][int(b)]=int(g)
    assert len(data)==12
    t=F(4,3); c=t+1/t; gap=t-1/t
    print('[EMPIRICAL] sample h k maxS max|mean| max_response B* exact_allodds')
    for (i,h,m),g in sorted(data.items()):
        n=1<<h; T=floor_log(h,n); p=F(3,2*n); k=T//n; total=sum(g.values())
        assert total==m*2*n*comb(h+1,2)
        assert sum(b*x for b,x in g.items())==3*T*m*comb(h+1,2)
        # r is scaled by pi0, which cancels from all ratios here.
        r=[F(g[j],total*comb(T,j))*((1-p)/p)**j for j in range(k+2)]
        assert all(x>0 for x in r)
        costs=[]; means=[]; scores=[]; responses=[]; odds=[]; smoothed=[]
        for j in range(k):
            a,b,d=r[j:j+3]; norm=a+2*b+d
            S=(a-2*b+d)/norm; mu=(a-d)/norm; resp=a/(a+b)-b/(b+d)
            assert S==mu**2+(1-mu**2)*resp
            assert (1+mu)/(1-mu)==(a+b)/(b+d)
            assert 1-S==(1-mu**2)*(1-resp)
            # Directly enumerate the three statuses of the two removed positions.
            raw00=g[j]*(T-j)*(T-j-1)
            raw10=g[j+1]*(j+1)*(T-j-1)
            raw11=g[j+2]*(j+2)*(j+1)
            masses=[p*p*raw00,p*(1-p)*raw10,(1-p)**2*raw11]
            assert masses[0]/masses[1]==a/b and masses[2]/masses[1]==d/b
            assert (1-p)*F(raw10,raw00)/p==b/a
            cost=1+max(F(0),(a+d)/b-c)/gap
            assert cost==max(F(1),F(6,7)*(1+7*S)/(1-S))
            assert cost==7*max(F(1),F(48,49)/(1-S))-6
            N=lambda x,y:max((1-1/t**2)*x,x-y/t)
            assert N(a,b)<=t*cost*N(b,d)
            costs.append(cost);means.append(abs(mu));scores.append(S)
            responses.append(resp);odds.append(a/b);smoothed.append((1+mu)/(1-mu))
        assert prod(odds)==r[0]/r[k]
        assert prod(smoothed)==(r[0]+r[1])/(r[k]+r[k+1])
        assert r[0]<=t**k*prod(costs)*r[k]/(1-1/t**2)
        print(i,h,k,*(f'{float(u):.8f}' for u in
                         (max(scores),max(means),max(responses),log(float(prod(costs))),log(float(prod(odds))))))
    print('[PROVED] Rational identities on all 12 supplied sample histograms passed.')

def primes(n):
    v=bytearray([1])*(n+1)
    v[0:2]=bytes(2)
    for i in range(2,isqrt(n)+1):
        if v[i]: v[i*i::i]=bytes(1+(n-i*i)//i)
    return [i for i in range(n+1) if v[i]]

def panels(h):
    # Fixed first h-1 rows, exhaustive remaining row, eight fixed targets.
    n=2**h; K=8; Y=h**3; T=floor_log(h,K)
    pp=primes(400*T); H=[p for p in pp if Y<p<=2*Y]
    cols=[l for l in pp if l%32==17 and not Y<l<=2*Y][:T]
    assert len(cols)==T
    pre,pool=H[:h-1],H[h-1:]; M=len(pool)
    sym=lambda p,l:int(pow(l,(p-1)//2,p)==1)
    fibers=defaultdict(list)
    for l in cols:
        y=0
        for p in pre:y=2*y+sym(p,l)
        fibers[y].append(l)
    names=list(range(K))
    def misses(p):
        return frozenset(z for z in names if all(sym(p,l)!=z%2 for l in fibers[z//2]))
    S=[misses(p) for p in pool]
    def law(seq):
        c=Counter(seq)
        return [F(c[i],len(seq)) for i in range(K+1)]
    tv=lambda a,b:sum(abs(x-y) for x,y in zip(a,b))/2
    P=law([len(s) for s in S])
    G=[F(sum(z in s for s in S),M) for z in names]
    lam=sum(G); cost=F(0); tests=0
    for z in names:
        if G[z]:
            Q=law([len(s)-1 for s in S if z in s])
            cost+=G[z]*tv(Q,P)
    # Adjacency version of the count law's size-bias identity.
    assert sum(abs((v+1)*(P[v+1] if v<K else 0)-lam*P[v]) for v in range(K+1))<=2*cost
    for k in (1,2):
        for A in combinations(names,k):
            direct=sum(all(z in s for z in A) for s in S)
            required={}; conflict=False
            for z in A:
                for l in fibers[z//2]:
                    if l in required and required[l]!=1-z%2: conflict=True
                    required[l]=1-z%2
            atom=0 if conflict else sum(all(sym(p,l)==e for l,e in required.items()) for p in pool)
            assert atom==direct
            tests+=1
    # Second-moment and exact-atom identities for the two-completion test.
    # An auxiliary finite pool of 10 indices permits full enumeration.
    subset=range(10)
    ss=[frozenset(z for z in subset if all(sym(p,l)!=z%2 for l in fibers[z//2])) for p in pool]
    freq=Counter(ss)
    L=len(subset); k0=3
    for v in range(k0+1):
        direct=F(0)
        for W in combinations(subset,k0):
            hist=Counter()
            for s,num in freq.items():
                missing=s.intersection(W)
                if len(missing)==v: hist[missing]+=num
            direct+=sum(x*x for x in hist.values())
        dual=sum(a*b*comb(len(s&t),v)*comb(L-len(s|t),k0-v)
                 for s,a in freq.items() for t,b in freq.items())
        assert direct==dual
    print('[EMPIRICAL] h',h,'M',M,'fixed_list_mean',str(lam),'Palm_cost',round(float(cost),6),
          'atom_tests',tests,'two_completion_orders',k0+1)

def zeros():
    from itertools import product
    count=0
    for r in product([F(0),F(1,11),F(1),F(7)], repeat=6):
        a,b=F(1),F(1)
        for i in range(len(r)-2):
            x,y,z=r[i:i+3]
            m=(x-z)/(4+x+2*y+z)
            a*=(1+m)/(1-m)
        for x,y in zip(r,r[1:]):
            v=(x-y)/(2+x+y)
            b*=(1+v)/(1-v)
        assert a==(2+r[0]+r[1])/(2+r[-2]+r[-1])
        assert b==(1+r[0])/(1+r[-1])
        count+=1
    print('[PROVED] Regularized recurrences passed',count,'exact finite test vectors.')

if __name__=='__main__':
    if not __debug__: raise RuntimeError('Assertions must be enabled')
    faces()
    zeros()
    for h in (8,10,12,14): panels(h)
    a,b=2.,3.
    for i in range(50):
        c=(a+b)/2
        if c*log(c)-c+1<.5:a=c
        else:b=c
    print('[EMPIRICAL] rounded solution for the cap',round(c,10))
