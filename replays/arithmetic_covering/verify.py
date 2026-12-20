"""Prism replay. Run with Python 3.10+ and assertions on. Standard library only."""
import csv, math, sys
from pathlib import Path
from collections import defaultdict, Counter
from itertools import combinations as choose, product
from math import comb, factorial as fac, prod
from fractions import Fraction as Q
from functools import lru_cache

here=Path(__file__).resolve().parent
def fall(x,s):
    return comb(x,s)*fac(s)
def subsets(S):
    for k in range(len(S)+1):
        yield from choose(S,k)
def coldata(h):
    Y=h**3
    primes=[q for q in range(2,6000) if all(q%i for i in range(2,math.isqrt(q)+1))]
    pool=tuple(q for q in primes if Y<q<=2*Y)
    ls=[q for q in primes if q%32==17 and not Y<q<=2*Y][:int(2**h*h*math.log(2))]
    f={p:tuple(1 if pow(q,(p-1)//2,p)==1 else -1 for q in ls) for p in pool}
    return pool,ls,f
def check_slot():
    P,ls,f=coldata(3)
    T=len(ls);h=3;n=8
    cols=tuple(range(T))
    @lru_cache(None)
    def atom(J):
        return Q(sum(prod(1+e*f[p][i] for i in J) for p in P for e in (-1,1)),2*len(P))
    @lru_cache(None)
    def mixed(I,D):
        return Q(sum(prod(1+e*f[p][i] for i in I)*prod(e*f[p][i] for i in D)
                     for p in P for e in (-1,1)),2*len(P))
    checks=0
    for z in range(1,6):
        for S in choose(cols,z):
            for k in (1,2,3):
                rhs=sum(mixed((),D) for D in subsets(S) if len(D)<k)
                for D in choose(S,k):
                    I=tuple(i for i in S if i<min(D))
                    rhs+=mixed(I,D)
                    ww=[Q(sum(prod(1+e*f[p][i] for i in I)*e**k for e in (-1,1)),2) for p in P]
                    assert sum(u**2 for u in ww)<=len(P)*2**len(I)*atom(I)
                assert atom(S)==rhs
                checks+=1
    # Weighted square-product pairing and distinct character supports.
    for l in (1,2,3):
        w=[Q((i%3)-1,3) for i in range(len(P))]
        diag=Counter()
        for seq in product(range(len(P)),repeat=l):
            b=0
            for i in seq:b^=1<<i
            diag[b]+=abs(prod(w[i] for i in seq))
        assert sum(d*d for d in diag.values())<=prod(range(1,2*l,2))*sum(x*x for x in w)**l
    for i in (1,2,3):
        assert len({prod(q) for q in choose(ls,i)})==comb(T,i)
    # Hypergraph norm with local order constraints and exact unnormalized character sums.
    @lru_cache(None)
    def char(J):
        return sum(prod(f[p][i] for p in J) for i in cols)
    sq={r:sum(char(v)**2 for v in choose(P,r)) for r in range(1,5)}
    hyp=0
    for d in range(1,5):
        for edges in product(tuple(choose(range(3),2)),repeat=d):
            inc=[tuple(i for i,e in enumerate(edges) if j in e) for j in range(3)]
            inc=[S for S in inc if S]
            val=sum(prod(abs(char(tuple(pr[i] for i in K))) for K in inc) for pr in choose(P,d))
            assert val**2<=prod(sq[len(K)] for K in inc)
            hyp+=1
    print('[PROVED] T',T,'mixed differences',checks,'sorted hypergraphs',hyp)
    # A finite threshold is used only to exercise both branches of the recursion.
    @lru_cache(None)
    def regular(J):
        return all(abs(atom(I)-1)<=Q(1,2) for I in subsets(J))
    count=0;bad=0;pad=0
    raw=Counter();centr=Counter();maps=defaultdict(list)
    for H in choose(P,h):
        for y in product((-1,1),repeat=h):
            S=tuple(i for i in cols if tuple(f[p][i] for p in H)==y)
            count+=1
            X=len(S);raw[X]+=1
            for a in range(h+1):
                for I in choose(range(h),a):
                    maps[I].append(sum(all(f[H[j]][i]==y[j] for j in I) for i in cols))
            for v in range(min(3,X)+1):
                bases=[b for b in choose(S,v) if regular(b)]
                ns=fac(v)*len(bases)
                nxt=fac(v+1)*sum(regular(z) for z in choose(S,v+1))
                lost=fac(v)*sum(not regular(tuple(sorted(b+(i,)))) for b in bases for i in S if i not in b)
                assert ns*(X-v)==nxt+lost
                bad+=lost
                if X>2 and v<2:
                    assert (2-v)*ns<=nxt+lost
                    pad+=1
    assert bad and pad
    for r in (2,4,6):
        mu=Q(T,n)
        actual=sum(freq*(Q(z,1)/mu-1)**r for z,freq in raw.items())/count
        # Coefficient in (23), via the Stirling transform.
        S2=[[0]*(r+1) for i in range(r+1)];S2[0][0]=1
        for i in range(1,r+1):
            for j in range(1,i+1):S2[i][j]=j*S2[i-1][j]+S2[i-1][j-1]
        est=Q(0)
        for k in range(r+1):
            est+=comb(r,k)*(-1)**(r-k)*sum(S2[k][s]*sum(c*fall(z,s) for z,c in raw.items()) for s in range(k+1))/(count*mu**k)
        assert est==actual
        # Short-depth centered expression has exact binomial coefficient identity.
        for I,x in maps.items():
            w=Q(2**len(I),n)
            for z in set(x):
                a=sum(comb(z,k)*w**k*(1-w)**(z-k)*(k/mu-1)**r for k in range(z+1))
                b=sum(comb(r,k)*(-1)**(r-k)*sum(S2[k][s]*fall(z,s)*w**s for s in range(k+1))/mu**k for k in range(r+1))
                assert a==b
    for s in (1,2,3):
        # Reconstruct the full injection average over row subsets.
        total=Q(0); slot_total=Q(0)
        for D in subsets(tuple(range(h))):
            total+=sum((-1)**(len(D)-len(I))*Q(sum(fall(z,s) for z in maps[I]),count)*(Q(2**len(I),T))**s for I in subsets(D))
            totald=Q(0)
            for tup in choose(cols,s):
                def test(p):
                    return Q(sum(prod(1+e*f[p][j] for j in tup) for e in (-1,1)),2)-1
                ww=[test(p) for p in P]
                totald+=Q(sum(prod(u) for u in choose(ww,len(D))),comb(len(P),len(D)))
            slot_total+=Q(fac(s),T**s)*totald
        assert total==slot_total==Q(sum(c*fall(k,s) for k,c in raw.items()),count)*(Q(n,T))**s
    print('[PROVED] exact injection, factorial conversion, appended incidences, rejected extensions',bad,'large-cell checks',pad)
    # Charlier moments: E (W)_i (W)_j from the overlap size.
    for d in (1,2,4,6):
        z=Q(7,3)
        co=[(-1)**i*sum(z**j/fac(j) for j in range(d-i+1))/fac(i) for i in range(d+1)]
        def mult(i,j):
            return sum(comb(i,l)*comb(j,l)*fac(l)*z**(i+j-l) for l in range(min(i,j)+1))
        assert sum(co[i]*co[j]*mult(i,j) for i,j in product(range(d+1),repeat=2))==co[0]
        assert sum(co[i]*co[j]*(mult(i+1,j)+i*mult(i,j)) for i,j in product(range(d+1),repeat=2))==z**(d+1)/fac(d)
        for k in range(T+1):
            val=sum(co[i]*fall(k,i) for i in range(d+1))**2
            assert (1-k)*val<=int(k==0)*co[0]**2<=val
    print('[PROVED] Charlier sandwich and both exact comparator moments')

@lru_cache(None)
def psi(u,D):
    v=[Q(u!=0)-Q(1,u+1)]+[Q(u==i)-Q(u==i-1,i) for i in range(1,D+1)]
    return v
@lru_cache(None)
def K(u,v,D):
    return sum(a*b for a,b in zip(psi(u,D),psi(v,D)))
def exact(h,rows):
    P,ls,f=coldata(h);T=len(ls);n=1<<h;A=int(math.log2(h))
    L0=Q(0);rho=Q(0);pairs=0;M=len(P)-h+1
    mark=defaultdict(Counter)
    assert len(rows)==comb(len(P),h-1)
    for C,r in zip(choose(P,h-1),rows):
        S=[[] for i in range(n//2)]
        for i in range(T):
            z=sum((f[p][i]>0)<<j for j,p in enumerate(C))
            S[z].append(i)
        assert min(map(len,S))==r['minParent']
        load=sum(Q(1,2**len(B)) for B in S if len(B)<=A)
        assert load*2**A==r['scaledLoad']
        U={};W={};small=[];allsets={}
        for p in P:
            if p in C:continue
            occ=[0]*n
            for y,B in enumerate(S):
                for i in B:occ[2*y+(f[p][i]>0)]+=1
            u=occ.count(0);U[p]=u
            W[p]={i//2 for i,x in enumerate(occ) if x==0}
            small.append(sum(all(f[p][i]==1 for i in B) for B in S if len(B)<=A))
            assert small[-1]<=u
            for x in occ:mark[u-int(x==0)][x]+=Q(1,u+1-int(x==0))
            allsets[p]=occ
        sh=bd=0; oo=Q(0)
        for p,u in U.items():
            for q,v in U.items():
                if p==q:continue
                pairs+=1;ij=bool(W[p]&W[q])
                sh+=ij;bd+=ij and u<=2
                if ij:rho+=1
                else:L0+=K(u,v,n+1)
        assert sh==r['shared'] and bd==r['bounded2']
        for d in (1,2,4,n+1):
            norm=sum((sum(psi(u,d)[i] for u in U.values())/M)**2 for i in range(d+1))
            s=Q(0)
            for p,u in U.items():
                for q,v in U.items():
                    s+=K(u,v,d)
                    assert K(u,v,d)<=K(u,v,n+1)+Q(1,d+1)
            assert s/M**2==norm
        # Verify the exact conditional atom comparison with its actual local discrepancy.
        for y,B in enumerate(S):
            if len(B)>A:continue
            for k in range(h-1):
                B2=S[y^(1<<k)][:A];tot=len(B)+len(B2)
                freq=Counter(tuple(f[p][i] for i in B+B2) for p in U)
                disc=max(abs(Q(freq[bits],M)-Q(1,2**tot)) for bits in product((-1,1),repeat=tot))
                for e in (-1,1):
                    res=sum(Q(all(f[p][i]!=e for i in B),2**(len(B)+sum(f[p][i]==e for i in B2))) for p in U)/M
                    ideal=Q(1,4**len(B))*Q(3,4)**len(B2)
                    assert abs(res-ideal)<=disc*2**tot*ideal
    print('[PROVED] h',h,'exhaustive omitted-row pairs',pairs,'rho',rho/pairs,'L0',L0/pairs)
    truth=Counter()
    for r in rows:
        for i,j in r['frequency'].items():truth[i]+=Q(j,len(rows)*M)
    star=Counter()
    for v,m in mark.items():
        for k in m:m[k]/=len(rows)*M;star[k]+=m[k]
    for v,z in mark.items():
        assert z[0]==truth[v+1]
        for k,w in star.items():
            if k>0:assert z[k]>=0
    for s in (Q(1,8),Q(1,2),Q(3,4),Q(1)):
        for v,z in mark.items():
            val=sum(s**k*w for k,w in z.items())
            for D in (2,4,6):
                derv=[sum(fall(k,i)*w*s**(k-i) for k,w in z.items() if k>=i) for i in range(D+2)]
                s0=sum((-s)**i*derv[i]/fac(i) for i in range(D+1))
                assert s0+(-s)**(D+1)*derv[D+1]/fac(D+1)<=z[0]<=s0
    print('[PROVED] conditional overlap weights, Stein squares, marked intercepts and Taylor signs')


def additional():
    # Finite check of the signed parity perturbation and correction.
    n=64;T=int(n*math.log(n));m=Q(T,n)
    r=[n*Q(comb(T,i)*(n-1)**(T-i),n**T) for i in range(T+1)]
    D=3;nodes=[int(m)+2+i for i in range(D+1)]
    a=[(-1)**i*x for i,x in enumerate(r)]
    for i in nodes:
        lag=lambda k:prod(Q(k-j,i-j) for j in nodes if j!=i)
        a[i]-=sum((-1)**k*v*lag(k) for k,v in enumerate(r))
    c=Q(1,1000)
    assert all(v+c*w>=0 for v,w in zip(r,a)) and a[0]==r[0]
    for j in range(D+1):
        assert sum(fall(k,j)*v for k,v in enumerate(a))==0
        assert sum(fall(k,j)*(-1)**k*v for k,v in enumerate(r))==(-1)**j*n*(1-Q(2,n))**T*fall(T,j)/(n-2)**j
    # q=exp(1) bounded from above using the exponential series.
    ee=sum(Q(1,fac(j)) for j in range(20))+Q(2,fac(20))
    assert ee**23<Q(18,5)**18
    print('[PROVED] corrected parity perturbation and 1+3.6 log(e/3.6)<0')
    # Exact Cauchy and signed mark calculation on all actual 3-row projections.
    P,ls,f=coldata(3);n=8;T=len(ls);m=Q(T,n)
    rows=[]
    for H in choose(P,3):
        occ=Counter(tuple(f[p][j] for p in H) for j in range(T))
        X=[occ[x] for x in product((-1,1),repeat=3)]
        rows.append((X,X.count(0)))
    tot=len(rows);q=Counter(U for X,U in rows)
    for s in [Q(1,3),Q(1,2),Q(7,8)]:
        R=n*(1+(s-1)/n)**T
        B=[sum(s**i for i in X) for X,U in rows]
        absdev=sum(abs(i/R-1) for i in B)/tot
        ss=Q(0)
        for v in range(n+1):
            e=Q(q[v+1],tot)-Q(v*q[v],tot*(v+1))
            mv=Q(sum(s**i/(v+1) for X,U in rows for i in X if U-int(i==0)==v),tot)
            assert mv==e+Q(sum(b for b,(_,u) in zip(B,rows) if u==v),tot*(v+1))
            ss+=abs(mv/R-Q(q[v],tot*(v+1))-e/n)
        assert ss<=absdev+2*abs(1/R-Q(1,n))
    print('[PROVED] terminal marked inequality on all h=3 panels')

def run():
    assert __debug__,'enable Python assertions'
    check_slot()
    additional()
    data=defaultdict(list)
    with (here/'panels.csv').open() as fp:
        for x in csv.DictReader(fp):
            raw=x.pop('frequency')
            r={k:int(v) for k,v in x.items()}
            freq=dict(tuple(map(int,s.split('='))) for s in raw.split('|') if s)
            h=r['h'];n=2**h
            assert r['T']==int(n*math.log(n)) and r['earlyT']==int(.5*n*math.log(h))
            assert r['M']==r['P']-h+1==sum(freq.values())
            assert r['pairs']==r['M']*(r['M']-1)
            assert r['holes']==sum(a*v for a,v in freq.items()) and r['complete']==freq.get(0,0)
            assert 0<=r['one']<=r['bounded2']<=r['shared']<=r['pairs']
            assert r['shared']<=r['sharedIncidences']<=r['holes']*(r['M']-1)
            r['frequency']=freq;data[h].append(r)
    print('h cores pairs share bounded2 earlyratio holemean completion')
    for h,rows in data.items():
        if h<=4:exact(h,rows)
        a=lambda j:sum(u[j] for u in rows)
        n=2**h;T0=rows[0]['earlyT']
        print('[PROVED]' if h<=4 else '[EMPIRICAL]',h,len(rows),a('pairs'),'%.8f %.8f %.8f %.8f %.8f'%(
            a('shared')/a('pairs'),a('bounded2')/a('pairs'),a('earlyU')/a('M')/n*math.exp(T0/n),
            a('holes')/a('M'),a('complete')/a('M')))
    print('PASS')
if __name__=='__main__':run()

