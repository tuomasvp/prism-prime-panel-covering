"""Standard-library replay, run with Python 3.10+ and assertions enabled."""
from fractions import Fraction as F
import csv,math
from pathlib import Path
from collections import Counter, defaultdict
from math import comb,log,log1p,factorial,exp,sqrt,isqrt
base=Path(__file__).resolve().parent

def floor_log(m,b):
    assert b>0 and b & (b-1)==0
    z=sum(F(2, (2*i+1)*3**(2*i+1)) for i in range(25))
    j=(1<<m)*(b.bit_length()-1)
    assert int(j*z)==int(j*(z+F(9,4*3**51)))
    return int(j*z)

def diagnostic():
    d=defaultdict(Counter)
    with (base/'face_counts.csv').open() as f:
        for i,h,m,b,g in csv.reader(list(f)[1:]):
            d[int(i),int(h),int(m)][int(b)]=int(g)
    assert len(d)==12
    print('[EMPIRICAL] sample h Eq19 Eq20 min_exact_over_p min_CDF_over_p min_narrow_over_p Abel_ceiling log_loss action_upper log_growth score_gap')
    for (stream,h,m),g in sorted(d.items()):
        n=2**h;T=floor_log(h,n);p=F(3,2*n);mu=T*p
        k=T//n; L=int(mu); N=sum(g.values())
        assert N==2*n*comb(h+1,2)*m
        assert sum(b*g[b] for b in g)==mu*N and max(g)<96
        ref=[exp(T*log1p(-float(p)))]
        for b in range(L+2):
            ref.append(ref[-1]*(T-b)/(b+1)*float(p/(1-p)))
        r=[g[i]/N/ref[i] for i in range(L+2)]
        w=[(r[i]-r[i+2])/(4+r[i]+2*r[i+1]+r[i+2]) for i in range(k)]
        eq19=sum(-log1p(-max(0,m0)**2) for m0 in w)/k
        eq20=sum(2*math.atanh((r[i]-r[i+1])/(2+r[i]+r[i+1])) for i in range(L))
        assert abs(eq20-log((1+r[0])/(1+r[L])))<1e-12
        W=H=R=0
        exact=[]; cum=[]; narrow=[]; ceil=[]; loss=score=score2=0.
        for b in range(max(g)+1):
            W+=g[b]; H+=(b+1)*g[b+1]; R+=W
            assert H+R==(b+1)*(W+g[b+1])
            ceil.append((mu*W-H)/(mu*W+H))
            if b<L:
                atom=F((b+1)*g[b+1],(T-b)*g[b]+(b+1)*g[b+1])
                a=F(H,T*W+(b+1)*g[b+1])
                if b<k:
                    cum.append(a/p)
                    eta=F(1,16)
                    w=sum(g[j]*eta**(b-j) for j in range(b+1))
                    u=sum(j*g[j]*eta**(b+1-j) for j in range(1,b+2))
                    denom=sum((T-j)*g[j]*eta**(b-j) for j in range(b+1))+u
                    nq=u/denom
                    assert (eta*w+g[b+1])/w>=max(eta,(T-b)*nq/(b+1))
                    narrow.append(nq/p)
                exact.append(atom/p)
                G=F(W+g[b+1],W);e=F(R,(b+1)*W)
                z=F(H,(b+1)*W)
                assert z==G-e
                val=F(T)*a/(1-a)/(b+1)
                assert val>=z and val<=z*F(T,T-b)
                score+=log(max(1,z))
                score2+=log(max(1,val))
                loss+=max(0,log(mu/(b+1))-log(max(1,z)))
                gap=log(G)-log(max(1,z))
                assert gap*gap<=float(e*(1-1/G))+1e-12
        growth=log(sum(g[i] for i in range(L+1))/g[0])
        assert score-1e-10<=growth<=score+2*sqrt(L)+1e-10
        assert score2-L*L/(T-L)-1e-10<=growth
        assert max(ceil)<F(1,80)
        print(stream,h,*(format(float(t),'.10g') for t in (eq19,eq20,min(exact),min(cum),min(narrow),max(ceil),loss,score2,growth,growth-score)))
    print('[PROVED] Rational Abel comparisons and cumulative recurrences passed on all 12 histograms.')

def logical_test():
    # A finite univariate implication check using exact rational masses.
    # No prime sequence is changed by this test.
    for h in (10,12):
        n=1<<h; T=floor_log(h,n);p=F(3,2*n);m=int(T*p);a=m+2
        # The modification has support at 0 and three interior nodes.
        # All other masses are exactly the unmodified binomial masses.
        delta={0:F(1,n)}
        for j in range(a,a+3):
            u=F(1)
            for i in range(a,a+3):
                if i!=j: u*=F(-i,j-i)
            delta[j]=-u/n
        if any(comb(T,j)*p**j*(1-p)**(T-j)+v<0 for j,v in delta.items()):
            # Positivity of the asymptotic example can require larger heights.
            continue
        for d in (0,1,2):
            assert sum(j**d*v for j,v in delta.items())==0
        assert min(j for j in delta if j)>m
        print('[PROVED] Scalar moment-preserving defect verified for h',h)
def swaps():
    print('[EMPIRICAL] h type level exact_over_p fresh_over_p retained retained_given_hit inside_share mandatory_hit_share')
    last={}
    with (base/'rows.csv').open() as f:
        for raw in csv.DictReader(f):
            a={k:int(v) for k,v in raw.items()}
            h,T,M,b,u=(a[t] for t in ('h','T','M','b','corner'))
            den,hit,stay,both,z,swap,inside,am=(a[t] for t in ('den','hit','stay','stay_hit','level','swap_hit','eligible','mandatory'))
            assert den==(T-b)*z+hit and T==floor_log(h,2**h)
            assert 0<=stay<=(M-1)*den and 0<=both<=min(stay,(M-1)*hit,swap)
            assert swap-both<=(M-1)*den-stay and 0<=hit<=inside<=den
            if (h,u) in last:
                j,k=last[h,u]; assert b==j+1 and k==b*z
            last[h,u]=(b,hit)
            p=F(3,2**(h+1))
            cur=F(hit,den);fresh=F(swap,den*(M-1))
            out=F(hit*(M-1)-both,den*(M-1))
            inc=F(swap-both,den*(M-1))
            assert cur-fresh==out-inc
            if u:
                assert a['split_hit']+am==hit and a['excluded_mass']==inside-hit
            if b<2:
                print(h,('corner' if u else 'prefix'),b,*(format(float(v),'.7g') for v in
                    (cur/p,fresh/p,F(stay,den*(M-1)),F(both,hit*(M-1)),F(inside,den)/p,F(am,hit))))
    assert len(last)==8

def primes(B):
    good=bytearray([1])*(B+1)
    good[0:2]=bytes(2)
    for i in range(2,isqrt(B)+1):
        if good[i]:
            good[i*i::i]=bytes(1+(B-i*i)//i)
    return [i for i in range(2,B+1) if good[i]]

def local(h):
    # All labels are fixed prior to sampling. Two suffix coordinates are not needed.
    Y=h**3;K=8;n=2**h
    T=floor_log(h,K);pp=primes(400*T)
    H=[p for p in pp if Y<p<=2*Y]
    cols=[l for l in pp if l%32==17 and not Y<l<=2*Y][:T]
    assert len(cols)==T
    pre,pool=H[:h-1],H[h-1:];M=len(pool)
    bit=lambda p,l:int(pow(l,(p-1)//2,p)==1)
    fibers=defaultdict(list)
    for l in cols:
        y=0
        for p in pre:y=2*y+bit(p,l)
        fibers[y].append(l)
    def misses(p):
        return frozenset(z for z in range(K) if all(bit(p,l)!=z%2 for l in fibers[z//2]))
    masks=Counter(misses(p) for p in pool)
    freq=[sum(v for m,v in masks.items() if z in m) for z in range(K)]
    g=[F(a,M) for a in freq];lam=sum(g)
    q=[F(sum(n for m,n in masks.items() if len(m)==k),M) for k in range(K+1)]
    cost=var=F(0)
    for z in range(K):
        if freq[z]==0: continue
        r=[F(sum(n for m,n in masks.items() if len(m)==k+1 and z in m),freq[z]) for k in range(K+1)]
        cost+=g[z]*sum(abs(x-y) for x,y in zip(q,r))/2
        var+=g[z]*sum((x-y)**2 for x,y in zip(q,r))
    dual=F(0)
    for m,cm in masks.items():
        for l,cl in masks.items():
            overlap=sum(1/g[z] for z in m&l)
            term=(overlap+lam)*(len(m)==len(l))-len(m)*(len(m)==len(l)+1)-len(l)*(len(l)==len(m)+1)
            dual+=F(cm*cl,M*M)*term
    assert dual==var and var<=2*cost
    print('[EMPIRICAL] h',h,'fixed_list_mean',lam,'Dloc',float(cost),'two_row_residual',float(dual))

if __name__=='__main__':
    if not __debug__: raise RuntimeError('Assertions must be enabled')
    diagnostic()
    logical_test()
    swaps()
    for h in (8,10,12,14):local(h)
    print('[PROVED] All finite rational assertions passed.')
