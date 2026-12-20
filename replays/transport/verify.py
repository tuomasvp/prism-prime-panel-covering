"""Finite Prism checks. Python >=3.10, NumPy. No network or data other than the included CSVs."""
from collections import defaultdict, Counter
from itertools import combinations
from fractions import Fraction as Q
from math import comb, exp, log, log1p, factorial, isqrt
from pathlib import Path
import numpy as np
import csv, sys
HERE=Path(__file__).resolve().parent

def table(name):
    d=defaultdict(list)
    with (HERE/(name+'.csv')).open() as f:
        it=csv.reader(f)
        next(it)
        for row in it:
            h,r,P,T,N,*data=map(int,row)
            d[(h,r,P,T,N)].append(data)
    return d

def log_bounds(x,d=72):
    # Positive x. Geometric bound on the atanh-series tail.
    if x<1:
        a,b=log_bounds(1/x,d);return -b,-a
    t=(x-1)/(x+1); assert 0<=t<1
    s=sum(2*t**(2*i+1)/(2*i+1) for i in range(d))
    return s,s+2*t**(2*d+1)/((2*d+1)*(1-t*t))
def clock(h):
    a,b=log_bounds(Q(2),22)
    n=2**h
    assert int(n*h*a)==int(n*h*b)
    return int(n*h*a)

def shape(h,Y):
    n=1<<h;T=clock(h);lim=600*T
    P=[p for p in range(2,lim+1) if all(p%d for d in range(2,isqrt(p)+1))]
    col=[p for p in P if p%32==17 and not Y<p<=2*Y][:T]
    pool=[p for p in P if Y<p<=2*Y]
    assert len(col)==T
    signs={p:tuple(int(pow(x,(p-1)//2,p)==1) for x in col) for p in pool}
    counts=Counter()
    for sub in combinations(pool,h+1):
        bins=Counter(sum(signs[p][i]<<j for j,p in enumerate(sub)) for i in range(T))
        for j,k in combinations(range(h+1),2):
            for z in range(2*n):
                counts[bins[z^(1<<j)]+bins[z^(1<<k)]+bins[z^(1<<j)^(1<<k)]]+=1
    assert sum(counts.values())==comb(len(pool),h+1)*comb(h+1,2)*2*n
    return counts

def phi(s,X,T,p):
    if s==0:return Q(1)
    if X<s: return Q(0)
    u=Q(s)/(T*p)
    return Q(comb(X,s),comb(T,s))*u**s*(1-u)**(X-s)/((p*u)**s*(1-p*u)**(T-s))

def psi(v):
    z={0:Q(v!=0)-Q(1,v+1),v+1:-Q(1,v+1)}
    if v: z[v]=Q(1)
    return z

def kernel(u,v):
    a,b=psi(u),psi(v)
    return sum(a[j]*b.get(j,0) for j in a)
def geom(l):return 1 if l>0 else -1 if l<0 else 0
def evalp(g,s):return sum(c*s**k for k,c in g.items() if c)
def tcheck():
    x=[Q(1),Q(69,100),Q(43,100),Q(23,100),Q(17,200)]
    lower=sum(b*log_bounds(a/b)[0] for a,b in zip(x,x[1:]))
    assert Q(97,100)*lower>Q(2,3)
    y=[Q(j*j,36) for j in range(1,7)]
    def five(c):
        return 1-sum(2*m*log_bounds((b+m)/(a+m),40)[0]
                     for a,b,m in zip(y,y[1:],c))
    u=five([Q(39,40)*a for a in y[:-1]])
    assert u<Q(1,5)
    print('[PROVED] rational log bounds, four-tilt gain and five-tilt cost',float(Q(97,100)*lower),float(u))
    # Three-node relaxed optimum for the lower Riemann sum.
    # exp(-x) <= alternating partial sum ending at an even degree for 0<=x<=1.
    z=Q(0)
    for it in range(3): z=sum((z-1)**i/factorial(i) for i in range(9))
    assert z<Q(2,3)
    return x,y,five
def rational_counterexamples():
    g=shape(4,22)
    assert [g[i] for i in range(3)]==[61,111,261] and sum(g.values())==1920
    assert 2*g[0]*g[2]-g[1]**2==19521
    z=shape(2,12);mu=Q(15,8)
    assert z[0]==32 and sum(z.values())==96
    # monotonicity of F,F' gives lower rectangles for the integral of d
    low=Q(0)
    der={j-1:j*v for j,v in z.items() if j>0}
    for i in range(64):
        A=mu*evalp(z,Q(i,64));B=evalp(der,Q(i+1,64))
        low+=(A-B)/(A+B)/64
    assert low>Q(1,5)
    print('[PROVED] shape h4Y22, h2Y12 and rational lower bound on integral',19521,sorted(z.items()),float(low))
    # abstract independence is not used as a model for the prime table
    n=1<<12;p=Q(3,2*n);T=clock(12);a=int(T*p)+2
    w={0:Q(1,n)}
    for j in range(a,a+3):
        q=Q(-1,n)
        for i in range(a,a+3):
            if i!=j:q*=Q(-i,j-i)
        w[j]=q
    assert all(comb(T,j)*p**j*(1-p)**(T-j)+v>0 for j,v in w.items())
    for i in range(3):assert sum(v*j**i for j,v in w.items())==0
    print('[PROVED] scalar moment correction checked at h=12')

def main():
    X,Y,five=tcheck();rational_counterexamples();compare_archive(X,Y,five)
    E,S,C,D=map(table,['ends','steps','pairs','two'])
    assert E.keys()==S.keys()==C.keys()==D.keys()
    for key in E:
        h,r,P,T,N=key;n=1<<h;M=P-h+1;mu=Q(T,n)
        print('[PROVED]' if h<=4 else '[EMPIRICAL]', 'h',h,'r',r,'paths',N//2)
        assert T==clock(h) and r<=h-1 and P>=h+1+r
        if h<=4: assert N//2==factorial(P)//factorial(P-h-1-r)
        # bookkeep all single-swap terms by initial mark and initial hit count
        paths=defaultdict(lambda:[0,0]);seen=defaultdict(set)
        for face,v,z,j,dz,dj in S[key]:
            k=(face,v,z);paths[k][0]+=dz;paths[k][1]+=dj;seen[k].add(j)
        expaths=defaultdict(lambda:[0,0])
        ctr=Counter();L0=L1=rho=diag=Q(0)
        pairs=Counter()
        for u,w,c,count in C[key]:
            k=kernel(u,w)
            a=Q(count,N)
            ctr[u]+=a
            diag+=a*kernel(u,u)
            pairs[int(c>0),geom(k)]+=count
            if c: rho+=a;L1+=a*k
            else: L0+=a*k
        assert sum(ctr.values())==1
        lifted=Q(M-1,M)*(L0+L1)+diag/M
        if h<=4:assert lifted>=0
        check_cores(h,lifted)
        print('  rho L0 L1 diagonal-corrected score',*(float(x) for x in (rho,L0,L1,lifted)))
        # Every target pair with different prefixes is used. Compute Phi-weights without large denominators.
        hist=Counter(); weighted=Counter()
        order=max(1,int(mu/2))
        dref=comb(T,order)*(order/T)**order*exp((T-order)*log1p(-order/T))
        weight=lambda i:0. if i<order else comb(i,order)*(order/float(mu))**order*(1-order/float(mu))**(i-order)/dref
        for c,sg,x,y,count in D[key]:
            hist[c,sg]+=count; weighted[c,sg]+=count*weight(x)*weight(y)
        assert hist==Counter({k:v*n*(n-2) for k,v in pairs.items()})
        print('  disjoint weighted agreement',[(k[1],round(weighted[k]/a,7)) for k,a in sorted(hist.items()) if k[0]==0 and a])
        if h<=4:
            for c,sg,x,y,count in D[key]:
                assert abs(float(phi(order,x,T,Q(1,n))*phi(order,y,T,Q(1,n)))-weight(x)*weight(y))<1e-11
        for face in (1,0):
            p=Q(3,2*n) if face else Q(1,n);m=p*T
            g=Counter();A=Counter();B=Counter();adj=Counter();dirc=Counter();symmetric=Counter()
            F=defaultdict(Counter); G=defaultdict(Counter); H=defaultdict(Counter)
            for tag,v,z,w,c,J in E[key]:
                if tag!=face:continue
                assert 0<=J<=min(c*z,c*w)
                g[z]+=c;A[z-1]+=z*c-J;B[z]+=w*c-J
                adj[z]+=J;dirc[z]+=(w-z)*c
                symmetric[z,w]+=c
                k=(tag,v,z)
                expaths[k][0]+=(w-z)*c;expaths[k][1]+=J-c*z
                if not face:
                    mass=Q(1,N*(v+1))
                    F[v][z]+=mass*c;G[v][z]+=mass*(w*c-J)
                    if z:H[v][z-1]+=mass*(z*c-J)
            assert all(symmetric[z,w]==symmetric[w,z] for z,w in list(symmetric))
            assert sum(g.values())==N*n*(1+face)
            assert sum(j*v for j,v in g.items())==m*sum(g.values())
            # coefficientwise Dirichlet form and one-column leave-out correction
            symdir=Counter()
            for (z,w),c in symmetric.items():
                symdir[z]+=(w-z)*c;symdir[w]-=(w-z)*c
            for z in range(max(g)+1):
                assert symdir[z]==2*dirc[z]
                assert B[z]-A[z]==dirc[z]-A[z]+A[z-1]
            if face:
                deriv={j-1:j*c for j,c in g.items() if j}
                slope=lambda s:evalp(deriv,s)/(m*evalp(g,s))
                proxy=lambda s:evalp(A,s)/evalp(B,s)
                for s in (Q(0),Q(1,4),Q(1,2),Q(1)):
                    assert evalp(B,s)-evalp(A,s)==evalp(dirc,s)-(1-s)*evalp(A,s)
                    assert evalp(dirc,s)>=0
                    a,b=evalp(A,s),evalp(B,s)
                    assert (a+b)>0 and (1-(b-a)/(a+b))/(1+(b-a)/(a+b))==a/b
                # Positive-corners and symmetry tests for the five fixed tilts.
                for label,test in [('old-polynomial',slope),('path-ratio',proxy)]:
                    f4=sum(float(v*test(v))*log(float(u/v)) for u,v in zip(X,X[1:]))
                    f5=1-sum(2*float(u*test(u))*log(float((v+u*test(u))/(u+u*test(u)))) for u,v in zip(Y,Y[1:]))
                    # rational lower/upper enclosures via downward rounding
                    down=lambda a:Q(int(a*10**10),10**10)
                    rat4=sum(down(v*test(v))*log_bounds(u/v,30)[0] for u,v in zip(X,X[1:]))
                    rat5=five([down(v*test(v)) for v in Y[:-1]])
                    assert rat4>Q(2,3) and rat5<Q(1,5)
                    assert f4+1e-12>=float(rat4) and f5<=float(rat5)+1e-12
                    print('  four-tilt lower, five-tilt upper',label,'%.9f %.9f'%(float(rat4),float(rat5)))
            else:
                check_marked(n,T,ctr,F,G,H,h)
        assert paths==expaths
        assert all(j==set(range(1,r+1)) for j in seen.values())
        print('[PROVED] exact path and coefficient identities verified for these records')

def check_marked(n,T,ctr,F,G,H,h):
    p=Q(1,n);m=p*T
    vals=list(range(max(ctr)+1))
    ctr=Counter({v:Q(ctr[v]) for v in range(max(vals)+2)})
    e=[]; A=[];B=[];D=[]
    if h<=4:
        pi=[comb(T,i)*p**i*(1-p)**(T-i) for i in range(T+1)]
        assert sum(pi)==1
        tail=[(i+1)*sum(pi[i+2:]) for i in range(T-1)]
    for v in vals:
        err=ctr[v+1]-ctr[v]*v/(v+1)
        a,b,d=Q(F[v][0]),Q(sum(F[v].values()),n),Q(sum(j*k for j,k in F[v].items()),n)
        assert a==ctr[v+1] and b==ctr[v]/(v+1)+err/n and d==m*ctr[v]/(v+1)
        e.append(err);A.append(a);B.append(b);D.append(d)
        if h<=4:
            rr=[Q(F[v][j],n)/pi[j] for j in range(T+1)]
            S=sum(tail[j]*(rr[j+2]-2*rr[j+1]+rr[j]) for j in range(T-1))
            assert S==a/(n*pi[0])-b-(m*b-d)/(1-p)
            assert ctr[v+1]-n*pi[0]*ctr[v]/(v+1)==n*pi[0]*S+pi[0]*(1+m/(1-p))*err
    assert sum(abs(u) for u in e)<=2 and sum(A)==1-ctr[0]
    assert sum(B)<=1
    cheb_test(F,m,h)
    interpolation_checks(F,G,H,n,h,ctr,T)
    # Compare both log integrals, using the same normalized marks.
    l=n*exp(T*log1p(-1/n))
    mv=float(m)
    cap=max(max(max(c.keys(),default=0) for c in y.values()) for y in (F,G,H))
    def matrix(y):
        a=np.array([[float(y[v][i]) for i in range(cap+1)] for v in vals])
        return np.vstack([a,a.sum(axis=0)])
    mf,mg,mh=map(matrix,(F,G,H))
    t=[0.0]
    while t[-1]<2*log(n):t.append(min(2*log(n),t[-1]+(1+t[-1])/h**3))
    dt=np.diff(t);s=np.exp(-np.array(t));den=1+(s-1)/n
    R=n*np.exp(T*np.log1p((s-1)/n));L=mv/den
    power=s[None,:]**np.arange(cap+1)[:,None]
    Fm=mf@power;Gm=mg@power;Hm=mh@power;der=(mf*np.arange(cap+1))@power
    exact=s*L-(s*L*R+der)/(R+Fm)
    proxy=s*(L*Gm-mv*Hm)/(mv*R+Gm)
    assert (R+Fm>=l-1e-10).all() and (mv*R+Gm>=mv*l-1e-10).all()
    assert np.abs((s*L-proxy)-s*mv*(L*R+Hm)/(mv*R+Gm)).max()<1e-10
    assert (np.diff(s*L-exact,axis=1)<1e-10).all()
    trap=lambda y:(y[:,1:]+y[:,:-1])@dt/2
    exactgrid=trap(exact); pathgrid=trap(proxy)
    logs=np.log1p(np.array(list(map(float,A+[sum(A)])))/l)-np.log1p(np.array(list(map(float,B+[sum(B)]))))
    bound=h**(-3)*(3*mv+log(n/l)+log(2*n/l))+3/(n*l)
    quad=max(abs(exactgrid-logs))
    assert quad<=bound+1e-10
    tv=1-sum(min(float(ctr[v]),exp(-1)/factorial(v)) for v in vals)
    defect=np.array([float(ctr[v+1])-l*float(ctr[v])/(v+1) for v in vals])
    adj=defect-l*np.array(list(map(float,e)))/n
    prof=np.append(adj,adj.sum())
    assert (np.abs(prof)+1e-10>=l*np.abs(logs)).all()
    assert (np.abs(prof)<=(2*l+1)*np.abs(logs)+1e-10).all()
    assert (prof*logs>=-1e-12).all()
    assert abs(abs(defect).sum()-defect.sum()-2*np.maximum(-defect,0).sum())<1e-10
    score=lambda u:max(0,u[-1])+np.maximum(0,-u[:-1][:h]).sum()
    print('  numeric grid nodes',len(t),'quadrature error %.9g bound %.9g fresh proxy max error %.9g'%(quad,bound,max(abs(pathgrid-exactgrid))))
    print('  numeric TV(Pois(1)), exact-endpoint score, path-grid score %.7f %.7f %.7f'%(tv,score(logs),score(pathgrid)))

    # Actual cutoffs of the signed integral, not extrapolated endpoints.
    # Quadrature in t using Gauss-Legendre; cross-check against the known primitive.
    def cut(tmax,order):
        z,w=np.polynomial.legendre.leggauss(order)
        t=(z+1)*(tmax/2)
        s=np.exp(-t)
        R=n*np.exp(T*np.log1p((s-1)/n))
        L=mv/(1+(s-1)/n)
        powr=s[None,:]**np.arange(cap+1)[:,None]
        f=mf@powr;b=mg@powr;a=mh@powr
        der=(mf*np.arange(cap+1))@powr
        exact=(s*L-(s*L*R+der)/(R+f))@w*(tmax/2)
        trial=(s*(L*b-mv*a)/(mv*R+b))@w*(tmax/2)
        se=exp(-tmax);re=n*exp(T*log1p((se-1)/n))
        me=mf@(se**np.arange(cap+1))
        old=np.log1p(me/re)-np.log1p(mf.sum(axis=1)/n)
        assert np.max(abs(old-exact))<1e-10
        assert np.max(abs((me-mf.sum(axis=1)*re/n)-(re+mf.sum(axis=1)*re/n)*np.expm1(old)))<1e-8
        return old,trial
    for name,points in [('rational',[1,1.5,2]),('Chebyshev',sorted({.5*(2+np.cos(j*np.pi/d)) for d in (4,5) for j in range(d+1)}))]:
        tested=np.array([cut(log(mv/u),56) for u in points])
        tested2=np.array([cut(log(mv/u),84) for u in points])
        assert np.max(abs(tested-tested2))<1e-10
        if name=='rational':
            print('  strip u=1,3/2,2 max over all marks, true/path',*(round(float(x),9) for x in np.max(abs(tested),axis=(0,2))))
        else:
            print('  Chebyshev H=1/2 max path integral, scale exp(-7)',round(float(np.max(abs(tested[:,1,:]))),9),round(exp(-7),9))
    old,trial=cut(.2*log(h)**2/mv,56)
    print('  early part beta=.2, sum absolute marked errors plus star, true/path %.8g %.8g'%(sum(abs(old)),sum(abs(trial))))

def interpolation_checks(F,G,H,n,h,ctr,T):
    # Extrapolate at zero in the scaled coordinate u=(T/n)*s.
    # No statistics at s=0 enter the estimates.
    m=Q(T,n)
    vals=sorted(F)
    ll=n*exp(T*log1p(-1/n))
    def ref(u):return n*exp(T*log1p(float(u)/T-1/n))
    def interpolate(d):
        nodes=[1+Q(j,d) for j in range(d+1)]
        w=[]
        for i,u in enumerate(nodes):
            w_i=Q(1)
            for k,v in enumerate(nodes):
                if i!=k:w_i*=v/(v-u)
            w.append(w_i)
        assert sum(abs(v) for v in w)<=Q((4*d)**d,factorial(d))
        assert all(sum(a*u**j for a,u in zip(w,nodes))==(j==0) for j in range(d+1))
        assert all((-1)**d*sum(a*u**j for a,u in zip(w,nodes))>=0 for j in range(d+1,60))
        obs=[]; diff=[]
        for v in vals:
            q=sum(a*evalp(F[v],u/m) for a,u in zip(w,nodes))
            err=q-F[v][0]
            assert (-1)**d*err>=0
            obs.append(q);diff.append(err)
        base=sum(float(a)*ref(u) for a,u in zip(w,nodes))
        ub=ll*exp(2/(1-1/n))*(2/(1-1/n))**(d+1)/factorial(d+1)
        assert -1e-7<(-1)**d*(base-ll)<=ub+1e-7
        if h<=4:
            rr=lambda u: n*(1-Q(1,n)+u/T)**T
            assert (-1)**d*(sum(a*rr(u) for a,u in zip(w,nodes))-rr(Q(0)))>=0
        ub=min(ub,abs(base-ll)+1.e-7)  # Actual reference remainder (roundoff allowance for diagnostics only)
        test=[float(obs[i])-base*float(sum(F[v].values())/n) for i,v in enumerate(vals)]
        true=[float(F[v][0])-ll*float(sum(F[v].values())/n) for v in vals]
        assert sum(max(0,(-1)**d*(x-y)) for x,y in zip(true,test))<=ub+1e-8
        return float(sum(diff)),test,ub
    pos,P,bp=interpolate(4)
    neg,N,bn=interpolate(5)
    defect=sum(abs(float(ctr[v+1])-ll*float(ctr[v])/(v+1)) for v in vals)
    rhs=sum(P)+2*sum(max(0,-v) for v in N)+bp+2*bn+2*ll/n
    assert defect<=rhs+1e-8
    print('  signed extrapolation errors for star at d=4,5  %.9g %.9g'%(pos,neg))
    pe,P8,e8=interpolate(8)
    ne,N9,e9=interpolate(9)
    upper=sum(P8)+2*sum(max(0,-v) for v in N9)+e8+2*e9+2*ll/n
    assert defect<=upper+1e-8
    print('  recurrence L1, interpolation numeric upper d=8,9 %.8g %.8g'%(defect,upper))
    # Dyadic intervals on the very large powers in the binomial polynomial.
    # This proves the numerical upper at d=8,9 using only rational operations.
    def enclosure(u):
        scale=1<<200
        a=1-Q(1,n)+u/T
        lo=int(scale*a);hi=lo+1
        L=U=scale;j=T
        while j>0:
            if j&1:L,U=L*lo//scale,(U*hi+scale-1)//scale
            lo,hi=lo*lo//scale,(hi*hi+scale-1)//scale
            j//=2
        return Q(n*L,scale),Q(n*U,scale)
    llow,lhigh=enclosure(Q(0))
    def data_interval(d):
        nodes=[1+Q(j,d) for j in range(d+1)]
        low=high=Q(0)
        weights=[]
        for i,u in enumerate(nodes):
            w=Q(1)
            for k,v in enumerate(nodes):
                if i!=k:w*=v/(v-u)
            weights.append(w);l,u1=enclosure(u)
            low+=min(w*l,w*u1);high+=max(w*l,w*u1)
        if d%2==0:assert low>=lhigh
        else:assert high<=llow
        residual=(high-llow) if d%2==0 else (lhigh-low)
        ans=[]
        for v in vals:
            q=sum(a*evalp(F[v],u/m) for a,u in zip(weights,nodes))
            bv=Q(sum(F[v].values()),n)
            ans.append(q-bv*(high if d%2 else low))
        return ans,residual
    up,err1=data_interval(8)
    down,err2=data_interval(9)
    qbound=sum(up)+2*sum(max(Q(0),-v) for v in down)+err1+2*err2+2*lhigh/n
    actual_upper=sum(max(abs(ctr[v+1]-x*ctr[v]/(v+1)) for x in (llow,lhigh)) for v in vals)
    assert actual_upper<=qbound<1 and float(qbound)<upper+1e-6
    print('  rational enclosure, recurrence upper at d=8,9, rounded up to 1e-8',(-(-qbound*10**8//1))/10**8)
    # Coefficient-level check of mixed factorial and signed-path operations on the
    # actual marked arrays at the middle of the scaled strip.
    u=Q(3,2);s=u/m
    L=m/(1+(s-1)/n)
    for v in vals:
        gain=evalp(G[v],s)
        loss=evalp(H[v],s)
        z=evalp(F[v],s)
        dz=sum(j*c*s**(j-1) for j,c in F[v].items() if j)
        if h<=4:
            base=n*(1+(s-1)/n)**T
            assert s*(L-(L*base+dz)/(base+z))==s*(L*z-dz)/(base+z)
            assert s*(L-m*(L*base+loss)/(m*base+gain))==s*(L*gain-m*loss)/(m*base+gain)

def cheb_test(F,m,h):
    # All coefficients rational. At the roots of (z^2-1) U_{D-1}(z),
    # reduction modulo this polynomial is EXACT Lagrange interpolation.
    H=Q(1,2)
    result=[]
    maxdeg=max(max(c) for c in F.values())
    for d in (4,5):
        a,b=[1],[0,2]
        for j in range(2,d):
            nxt=[0]+[2*i for i in b]
            for k,val in enumerate(a):nxt[k]-=val
            a,b=b,nxt
        assert len(b)==d
        nodepoly=[0,0]+b
        for k,val in enumerate(b):nodepoly[k]-=val
        c=nodepoly[-1]
        assert c==2**(d-1)
        up=sum(q*2**j for j,q in enumerate(b))
        mass=Q(abs(sum(q*(-2)**j for j,q in enumerate(nodepoly))),c)*H**(d+1)
        assert mass==Q(3,c)*up*H**(d+1)
        a0,a1=1,2
        for j in range(2,d+1):a0,a1=a1,4*a1-a0
        y=2+np.cos(np.pi*np.arange(d+1)/d)
        weights=[np.prod([y[k]/(y[k]-v) for k in range(d+1) if k!=j]) for j,v in enumerate(y)]
        assert abs(sum(map(abs,weights))-a1)<1e-8 and abs(np.prod(H* y.astype(float))-float(mass))<1e-9
        acc=[Q(1)]+[Q(0)]*d
        ip=[]
        for k in range(maxdeg+1):
            ip.append(sum(q*(-2)**j for j,q in enumerate(acc)))
            assert (-1)**d*(ip[-1]-(k==0))>=0
            nxt=[2*q for q in acc]+[Q(0)]
            for j,q in enumerate(acc):nxt[j+1]+=q
            lead=nxt[-1]/c
            acc=[(nxt[j]-lead*nodepoly[j])*H/m for j in range(d+1)]
        total=sum(c*ip[j] for v in F for j,c in F[v].items() if j>0)
        assert (-1)**d*total>=0
        result.append(float(total))
    # sqrt(3) < 17321/10000 verifies the two strict exponents with rational ln enclosures
    q=2+Q(17321,10000)
    assert (q-2)**2>3
    assert 3+8*log_bounds(q)[1]-14<Q(-46,100)
    assert 3+8*(1+log_bounds(q/16)[1])<Q(-64,100)
    print('  Chebyshev star errors (H=1/2) %.8g %.8g'%tuple(result))

def check_cores(h,lifted):
    if h>4:return
    Y=h**3;n=1<<h;T=clock(h)
    primes=[a for a in range(2,600*T) if all(a%p for p in range(2,isqrt(a)+1))]
    col=[p for p in primes if p%32==17 and not Y<p<=2*Y][:T]
    pool=[p for p in primes if Y<p<=2*Y]
    signs={p:tuple(int(pow(x,(p-1)//2,p)==1) for x in col) for p in pool}
    sc=Q(0);count=0
    for C in combinations(pool,h-1):
        m=len(pool)-h+1;bins=Counter()
        for p in pool:
            if p in C:continue
            u=n-len(set(zip(*(signs[q] for q in C+(p,)))))
            bins[u]+=Q(1,m)
        mean=Counter()
        for u,w in bins.items():
            for j,a in psi(u).items():mean[j]+=w*a
        assert mean[0]==sum(mean[j] for j in mean if j)
        assert sum(x*x for x in mean.values())==sum(bins[i]*bins[j]*kernel(i,j) for i in bins for j in bins)
        sc+=sum(x*x for x in mean.values());count+=1
    assert sc/count==lifted
    print('  exact squared conditional norm',str(lifted),'cores',count)
    # Check the falling-factorial mixed counting, slot-centered mean,
    # and excision of every removed prime on one full old injection.
    from itertools import permutations
    r=2 if h==3 else 1
    old=pool[:h+1];oldprefix=old[:h-1]
    G=old[r:];removed=set(old[:r]);avail=[x for x in pool if x not in G]
    sums=[0]*(r+1);ones=[0]*(r+1)
    direct=avoid=0
    for ins in permutations(avail,r):
        pref=ins+tuple(oldprefix[r:]);k=len(set(ins)&removed)
        xx=[i for i in range(T) if all(signs[q][i]==0 for q in pref+(old[-2],))]
        yy=[i for i in range(T) if all(signs[q][i]==1 for q in pref+(old[-1],))]
        assert set(xx).isdisjoint(yy)
        v=len(xx)*len(yy)*(len(xx)-1)
        assert v==sum(i!=j and i!=l and j!=l for i in xx for j in xx for l in yy)
        for t in range(r+1):
            sums[t]+=comb(k,t)*v;ones[t]+=comb(k,t)
        if not k:direct+=v;avoid+=1
    assert direct==sum((-1)**t*sums[t] for t in range(r+1))
    assert avoid==sum((-1)**t*ones[t] for t in range(r+1))
    for t in range(r+1):
        assert Q(ones[t],ones[0])==Q(comb(r,t)**2,comb(len(avail),t))
    for a0,b0 in combinations(range(T),2):
        f=[[4*int(signs[q][a0]==0 and signs[q][b0]==1)-1 for q in avail] for j in range(r)]
        # Multiplication on subsets of slots, with each available prime used once.
        poly={0:1}
        for i in range(len(avail)):
            nxt=Counter(poly)
            for mask,coef in poly.items():
                for j in range(r):
                    if not (mask>>j)&1:nxt[mask|(1<<j)]+=coef*f[j][i]
            poly=dict(nxt)
        assert poly[(1<<r)-1]==sum(np.prod([f[j][idx] for j,idx in enumerate(v)]) for v in permutations(range(len(avail)),r))
    print('  mixed-count and exclusion checks, available pool',len(avail),'avoiding tuples',avoid)

def compare_archive(X,Y,five):
    data=defaultdict(Counter)
    with (HERE/'archived_faces.csv').open() as f:
        it=csv.reader(f)
        next(it)
        for tag,h,panels,k,N in it:
            data[int(tag),int(h),int(panels)][int(k)]=int(N)
    assert len(data)==12
    pg=Counter()
    for (tag,h,panels),g in sorted(data.items()):
        n=1<<h;T=clock(h);mu=Q(3*T,2*n)
        assert sum(g.values())==2*n*comb(h+1,2)*panels
        assert sum(k*x for k,x in g.items())==mu*sum(g.values())
        pg[tag]+=panels
        der={i-1:i*z for i,z in g.items() if i}
        w=lambda s:s*evalp(der,s)/(mu*evalp(g,s))
        down=lambda a:Q(int(a*10**10),10**10)
        low=sum(down(w(v))*log_bounds(u/v,30)[0] for u,v in zip(X,X[1:]))
        high=five([down(w(v)) for v in Y[:-1]])
        least=min(w(v)/v for v in X[1:]+Y[:-1])
        assert low>Q(2,3) and high<Q(1,5)
        print('[EMPIRICAL] archive',tag,h,panels,'four, five, min slope %.9f %.9f %.9f'%(float(low),float(high),float(least)))
    assert pg=={0:14080,1:14080}

if __name__=='__main__':main()
