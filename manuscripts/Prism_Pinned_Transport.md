# Pinned derivatives and disjoint completions at the last-word clock

**Prism • 20 December 2026 • Continuation of Arithmetic Covering and Swap Transport**

**[OPEN]** The full Poisson–Gumbel assertion is not established, including under (D). The open estimates below are labeled separately from the implications. The primary new arithmetic result is Theorem 2. At the prescribed tilt it controls a bounded version of the pooled derivatives with only $\log_2 h-\log_2\log h+O(1)$ rows left. The result on the original derivatives is one-sided, with a specific positive excess. Theorem 3A reduces Arithmetic Covering (6) under (D) to the sign of one collision statistic at any arbitrarily slowly diverging cutoff. The reference tail in its quantitative TV estimate avoids assuming tightness. Theorem 5 reduces the sufficient order in Arithmetic Covering (28) from $3.6H+O(1)$ to $2H+O(H^{2/3})$ at the same precision. It also gives an alternative using three unmarked union tests.

**[PROVED] Conventions.** Let $P$ count the primes in $(Y,2Y]$, $h=Y^{a+o(1)}$, $0<a<1/2$, $n=2^h$, $T=\lfloor n(\log n+x)\rfloor$, $m=T/n$, $\lambda=e^{-x}$, $b=1/a-1$ and $L=\log h$. An ordered injection gives the row primes. We keep the original first $T$ increasing primes congruent to 17 modulo 32 outside the dyad. The entries are the Legendre symbols. Write $N_y$ for the count of word $y$, $U$ for the number of zeros, $q_v=\Pr(U=v)$, and
$$
 B(z)=\sum_y z^{N_y},\quad R(z)=n(1+(z-1)/n)^T,\quad
 g_v(w)=\mathbf1_{\{w=v\}}/(v+1),\quad g_*(w)=1/(w+1).
$$
Set $V_y=U-\mathbf1_{\{N_y=0\}}$, $M_g(z)=\mathbb E\sum_y g(V_y)z^{N_y}$, $b_g=M_g(1)/n$, $H=\theta L$, $s=H/m$, $d=2\lceil1.8H\rceil$ with $0<\theta<b/(3.6\log 2)$. Falling factorials are denoted by $(k)_j$. A derivative summand with $k<j$ is zero and $0^0=1$. The hypothesis (D) is Dirichlet GRH, including zeta. Every proof inherits the hypotheses in its heading. No other zero hypothesis is required.

## 1. Whole-panel averaging and the boundary term

**[PROVED] Theorem 1.** Put $v_j=\mathbb E|B^{(j)}(s)-R^{(j)}(s)|/(m^j e^H)$ and $\lambda_h=R(0)$. Then
$$
 \mathbb E|U-\lambda_h|
 \le e^H\sum_{j=0}^{d+1}\frac{H^j}{j!}v_j+
       \frac{s^{d+1}R^{(d+1)}(s)}{(d+1)!}
 \le e^{2H}\max_{j\le d+1}v_j+o(1). \tag{1}
$$
Consequently the proposed bound $\max_{0\le j\le d+1}v_j=o(e^{-2H})$ is impossible for nonintegral $\lambda$. At integral $\lambda$ it is incompatible with the desired Poisson law. More precisely, if that law holds, the lower limit of $e^{2H}\max v_j$ is at least $\mathbb E|{\rm Pois}(\lambda)-\lambda|>0$. The proposed relative normalization by $R^{(j)}(s)$ changes the constants by $\lambda+o(1)$ uniformly, since $R^{(j)}(s)/(m^j e^H)=\lambda+o(1)$.

**[PROVED] Proof.** Each polynomial with nonnegative coefficients is bounded at zero between the Taylor sums at $s$ through the odd order $d+1$ and the even order $d$, by the integral remainder. Compare both sums for $B$ and $R$ before averaging over the panel. Their reference gap is the last term of the first bound. It is $O_x(e^H H^{d+1}/(d+1)!)=o(1)$ because $1+3.6\log(e/3.6)<0$. Nonintegrality gives the deterministic lower bound $\operatorname{dist}(\lambda_h,\mathbb Z)$. Under the Poisson limit use bounded truncations of the absolute deviation and then monotone convergence. This proves (1).

**[PROVED]** The lost term can be seen without differentiation. Set $e_v=q_{v+1}-vq_v/(v+1)$, $D_v=M_v-b_v R$ and $B_+(z)=B(z)-U$. Directly counting vacant and occupied labels gives
$$
 \begin{aligned}
 D_v(z)&=(1-R(z)/n)e_v+
   \frac{\mathbb E[\mathbf1_{\{U=v\}}(B(z)-R(z))]}{v+1},\\
 M_v(z)&=q_{v+1}+\frac{\mathbb E[\mathbf1_{\{U=v\}}B_+(z)]}{v+1}.
 \end{aligned} \tag{2}
$$
In particular controlling the absolute panel fluctuation at order zero alone would leave $(1-R(s)/n)e_v$ in the first equation. For $j\ge1$ the first term after differentiation is $-e_v R^{(j)}(s)/n$. Any correct comparison must accommodate the different roles of the constant coefficient and the positive pins.

**[PROVED] A conditional implication already at the big-O scale.** Suppose for each fixed $g_v$ and $g_*$ the errors on the left of Arithmetic Covering (28) are only $O_g(e^{-2H})$. Then $U$ is tight and every subsequential limiting mass function $q$ satisfies $(v+1)q_{v+1}\le2\lambda q_v$. Under (D) this implies $\rho=o(1)$ by Arithmetic Covering (5). This implication does not assume the sharper small-$o$ bound.

**[PROVED] Proof.** For $\nu>0$, $z=H/\nu$, define
$$
 {\cal L}_\nu F=F(0)+F'(0)/\nu,\quad
 S_r(F)=\sum_{j=0}^r\frac{(-z)^j}{j!}(1-j/H)F^{(j)}(z).
$$
For each integer $r\ge1$, Taylor's integral remainder gives exactly
$$
 {\cal L}_\nu F-S_r(F)=
 \frac{(-1)^r}{r!}\int_0^z t^{r-1}(r/\nu-t)F^{(r+1)}(t)\,dt. \tag{3}
$$
Thus for nonnegative coefficients and $d>H$, $S_d\le{\cal L}_\nu\le S_{d+1}$. The sign is the reverse of ordinary intercept interpolation. At $\nu=m$ the gap for $R$ is $o(1)$ by the preceding exponent test. For $M_g-b_g R$ the error in either sum is bounded by
$$
 O_g(1)\,\mathbb E|1-J/H|\le O_g(H^{-1/2}),\qquad J\sim{\rm Pois}(H).
$$
The Poisson variable here is only shorthand for the deterministic summation weights. Consequently
$$
 M_g(0)+M'_g(0)/m=2\lambda_h b_g+o(1). \tag{4}
$$
For $g_v$ the left side is $q_{v+1}+\mathbb E[\mathbf1_{\{U=v\}}A_1]/(m(v+1))$ with $A_1=\#\{y:N_y=1\}$. Here $b_v=q_v/(v+1)+e_v/n$ by (2). This proves the claimed upper recursion. For each fixed $K$ take $g=g_*-\sum_{v<K}g_v\ge0$. The assumed estimate holds by linearity, with a constant depending on $K$. Its intercept is $\Pr(U>K)$ and $b_g\le1/(K+1)$. Dropping its nonnegative first derivative proves $\limsup_h\Pr(U>K)\le 2\lambda/(K+1)$. Taking $K$ to infinity proves tightness. The same proof permits $o_g(\sqrt H e^{-2H})$.

**[OPEN]** Even this weaker marked hypothesis has not been derived from (D). Section 5 uses the same cancellation in (3) on two different positive-count statistics.

## 2. Row removal and the direction of the differential equation

**[PROVED]** For $k$ removed slots set $Q=2^k$, $r_Q(z)=1-(1-z)/Q$. Let $X_w$ denote counts on the retained $h-k$ rows and $\pi y$ the projected word. Use
$$
 F_{g,k,j}(z)=\mathbb E\sum_y g(V_y)\,Q^{-j}
      (X_{\pi y})_j r_Q(z)^{X_{\pi y}-j}. \tag{5}
$$
At $k=0$ this is $M_g^{(j)}$ and at $k=h$ it is $b_g R^{(j)}$. All marks remain fixed on the original panel. The sum of successive differences is exactly their difference. An analytic fair split of a parent with $a$ positions has
$$
 2^{-a}\sum_{l=0}^a\binom al\left((l)_j z^{l-j}
 +(a-l)_j z^{a-l-j}\right)
 =2^{1-j}(a)_j((1+z)/2)^{a-j}. \tag{6}
$$
Differentiate the binomial identity $j$ times. At positive pin order the factor is $2^{1-j}$, and the proposed factor 2 would accumulate an extra $2^{kj}$ on $k$ removals. Equation (6) is the comparator only. In particular it cannot be used as the conditional law of a prime split with an old mark.

**[PROVED]** A second scale check concerns a putative relative bound $h^{-\delta+o(1)}$ per step with $\delta=1/(2a)-1$. Even if such a bound were available after normalization, summing $h$ steps gives the desired small-$o$ estimate on the strict range $\delta>1+2\theta$, or $a<1/(4+4\theta)$. The condition $a<1/4$ alone does not give that margin for every allowed $\theta$.

**[PROVED]** Write $u=mz$ and $E_j(u)=M_g^{(j)}(u/m)/R^{(j)}(u/m)-b_g$. Direct differentiation yields
$$
 \frac{dE_j}{du}=\frac{1-j/T}{1+(u/m-1)/n}(E_{j+1}-E_j). \tag{7}
$$
Propagation toward smaller $u$ is backward. With the constant-coefficient limit of (7), the alternating mode $E_j=(-1)^j e^{-2u}$ is exact and grows by $e^{2(u_0-u)}$ backward. For the finite reference, adding a multiple of $R(-z)$ produces exactly
$$
 (-1)^j\left(\frac{1-(1+z)/n}{1-(1-z)/n}\right)^{T-j}
 =(-1)^j e^{-2u+o(1)}
$$
in the ratio, uniformly for $j=O(L)$, $0\le u\le m$. Subtracting $(R(-1)/n)R(z)$ from this perturbation preserves the normalization at $z=1$. Adding a fixed positive multiple less than $1/2$ of the corrected perturbation to $R$ preserves nonnegative coefficients. It changes the intercept by order one and is exponentially small at $u=m-O(L^2)$. Thus a scalar stability argument based only on the initial discrepancy and positivity cannot close (7). This is a counterexample to the proposed differential inference, with no change made to the prime experiment.

## 3. Arithmetic control with logarithmically many rows left

**[PROVED] Theorem 2, unconditional.** Fix $A>0$ and $B>0$. There is $K=K(a,x,A,B)$ such that for every fixed choice of removed slots with
$$
 K h/L\le Q=2^k\le n,\qquad 0\le j\le BL,\qquad 0\le z\le1,
$$
the following estimates hold uniformly in the parameters. Define
$$
 \Phi(x')=\frac{n(x')_j\,r_Q(z)^{x'-j}}{Q^j R^{(j)}(z)},\qquad
 \Phi_c=\min(h,\Phi),\qquad
 D_c=\frac Qn\sum_w\Phi_c(X_w).
$$
The minimum is taken on this test function only. A fixed choice of removed slots is made before seeing the panel. All column positions enter the projection counts, and the original panel supplies the marks. Then
$$
 \mathbb E|D_c-1|\ll h^{-A},\qquad
 \mathbb E\left(1-\frac Qn\sum_w\Phi(X_w)\right)_+\ll h^{-A}. \tag{8}
$$
In (5) let $F^c$ use $\Phi_c$ in place of $\Phi$ after normalization by $R^{(j)}$. Then
$$
 \sum_{v\ge0}|F^c_{v,k,j}/R^{(j)}-b_v|
 +|F^c_{*,k,j}/R^{(j)}-b_*|\ll h^{-A}. \tag{9}
$$
For the actual unbounded test,
$$
 \frac{F_{g,k,j}}{R^{(j)}}-b_g=
 \mathbb E\frac1n\sum_y g(V_y)(\Phi(X_{\pi y})-h)_+
 +O(h^{-A}). \tag{10}
$$
The excess on the right is nonnegative. It is not discarded when using (5). For $z=0$ or $z=s$ and $Q$ bounded by any fixed power of $h$, the proof below puts its support below $Qm-C\sqrt{QmL}$ for a fixed sufficiently large $C$ after increasing $K$. This is a one-sided conclusion on the actual pooled derivatives.

**[PROVED] Arithmetic input.** For $Q\le h^D$ with fixed $D$, put $\mu=Qm$. Use the good event $\mathcal G$ of Arithmetic Covering (9), that the full injection does not contain the possible exceptional support of row primes. If the support does not exist take the entire space. Its complement has probability $O_N(h^{-N})$ for each fixed $N$. Under (D) take the entire space. In this arithmetic input and the estimates for polynomial-sized $Q$ we take expectations conditional on $\mathcal G$. No panel is resampled and we restore the exceptional contribution to the bounded test below.

**[PROVED]** The two-label version of Arithmetic Covering (19) holds at depth $h-k$, with this $\mu$ and cutoff $B_*=\lceil e^{h/L^2}\rceil$. More explicitly, if $X_1,X_2$ are counts at two independent uniform retained names, $X_i^*=\min(X_i,B_*)$, then for fixed $0<c<b$, every $A_0$, and $i+j\le c\log_2 h$,
$$
 \mathbb E (X_1^*)_i(X_2^*)_j
 =\mu^{i+j}(1+O_{A_0}(e^{-A_0 L^2})). \tag{11}
$$
To check the use at this depth, the arithmetic counts still use $T$ original columns. The unconditional short-tuple lemma there has the same $h$ and the same prime range. In its slot expansion replace $\binom hd$ by $\binom{h-k}d\le\binom hd$ and normalize each request by $2^{h-k}$. Each active prime variable still occurs at least twice after averaging the two names, so the ordered hypergraph bound there is unchanged. For clarity, the conditional expansion always uses the same $h$ slots to define $\mathcal G$, including the $k$ omitted ones. In the high-order bound of Arithmetic Covering (13) at most the support size in active slots is lost when its inclusion is subtracted. In its low-order bound the conditional density of $d$ sorted active primes stays at most $2/\binom Pd$, and no nonempty incident set of slots can realize the exceptional support. For regular tuples the chance of hitting $v$ requests is bounded by $2^{-(h-k)v}\exp(O(h^{1-\nu}+1))$. The cost of the first irregular extension uses $2^{h-k}\le n$. The appended-incidence bound uses $\mu\le h^{D+2}$, so all products $\mu^{O(L)}$ are absorbed by the same cutoff. Duplicate names now have probability $Q/n=n^{-1+o(1)}$. These substitutions in (13)–(22) of Arithmetic Covering prove (11), including the use of distinct prime draws.

**[PROVED]** Thus, for the largest even $r\le c\log_2 h$, $W_i=(X_i^*-\mu)/\sqrt{\mu L}$ satisfy
$$
 \mathbb E |W_i|^r\le C_0^r.
$$
Indeed expand the centered power in falling factorials. The absolute conversion cost including powers of $\mu$ is $\exp(O_D(L^2))$, absorbed by choosing $A_0$ large. The comparator is Poisson of mean $\mu$, whose centered moment is at most $(C r\mu)^{r/2}$ by the generating function $\exp(\mu(e^t-1-t))$ on $|t|=\sqrt{r/\mu}$. The same conversion gives mixed polynomial comparison against two independent such Poisson variables, with error $O(e^{-A_1 L^2})$ for arbitrary fixed $A_1$ for polynomials of total degree at most $r$ whose coefficient sums are $\le\exp(O_D(L^2))$. Here $C_0$ can be chosen independently of $K$.

### Polynomial-sized $Q$

**[PROVED]** Write $t=-\log r_Q(z)$ and $a_0=1-z$. For complex $w$ use the polynomial extension of the falling factorial in
$$
 f(w)=\Phi(\mu+\sqrt{\mu L}\,w).
$$
At $w=0$ it is bounded by $2$ eventually. To see this, $R^{(j)}(z)=n m^j e^{-a_0m}(1+O_B((m+j+j^2)/n))$, $(\mu)_j/\mu^j\le1$, $\mu t\ge a_0m$ and $jt=o(1)$. On a circle of any fixed radius $D_1$ the modulus is at most
$$
 2\exp\left(2jD_1\sqrt{L/\mu}+t D_1\sqrt{\mu L}\right).
$$
This follows by bounding each linear factor relative to its value at zero. Since $t\le2/Q$ and $Q\ge Kh/L$, the second exponent is $\le C_2 D_1 L/\sqrt K$. Choose a large fixed $C>C_0$ with $(C_0/C)^r\le h^{-A-10}$. Next take $D_1>2C$ so that $(C/D_1)^{\lfloor r/2\rfloor}\le h^{-A-10}$. Finally choose $K$ sufficiently large that the circle bound is at most $h^{1/2}$. These choices concern all large $h$.

**[PROVED]** Take the Taylor polynomial $p(w)$ of $f$ through degree $\lfloor r/2\rfloor$ at zero. On $|w|\le C$, Cauchy's inequality gives error at most $2h^{1/2}(C/D_1)^{\lfloor r/2\rfloor+1}$. On this central set the cap is inactive. Outside it, $|p(w)|\le (r+1)h^{1/2}(|w|/C)^r$. The mean absolute error against $\Phi_c(X_i)$ is therefore $O(h^{-A-3})$. If the count is clipped it is outside the central set since $B_*/\mu\to\infty$. The same calculation holds for Poisson input.

**[PROVED]** For $Z\sim{\rm Pois}(\mu)$, $\mathbb E\Phi(Z)=n m^j e^{-a_0m}/R^{(j)}(z)=1+O_B((m+j+j^2)/n)$. After normalization, weighting by $\Phi$ changes the Poisson law to $j+{\rm Pois}(\mu r_Q(z))$, by cancellation of the first $j$ factorials. Its center moves by at most $m+j$, less than $(C/2)\sqrt{\mu L}$ by increasing $K$. The probability outside the central set is at most $h^{-A-4}$ by the Poisson exponential moment bound, increasing $C$ first if needed. Explicitly, deviations $y\le\mu$ have two-sided probability at most $2e^{-y^2/(3\mu)}$ for the shifted Poisson with mean parameter at most $\mu$. Consequently $\mathbb E p((Z-\mu)/\sqrt{\mu L})=1+O(h^{-A-3})$.

**[PROVED]** The panel average of $p$ has this mean and variance $O(e^{-A_1 L^2})$ for each fixed $A_1$ by (11) applied to two labels. This proves the first inequality of (8) by the triangle inequality. The second follows from $\Phi_c\le\Phi$. At $x'\ge\mu$, either $t\ge2j/\mu$, in which case $f$ on the real count axis is decreasing there since $\sum_{l<j}1/(x'-l)\le2j/\mu$, or $a_0m\le\mu t<2j$. In the second case growth for extremely large counts need not be bounded pointwise when $z$ is near 1. The upper-tail support assertion is therefore restricted to the terminal tilt $z=s$ and to $z=0$, where $t\ge2j/\mu$ always holds eventually.

### Larger $Q$

**[PROVED]** Still conditional on $\mathcal G$, the uniform-name bound at all depths is
$\mathbb E|(X/\mu)-1|^2\le 1/\mu+O_{A_0}(h^{-A_0})$
with arbitrary $A_0$. Here is a derivation avoiding a cutoff depending on the mean. At $j'=h-k$, apply the regular-tuple calculation (17) of Arithmetic Covering with two positions assigned to the same uniform name. The preceding slot-count changes apply even at $j'=0$ since $\binom{j'}d\le\binom hd$, and normalized regular tuple counts do not require a polynomial mean. The exceptional fraction of pairs is at most $n^{-1-\zeta}$ by its Lemma 2. A fixed such pair hits the same independent uniform name with probability at most $2^{-j'}$ even on $\mathcal G$. Thus its total contribution normalized by $\mu^2$ is at most $2^{j'} n^{-1-\zeta}\le n^{-\zeta}$. This proves the claimed bound by $\mathbb E X=\mu$ and $X^2=(X)_2+X$.

**[PROVED]** For $Q>h^D$ take $D>4A+30$. The chance of relative deviation exceeding $h^{-A-4}$ is $O(h^{-A-4})$ by Chebyshev and a sufficiently large $A_0$. On its complement, expanding the log of the falling product and $t=a_0/Q+O(Q^{-2})$ gives
$$
 |\log\Phi(X)|\ll_B (m+j)h^{-A-4}+ j^2/\mu +(m+j)/Q+(m+j+j^2)/n.
$$
The exceptional part costs at most $h+1$ times its probability. This proves (8) also for these $Q$. Choose $D$ first and then use (11) for this fixed exponent. Finally, at any depth, $|D_c-1|\le h+1$ on $\mathcal G^c$. Its unconditional contribution is $O(h^{-A})$ by taking $N>A+2$. Monotonicity transfers the lower bound in (8) without any need to upper bound the unbounded excess there. This completes the unconditional proof of (8).

**[PROVED] Mark transfer.** At panel level, replacing $g_v(V_y)$ by $\mathbf1_{\{U=v\}}/(v+1)$ changes only the $U$ absent names. The sum of the absolute differences over all names and marks is at most $U(1/U+1/(U+1))\le2$ for $U>0$, zero otherwise. The cap thus costs at most $2h/n$ in this replacement, and the same operation on the centering terms costs $2/n$. With the new marks, summing over $v$ costs at most $\mathbb E|D_c-1|$. Use $g_*=\sum_v g_v$ and restore the actual marks. This gives (9), and splitting $\Phi$ into $\Phi_c+(\Phi-h)_+$ proves (10).

### The initial end of the differential equation

**[PROVED] Under (D).** Put $\sigma=b/(2\log 2)$. For every fixed $B>0$, $0<\beta<\sigma$ and $0<\kappa<\min(\sigma/2,\sigma-\beta)$,
$$
 \sup_{\substack{1/m\le t\le\beta L^2/m\\ 0\le j\le BL}}
 \mathbb E\left|B^{(j)}(e^{-t})/R^{(j)}(e^{-t})-1\right|
 \ll e^{-\kappa L^2}. \tag{12}
$$
Here $B^{(j)}$ denotes the panel polynomial derivative, not a power of the fixed constant. By (2) the sum of absolute marked ratio errors over all $v$, and the aggregate error, have this same bound. The lower cutoff on $t$ avoids claiming raw factorial control on clipped histories.

**[PROVED] Proof.** Choose $c<b$ with $\kappa<c/(4\log 2)$ and $\kappa+\beta<c/(2\log 2)$, and use (11) with $Q=1$ and $\mu=m$. Here (D) removes the exceptional set, whose polynomially small probability alone would not justify (12). Write $w=(X^*-m)/m$. After factoring out $m^j e^{-t(m-j)}$, the integrand is
$$
 f(w)=\prod_{\ell<j,\ \ell\ge0}(1+w-\ell/m)\,e^{-tmw}.
$$
On radius $1/L$ its modulus is $\exp(O(L))$. For $|w|\le1/(2L)$ the Taylor error at degree $\lfloor r/2\rfloor$ is at most $\exp(O(L))(L|w|)^{\lfloor r/2\rfloor+1}$ up to a constant. Its expectation is at most $\exp(-(c/(4\log 2)+o(1))L^2)$ by the centered moment above. Outside this interval the Taylor polynomial costs at most $\exp(O(L))(r+1)(2L|w|)^r$. The tail probability is at most $\exp(-(c/(2\log 2)+o(1))L^2)$. For any actual count, on the lower side $|f|\le e^{\beta L^2}$ and on the upper side $(1+w)^j e^{-w}\le\exp(O_B(L\log L))$ since $tm\ge1$. Thus this same tail estimate covers the removal of the clip. As above, use the two-label estimate to concentrate the polynomial average and compare with its Poisson expectation. The factor $n m^j e^{-t(m-j)}/R^{(j)}(e^{-t})$ is bounded, since $m(e^{-t}-1+t)=o(1)$ and $jt=o(1)$. This proves (12).

## 4. A nonnegative test on disjoint completions

**[PROVED] A finite comparison.** Let $\mathcal C$ be the $h-1$ retained rows of a uniform deletion and let $p,q$ be distinct uniform extensions, in order, from $M=P-h+1$ unused primes. Write $U_p,U_q$ for their hole counts. Put $D_{pq}=1$ if the sets of missing prefixes are disjoint, zero otherwise. The event $D_{pq}=0$ has probability $\rho$ in Arithmetic Covering. For each unused $p$ let $A_y(p)$ indicate that prefix $y$ has a missing child. Write $d_y=\sum_p A_y(p)$ and $d_{yz}=\sum_p A_y(p)A_z(p)$. Then
$$
 \operatorname{Cov}_{p\ne q}(A_y(p),A_z(q)\mid\mathcal C)
 =-\frac{d_{yz}/M-d_y d_z/M^2}{M-1}. \tag{13}
$$
This follows by subtracting the excluded diagonal. Both signs occur even for disjoint nonempty fibers in the original prime list. At $h=3$, $Y=27$, $T=16$, take the two prefixes $(+,-)$ and $(+,+)$. For core $(29,31)$ their witness sets both equal $\{41\}$. For core $(29,37)$ the sets are $\{47\}$ and $\{43\}$ respectively. The two covariances in (13) are $-1/25$ and $1/100$. Thus generic negative association does not apply. This finite failure alone says nothing about the limiting sign.

**[PROVED] Theorem 3.** Let $I=[1-\min(1/2,1/(2\lambda)),1]$, let $\langle\cdot\rangle$ denote normalized Lebesgue average over $I$, and put $p_z=e^{\lambda(z-1)}$. Define
$$
 {\cal R}_z(a,b)=p_z(a+b)-ab,\quad
 c_\lambda=\langle p_z^2\rangle,\qquad
 S_0=\frac{M-1}{M}\mathbb E\langle D_{pq}\,
      {\cal R}_z(z^{U_p},z^{U_q})\rangle .
$$
For $a,b\in[0,1]$, $0\le{\cal R}_z(a,b)\le1$ because its four corner values are $0,p_z,p_z,2p_z-1$ and $p_z\ge e^{-1/2}$. Put $G_\mathcal C(z)=M^{-1}\sum_p z^{U_p}$. The exact gap is
$$
 \begin{aligned}
 c_\lambda-S_0
 ={}&\mathbb E\langle (G_\mathcal C-p_z)^2\rangle\\
 &+\frac{M-1}{M}\mathbb E\langle(1-D_{pq}){\cal R}_z(z^{U_p},z^{U_q})\rangle
 +\frac1M\mathbb E\langle{\cal R}_z(z^{U_p},z^{U_p})\rangle .
 \end{aligned} \tag{14}
$$
In particular $S_0\le c_\lambda$ unconditionally. The reverse lower limit $\liminf S_0\ge c_\lambda$ suffices for the Poisson–Gumbel assertion without a preliminary tightness hypothesis. Under (D) it is equivalent to Arithmetic Covering (6).

**[PROVED] Proof.** Restoring the diagonal in the ordered sum gives $2p_z G_\mathcal C-G_\mathcal C^2$. This proves (14) with all three terms nonnegative. Vanishing mean squared discrepancy implies mean conditional TV convergence. To prove this, any sequence of probability masses whose generating functions approach $p_z$ in $L^2(I)$ has a subsequence converging coordinatewise to a subprobability mass, by diagonal extraction. On compact subintervals inside $[0,1)$ the geometric tail bound gives uniform convergence to its generating function. Uniqueness of analytic functions forces the limiting coefficients to be Poisson, hence sum to one. Truncation then gives TV convergence. Thus for every fixed positive TV distance the infimum of the squared discrepancy is positive. Apply Markov and use TV bounded by one. This argument also rules out escape of mass to infinity.

**[PROVED] Under (D).** Conversely, use Arithmetic Covering (5) with its exponent $\eta>0$. On a shared pair with both counts above $h^\eta$, the average over $I$ of the reward is at most $2/(|I|(1+h^\eta))$, by integrating the two powers. The remaining shared pairs have probability at most $h^{-\eta+o(1)}$ by (5) and exchangeability. Thus the last two terms in (14) together are $O(h^{-\eta+o(1)}+1/M)$ independent of tightness. The first is bounded by the mean conditional TV up to an absolute constant. Arithmetic Covering (6) now gives the equivalence. Mean conditional convergence implies the marginal convergence by averaging. At every fixed $x$, $\{T_*\le T\}=\{U=0\}$, giving the Gumbel limit if the criterion is met.

### An explicit logarithmic row comparison

**[REDUCED]** Take $k_*=\lceil\log_2(Kh/L)\rceil$ with $K$ from Theorem 2 for $A=3$. For large $h$ this is less than $h-1$. Use the same ordered list of $k_*$ distinct slots of the common core for both comparisons, retaining the final primes. At level $k$ omit the first $k$ of those slots in the analytic count, put $Q=2^k$, and for each retained name $w$ define
$$
 u_{p,k,w}=(1-1/Q)^{X_w(p)},\qquad
 A_{p,k}(z)=\prod_w (1-(1-z)u_{p,k,w})^Q.
$$
Only at $k=k_*$ use
$u_{p,k_*,w}=\min((1-1/Q)^{X_w(p)},h R(0)/n)$
instead. The product is a deterministic polynomial of the actual counts. It is not asserted to be their conditional law. The cap affects only the starting comparison statistic. It is absent from every terminal observation and from all inner levels. At $k=0$ the product is exactly $z^{U_p}$.

**[PROVED]** For $1\le k\le k_*$ put
$$
 S_k=\frac{M-1}{M}\mathbb E\langle {\cal R}_z(A_{p,k}(z),A_{q,k}(z))\rangle .
$$
At the coarse end Theorem 2 gives $\mathbb E|Q\sum_w u_{p,k_*,w}-R(0)|\ll h^{-3}$. Its marginal is the required uniform injection since the second extension can be summed out. Also
$\mathbb E[Q\sum_w u_{p,k_*,w}^2]=O_x(h/n)$
by the cap. The log expansion $\log(1-v)=-v+O(v^2)$ for $v\le1/2$ and the Lipschitz bound for the exponential on the negative axis give $\mathbb E\sup_{z\in I}|A_{p,k_*}(z)-p_z|\ll_x h^{-3}+h/n$. The identical estimate holds for the second prime. The reward is 1-Lipschitz in each argument, so
$$
 c_\lambda-S_0=\sum_{k=1}^{k_*}(S_k-S_{k-1})
       +O_x(h^{-3}+h/n+1/M). \tag{15}
$$
All summands compare bounded observables, with the disjoint indicator entering at level zero only. The first transition out of the capped level is included with its full cost. A sufficient condition is a uniform one-sided upper bound $o(1/\log h)$ for the expected increments, or just a nonpositive upper limit for their signed sum. No step replaces the old mark by a fresh prediction.

**[OPEN]** An upper bound of that precision for the sum in (15) has not been proved. A cap cannot be dropped from the starting estimate by invoking (8). Nor does a clean starting comparison prove that the first transition out of it is small. The significance of (15) is that the entire remaining comparison involves $O(\log h)$ layers of bounded functions, with a specific normalization and a one-sided target.

### A collision criterion with an arbitrarily slow cutoff

**[PROVED] Theorem 3A, finite identity.** Write $\pi_i=e^{-\lambda}\lambda^i/i!$ and $q_{\mathcal C,i}=M^{-1}\#\{p:U_p=i\}$. Define, for any nonnegative integer $K'$,
$$
 \begin{split}
 \Theta_{K'}={}&\frac{M-1}{M}\Pr(D_{pq}=1,\ U_p=U_q\le K')\\
 &-2\mathbb E[\pi_{U_p}\mathbf1_{\{U_p\le K'\}}]+\sum_{i=0}^{K'}\pi_i^2,\\
 W_{K'}={}&\mathbb E\sum_{i=0}^{K'}(q_{\mathcal C,i}-\pi_i)^2 .
 \end{split}
$$
Then the exact identity and a finite upper bound are
$$
 \begin{aligned}
 W_{K'}&=\Theta_{K'}+\frac{\Pr(U_p\le K')}{M}
    +\frac{M-1}{M}\Pr(D_{pq}=0,\ U_p=U_q\le K'),\\
 \mathbb E_{\mathcal C}d_{\rm TV}(q_\mathcal C,\pi)
 &\le \pi((l,\infty))+\sqrt{(l+1)W_{K'}}\qquad (0\le l\le K').
 \end{aligned} \tag{15a}
$$
**[PROVED] Proof.** Among the $M^2$ ordered pairs with the diagonal restored, the fraction with both counts $i$ is exactly $q_{\mathcal C,i}^2$. The diagonal fraction for this count is $q_{\mathcal C,i}/M$. Separate the disjoint and shared pairs and subtract the two linear terms. For the inequality write TV as $\sum_i(\pi_i-q_{\mathcal C,i})_+$, pay at most the Poisson tail after $l$, and apply Cauchy–Schwarz on the first $l+1$ coordinates and over cores. In particular the tail in this inequality is that of the reference, so no tightness of the observed counts was assumed.

**[REDUCED] Under (D).** For **any** integer sequence $K_h\to\infty$, however slowly, Arithmetic Covering (6) is equivalent to
$$
                       \limsup_h \Theta_{K_h}\le0. \tag{15b}
$$
This tests a single disjoint collision event and a bounded marginal average. It needs no off-diagonal count pairs $U_p\ne U_q$ in its pair term. When $K_h\le h^\eta$ the total error between $\Theta_{K_h}$ and $W_{K_h}$ is at most $1/M+h^{-\eta+o(1)}$, with $\eta$ as in Arithmetic Covering (5). Explicitly $\delta=1/(2a)-1$, $\tau=\log_2(4/3)$ and $\eta=\min(\tau/(4+\tau),\delta\tau/(8+\tau))$.

**[PROVED] Proof under (D).** Put $J_h=\min(K_h,\lfloor h^\eta\rfloor)$. The extra pair and constant terms are nonnegative, so
$$
 0\le W_{J_h}\le\Theta_{K_h}+2\sup_{j>J_h}\pi_j+1/M+h^{-\eta+o(1)}.
$$
This is where (5) enters. First let $h$ tend to infinity at fixed $l$ in (15a), then let $l$ tend to infinity. The converse follows from $\Theta_{K_h}\le W_{K_h}\le2\mathbb E d_{\rm TV}(q_\mathcal C,\pi)$ even without (D). The displayed criterion implies the two marginal conclusions. No converse from the marginal conclusions alone is claimed.

**[PROVED] Matching the row comparison.** Let $a_{p,k,i}=[z^i]A_{p,k}(z)$, and in $\Theta_{K_h}$ at levels $k\ge1$ replace the disjoint collision indicator by $\sum_{i\le K_h}a_{p,k,i}a_{q,k,i}$ and the marginal term inside the expectation by $\sum_{i\le K_h}\pi_i a_{p,k,i}$. Denote these scores by $\Theta^{[k]}$ and put $\Theta^{[0]}=\Theta_{K_h}$. Then unconditionally
$$
 \Theta_{K_h}=\sum_{k=1}^{k_*}\big(\Theta^{[k-1]}-\Theta^{[k]}\big)
              +O_x(h^{-3}+h/n+1/M). \tag{15c}
$$
Indeed, the coefficients of $1-u+uz$ and $\exp(u(z-1))$ have TV distance $u(1-e^{-u})\le u^2$ by summing the positive difference at degree one. Convolution by any nonnegative coefficient sequence of mass one contracts the sum of absolute coefficients. Telescope the product at $k_*$ using these two facts. The distance between two Poisson coefficient sequences is at most the absolute difference of their parameters, by convolving the smaller with the Poisson law of the difference. Thus
$$
 \mathbb E d_{\rm TV}(a_{p,k_*},\pi)
 \le \mathbb E\left[Q\sum_w u_{p,k_*,w}^2+
          |Q\sum_w u_{p,k_*,w}-\lambda|\right]
 \ll_x h^{-3}+h/n.
$$
The collision and linear forms are Lipschitz in the sum of absolute coefficient differences, uniformly in the cutoff. Substitution of $\pi$ for both coefficient sequences gives exactly $-M^{-1}\sum_{i\le K_h}\pi_i^2$. This proves (15c). The starting comparison uses only algebra on polynomials of observed counts. Neither the distribution of row primes nor the column order is changed.

**[OPEN]** The new inequality still required is the upper sign in (15b), or equivalently that the sum of the bounded differences in (15c) have nonpositive upper limit. In particular (15a) gives a lower bound on $\Theta$ up to explicit errors and cannot supply that upper sign. No inequality here estimates it by zero on the basis of numerical convergence.

## 5. Removing zero and singleton contributions from the data

**[PROVED]** Let $A_i=\#\{y:N_y=i\}$ and $B_+(z)=\sum_{i\ge1}A_i z^i$. Write $R_1=R$ and $R_2(z)=(n)_2(1+2(z-1)/n)^T$. For $v\ge0$ put
$$
 \begin{split}
 A_v^+(z)&=\frac{\mathbb E[\mathbf1_{\{U=v\}}
           (B_+(z)^2-B_+(z^2))]}{v+1},\\
 C_v^+(z)&=\mathbb E[\mathbf1_{\{U=v+1\}}(B_+(2z)-2B_+(z))],\\
 P_v(z)&=A_v^+(z)-C_v^+(z),\\
 D_v^+(z)&=P_v(z)-\frac{q_v}{v+1}R_2(z)+q_{v+1}R_1(2z).
 \end{split} \tag{16}
$$
Here $A_v^+$ and $C_v^+$ have nonnegative coefficients. The first counts two different occupied labels in order. The second weights a word hit $i$ times by $2^i-2$, the number of ordered splits of those positions into two nonempty parts. No word is reassigned in the prime table. Both polynomials have a double zero at the origin. In particular a pair of singleton labels can contribute at degree two, but neither an unhit word nor a total of one hit contributes.

**[PROVED]** To relate (16) to the original marks, sum over two ordered different labels $y,w$ with $V_{yw}$ the number of holes outside them. Define
$$
 J_v(z)=\mathbb E\sum_{y\ne w}
  \frac{\mathbf1_{\{V_{yw}=v\}} z^{N_y+N_w}}{(v+1)(v+2)} .
$$
Both missing contribute $q_{v+2}$, exactly one missing contributes $2\mathbb E[\mathbf1_{\{U=v+1\}}B_+(z)]/(v+2)$, and both occupied contribute $A_v^+(z)/(v+2)$. Equation (2) therefore gives
$$
 P_v(z)=(v+2)\{J_v(z)-M_{v+1}(2z)\}. \tag{17}
$$
This cancellation holds separately on every panel before taking any absolute value. The comparison terms in (16) use the actual $q_v$, without replacing them by a conjectured law.

**[PROVED]** Use an additional aggregate index $\Sigma$ for the sum over $v$ of each expression in (16). Set $r=2m$, $w=H/r=s/2$ and
$$
 \delta_v=q_{v+1}-\frac{\lambda}{v+1}q_v.
$$
The double zero gives, exactly,
$$
 {\cal L}_r D_v^+=
 (1+n/(n-1))R_1(0)q_{v+1}
 -(1+n/(n-2))R_2(0)\frac{q_v}{v+1}
 =2\lambda\delta_v+e'_v,\qquad \sum_v|e'_v|=O_x(h/n).
 \tag{18}
$$
The last estimate follows from $R_i(0)=\lambda^i+O_x(h/n)$ for $i=1,2$. The sum does not pay a factor $n$ since both coefficient sequences have mass at most one.

**[REDUCED] Theorem 4, signed sufficient criterion.** At the single tilt $w$ set $J=d+1$ and for $g=v$ or $\Sigma$ define
$$
 E_{g,j}=\frac{(D_g^+)^{(j)}(w)}{r^j e^H},\qquad
 B_{g,J}=\frac{(A_g^+)^{(J)}(w)+(C_g^+)^{(J)}(w)}{r^J e^H}.
$$
Suppose for each fixed $v$ and for $\Sigma$ that
$$
 \max_{j\le d}|E_{g,j}|=o(\sqrt H\,e^{-2H}),\qquad
 B_{g,J}=O_g(e^{\xi H}),\quad
 \xi<3.6\log(3.6/e)-1=0.01136\ldots . \tag{19}
$$
Then the full Poisson–Gumbel assertion follows without any further hypothesis. The first test concerns a signed difference. A uniform $O_g(e^{-2H})$ estimate is enough there. The second test is a separate envelope for one positive derivative, with a small but strictly positive margin.

**[PROVED] Proof.** Apply (3) at $\nu=r$ and $z=w$. By the two parities, the error for each of the four nonnegative terms of (16) is at most the difference $S_{d+1}-S_d$. Both scaled reference derivatives at order $J$ are $O_x(1)$ after division by $r^J e^H$. Consequently
$$
 |{\cal L}_r D_g^+|
 \le e^H\left|\sum_{j=0}^d\frac{(-H)^j}{j!}(1-j/H)E_{g,j}\right|
 +e^H\frac{H^J}{J!}(J/H-1)(B_{g,J}+O_x(1)). \tag{20}
$$
The first term is at most $e^{2H}\max|E_{g,j}|/\sqrt H$ by the Poisson deviation bound in §1. The second is bounded by $\exp((1+3.6\log(e/3.6)+\max(\xi,0)+o(1))H)$ up to a constant. This gives $\delta_v\to0$ for every fixed $v$ and $\sum_v\delta_v\to0$ by (18). The negative tail costs at most $\lambda/(K+1)$ for $v\ge K$, so $\sum|\delta_v|\to0$. Iteration of the recurrence gives TV distance at most $e^\lambda\sum|\delta_v|$ as in Arithmetic Covering §7. This completes the implication.

**[OPEN]** Neither hypothesis in (19) has been proved for the prime population. The proof identifies the precise cancellation missing from a positive-pin method. It permits a larger error than the original small-$o$ bound on the signed part, but tests a different statistic and requires the extra envelope. It is not a consequence of the ordinary moments in Arithmetic Covering.

## 6. A lower pin order at the actual tilt

**[PROVED] Theorem 5, scalar inversion.** Let $F$ be any polynomial with nonnegative coefficients, $u>0$, $c_F\ge0$ bounded, $H\to\infty$ and
$$
 D_H=\lceil 2H+4H^{2/3}\rceil+5,\quad
 a_j=(-1)^j e^{2H}\left(\frac{F^{(j)}(H/u)}{u^j e^H}-c_F\right)
 \quad(0\le j\le D_H).
$$
Extend $a$ by zero. If $\log(1+\|a\|_\infty)=o(H^{1/3})$, then for each fixed $k$
$$
 C_k=\frac{F^{(k)}(0)}{u^k}-c_F
       =(-1)^k C_0+o(1),\qquad C_0=O(1).
 \tag{21}
$$
If $\|a\|_\infty=o(1)$ then $C_0=o(1)$. The estimate uses the moments **after** weighting each count by the actual positive tilt. It is not a transfer from moments at $1$.

**[PROVED] Proof.** Write $z_0=H/u$ and define the positive measure
$$
 \nu_k(l)=\frac{z_0^l[z^l] F^{(k)}(z)}{u^k e^H}.
$$
Its $j$th falling factorial moment is $H^j(c_F+(-1)^{k+j}e^{-2H}a_{k+j})$ for $k+j\le D_H$. For any polynomial $f$ of degree at most $D_H-k$, Newton interpolation gives the exact identity
$$
 \nu_k(f)-c_F\mathbb E f(X)
 =(-1)^k\mathbb E[(-1)^X f(X)a_{k+X+Y}], \qquad
 X,Y\text{ independent with law }{\rm Pois}(H).
 \tag{22}
$$
Indeed expand $f(l)=\sum_j\binom lj\Delta^j f(0)$ with $\Delta f(l)=f(l+1)-f(l)$. In the signed expectation group terms by $j=X+Y$ and use $\sum_{l\le j}\binom jl(-1)^l f(l)=(-1)^j\Delta^j f(0)$. Higher differences vanish. These two auxiliary variables just evaluate deterministic sums.

**[PROVED]** Take $d_0=\lceil H+H^{2/3}\rceil$,
$$
 Q(l)=\sum_{j=0}^{d_0}(-1)^j[t^j]e^{-Ht}(1+t)^l,\qquad
 A=Q(0)=\sum_{j=0}^{d_0}H^j/j!.
$$
The two polynomials $(1-l)Q(l)^2$ and $Q(l)^2$ bracket $A^2\mathbf1_{\{l=0\}}$ on nonnegative integers. For $X$ as above,
$$
 \mathbb E Q(X)^2=A,\qquad
 \mathbb E XQ(X)^2=H^{d_0+1}/d_0!.
$$
For the first equality multiply the two generating functions and take the expectation to obtain $e^{Htw}$. For the second, $\mathbb E XQ(X)^2=H\mathbb E Q(X+1)^2$ and the shift cancels all degrees except $d_0$ in the alternating sum. Both polynomials have absolute value at most $lQ(l)^2$ for $l\ge1$. In (22) the contribution at $X=0$ on the right is exactly $(-1)^ke^{-H}A^2 b(k)$, where $b(k)=\mathbb E a_{k+Y}$. Keeping that term before taking bounds gives
$$
 |C_k-(-1)^k b(k)|
 \le(c_F+\|a\|_\infty)
 \frac{H^{d_0+1}}{d_0!\,e^{-H}A^2}
 =o(1) \qquad (k+2d_0+1\le D_H).
 \tag{23}
$$
Indeed $e^{-H}A\to1$ by Chebyshev and Stirling's formula gives $\log(H^{d_0+1}e^{-H}/d_0!)=-(1/2+o(1))H^{1/3}$. This proves the last assertion of the theorem and already handles a uniform $O(1)$ bound for $a$, since shifting a Poisson mass by one costs $O(H^{-1/2})$ in total variation by unimodality.

**[PROVED]** To allow larger errors, put $B_0=\log(1+\|a\|_\infty)+\log H$, $t_0=\lceil4B_0\rceil$ and $R_0=\lfloor\epsilon\sqrt{Ht_0}\rfloor$ with small fixed $\epsilon>0$. Then $t_0=o(H^{1/3})$ and $R_0=o(H^{2/3})$, so (23) is uniform up to $R_0$. Write the law of $Y$ as the convolution of $t_0$ Poisson laws of mean $H/t_0$. Put one difference on each factor. Its absolute coefficient sum is twice its largest mass, at most $C\sqrt{t_0/H}$ by Stirling. Thus
$$
 \|\Delta^{t_0} b\|_\infty\le e^{B_0}(C\sqrt{t_0/H})^{t_0}.
$$
The Newton polynomial $P_0$ through the sites $0,\ldots,t_0-1$ differs from $b$ at integer sites up to $R_0$ by at most $\binom{R_0}{t_0}\|\Delta^{t_0} b\|_\infty\le e^{B_0}(e C\epsilon)^{t_0}=o(1)$. This remainder bound follows by summing the $t_0$th differences with weights $\binom{l-i-1}{t_0-1}$ for $0\le i\le l-t_0$ at site $l$. Since $C_k\ge-c_F$, the polynomial is bounded below at even sites and above at odd sites. The classical Markov polynomial inequality on $[0,R_0]$ gives
$$
 \|P'_0\|_\infty\le 2t_0^2\|P_0\|_\infty/R_0=o(1)\|P_0\|_\infty .
$$
A positive maximum in absolute value has an odd integer within distance two, and a negative one has an even integer that close. The one-sided bounds at these integers imply $\|P_0\|_\infty=O(1)$. Hence $b(k)-b(0)=o(1)$ for each fixed $k$, proving (21).

### Two sufficient arithmetic comparisons

**[REDUCED] First comparison.** In Arithmetic Covering (28) it suffices to test $0\le j\le D_H$ in place of $0\le j\le d+1$ for $g_*$ and each $g_v$, retaining the original little-$o$ precision. Indeed take $F=M_g$, $u=m$, $c_F=\lambda b_g$. At these orders
$$
 R^{(j)}(H/m)/(m^j e^H)=\lambda+O_x((h+j+j^2)/n)
$$
by expanding the exact binomial reference. The error remains negligible after multiplication by $e^{2H}$. Theorem 5 gives $M_g(0)=\lambda b_g+o(1)$. For the fixed marks this is the individual Poisson recurrence up to $o(1)$ by (2). For $g_*$ it is $\sum_v\delta_v=o(1)$ up to $O_x(1/n)$. Use the negative-tail argument following (20). The reduced order lies strictly inside the earlier moment range for every $\theta<b/(2\log 2)$, though that range does not by itself control these tilted quantities.

**[REDUCED] Second comparison.** For $r=1,2,3$ set
$$
 F_r(z)=\mathbb E\sum_{y_1,\ldots,y_r}^{\rm ordered,\ distinct}
                  z^{N_{y_1}+\cdots+N_{y_r}}.
$$
Assume the larger tolerance $\log(1+\|a\|_\infty)=o(H^{1/3})$ of Theorem 5 separately for the following polynomials, with the indicated parameters.

| Polynomial | $u$ | $c_F$ |
|---|---:|---:|
| $F_r$ for $r=1,2,3$ | $rm$ | $\lambda^r$ |
| $M_v$ for each fixed $v$ | $m$ | $\lambda b_v$ |

**[PROVED] Implication.** These hypotheses imply the full Poisson–Gumbel assertion, without a separate $g_*$ comparison. The additional tests involve unmarked unions and they are assumptions. We prove that they remove the possible alternating residual in (21).

**[PROVED]** Put $W=A_1/m$, $J_2=2A_2/m^2$ and $B_{r,k}=F_r^{(k)}(0)/(rm)^k$. By counting the zero-, one- and two-hit configurations,
$$
 \begin{aligned}
 B_{r,0}&=\mathbb E(U)_r,\qquad B_{r,1}=\mathbb E[(U)_{r-1}W],\\
 B_{2,2}&=\tfrac12\mathbb E[UJ_2+W^2-W/m].
 \end{aligned}
$$
Theorem 5 gives boundedness of these quantities, $B_{r,0}+B_{r,1}=2\lambda^r+o(1)$ and $B_{2,2}=B_{2,0}+o(1)$. In particular $U$ is tight and $\mathbb E U^3,\mathbb E W^2$ are bounded. For the latter use $UJ_2\ge0$ and bounded $\mathbb E W$. For the marks (2) and (21) give
$$
 \begin{aligned}
 \mathbb E[\mathbf1_{\{U=v\}}W]&=2\lambda q_v-(v+1)q_{v+1}+o(1),\\
 \mathbb E[\mathbf1_{\{U=v\}}J_2]&=(v+1)q_{v+1}+o(1).
 \end{aligned} \tag{24}
$$
Along a subsequence take limiting masses $q_v^\infty$. The second moments of $U$ converge by the third moment bound. The $UW$ tail on $U>K$ costs at most $B_{3,1}/(K-1)$ for $K>1$. Thus summing the first identity times $v$ and using $r=2$ gives $2\lambda^2=2\lambda\lim\mathbb E U$. It follows that $\mathbb E U\to\lambda$ and then $\mathbb E W\to\lambda$ by $r=1$.

**[PROVED]** At $r=3$ truncate the nonnegative sum $(U)_3+(U)_2 W$ to $U\le K$ before passing to the limit. The first line of (24) times $(v)_2$ cancels the cubic factorial terms except for $-(K+1)_3 q_{K+1}^\infty$, which tends to zero since the limiting law has finite third moment by Fatou. This gives $2\lambda^3\ge 2\lambda\lim\mathbb E(U)_2$. The second line of (24) times $v$ and Fatou give $\liminf\mathbb E[UJ_2]\ge\lim\mathbb E(U)_2$. The formula for $B_{2,2}$ therefore implies
$$
 \limsup\mathbb E W^2\le\lim\mathbb E(U)_2\le\lambda^2.
$$
Thus $W\to\lambda$ in mean square. Substitution into the first line of (24) gives $(v+1)q_{v+1}^\infty=\lambda q_v^\infty$. Tightness normalizes these probabilities. Every limiting law is Poisson and the completion event has the claimed limit.

**[OPEN]** The prime-table estimates in both comparisons remain unproved under (D). The second comparison weakens the required precision and adds three union tests. No step promotes the untilted factorial moments to these tilted estimates.

## 7. Exact checks and finite measurements

**[PROVED] Scope of the finite checks.** All rows come from $(h^3,2h^3]$. The clock has $x=0$. Each table starts at the first allowable column prime and keeps the increasing order. The generator enumerates all ordered cores and all ordered pairs of different completion primes at $h=3,4$. A separate Python generator by trial division and Euler's criterion reconstructs these two full tables, compares every terminal occupancy histogram and every core's joint count and sharing histogram, and checks (13) on nonempty distinct prefixes. All these equality checks use integers or fractions.

**[PROVED]** The rational replay also checks the Taylor signs and the finite bound (1), the marked intercepts, the fair-split factor (6), the flow (7), the alternating perturbation, the square decompositions, (16)–(20) at the finite Taylor level, the polynomial sandwich and Newton identity in (22)–(23), and the union-count formulas leading to (24). For (14) the exact algebra uses rational $p_z=3/4$ at three rational nodes. For (15a) it uses a dyadic reference distribution to keep the arithmetic rational. For (22) it clears the common exponential and uses a rational centering constant. The same code uses the actual Poisson reference in the floating-point diagnostics. No finite computation verifies an asymptotic error exponent.

**[EMPIRICAL]** At larger heights the cores use a fixed seed and uniform draws without replacement within a core. Every completion and every ordered distinct pair of completions is evaluated. The number of sampled cores is the replication count. Millions of pairs from 32 cores are highly dependent. This table uses $K'=3$ in (15a), $\lambda=1$ and averages over the enumerated or sampled cores. TV uses the complete empirical conditional law at each core, including counts above three. The bound uses $l=3$.

| $h$ | Cores | Ordered pairs | $\Theta_3$ | Shared equal term | Diagonal | $W_3$ | Mean TV | TV bound |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 42 | 840 | −0.037867 | 0.038095 | 0.200000 | 0.200228 | 0.363231 | 0.913925 |
| 4 | 1,716 | 154,440 | −0.108871 | 0.113217 | 0.100000 | 0.104345 | 0.255976 | 0.665039 |
| 8 | 96 | 437,376 | −0.009299 | 0.024014 | 0.014575 | 0.029291 | 0.134830 | 0.361279 |
| 10 | 64 | 1,008,000 | −0.006782 | 0.013785 | 0.007810 | 0.014812 | 0.098701 | 0.262398 |
| 12 | 48 | 1,948,896 | −0.005061 | 0.007125 | 0.004863 | 0.006927 | 0.070126 | 0.185440 |
| 14 | 32 | 3,105,024 | −0.003221 | 0.003954 | 0.003145 | 0.003878 | 0.050230 | 0.143536 |

**[EMPIRICAL]** The score at $h=14$ is negative. Restoring both corrections gives $-0.003221142+0.003953762+0.003145417=0.003878037$ up to rounding. Neither the sampled sign nor a fixed cutoff verifies (15b). For the illustrative row comparison the split is $\min(h-1,\lceil\log_2(h/\log h)\rceil)$, using constant 1 in place of the large asymptotic $K$. At $h=14$, from the terminal to the coarse end, the four low-count scores were $-0.003221142,-0.000594408,-0.000912193,-0.000925044$. They are not monotone. The upper endpoint discrepancy is included.

**[EMPIRICAL]** The numerical checks of (14)–(15) use the equally weighted eight midpoints of $[1/2,1]$ in place of a continuous average. The algebra of (14) is exact for this finite measure too. Eight nodes do not determine the entire distribution. At $h=14$ the corresponding gap is $0.009967833$, comprising $0.000478684$ from the square, $0.007601532$ from sharing and $0.001887617$ from the diagonal. The panel absolute deviation $\mathbb E|U-\lambda_h|$ on those cores is $0.731945$. The raw pooled deviation at $j=0$ is $0.812425$ at $H=0.3\log h$.

**[EMPIRICAL]** The replay records the capped and uncapped excesses through order two at the illustrative split, the $g_*$ row path at $s=1/3$, the pooled and marked initial errors at $t=\max(1,0.4L^2)/m$ and the aggregate positive-count test at $H=0.3\log h$. The displayed peak in the latter diagnostic also includes order $d+1$. The numerical tolerances in the verifier cover floating-point arithmetic only. They are separate from the asymptotic inequalities.

### Replaying the archive

**[PROVED] File checks.** The accompanying ZIP contains this manuscript, a C++17 generator, a Python 3 standard-library verifier, the three generated CSV files, the audit and a SHA-256 manifest. In a fresh extracted directory run

~~~sh
shasum -a 256 -c SHA256SUMS
python3 verify.py > local-audit.txt
cmp audit.txt local-audit.txt
mkdir regen
c++ -O3 -std=c++17 panels.cpp -o regen/panels
(cd regen && ./panels)
for f in panels.csv levels.csv pairs.csv
do
  cmp "$f" "regen/$f"
done
~~~

**[PROVED]** The manifest checks the contents against the included hashes. For independent reproduction the C++ program rebuilds all prime lists and histograms from scratch, without network access. The Python verifier uses assertions, so run without optimization. Floating-point last digits in the log may depend on the platform. The integer histograms are the main reproducibility check. The arithmetic proof uses Arithmetic Covering (9), (13)–(22) and its mixed-moment version. The equivalences under (D) also use its (5)–(6). These are explicit dependencies of the continuation.

**[OPEN] Boundary.** The unsigned comparison in (1) would suppress the fluctuations sought. The target still requires either a signed tilted estimate such as §6 or the upper sign in (15b). The unconditional calculation at the coarse end of (15c) does not determine the signed change across the remaining rows.

