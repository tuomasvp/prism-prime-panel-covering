# Prism | One-column stability under lower-tail conditioning

**Research continuation · 20 December 2026**

## 1. A lower-tail criterion with exceptions

**[PROVED]** Take $h=Y^{a+o(1)}$, $0<a<1/2$, $n=2^h$, $T=\lfloor n(\log n+x)\rfloor$ with fixed $x$. Use the actual increasing primes $\ell\equiv17\bmod32$ outside $(Y,2Y]$. Sample the $h+1$ ordered row primes uniformly without replacement from the $P$ primes in that dyad. Choose a uniform $(h-1)$-prefix and a uniform excluded corner in the remaining two directions. Let $I_i$ count a hit to the other three corners, $Z=\sum_{i\le T}I_i$, $p_0=3/(2n)$ and $\mu=Tp_0$. With a uniform held-out position $i$, put $R=Z-I_i$. All probabilities include this choice where appropriate. No column is moved or replaced. The shared-prefix probability satisfies $\rho\le 2n\Pr(Z=0)$ by summing the face and corner choices. The union bound is a sufficient route to $\rho=o(1)$.

**[PROVED]** Use natural logs. Input (D) means Dirichlet GRH including the zeta case. Input (E) means elliptic-curve RH and is not used. All statements using (D) identify it. In §§1–3 the count algebra is unconditional. The variance estimate attributed to the Millennium manuscript is used explicitly in §4. The list results in §6 use (D) and hold for every prescribed list under the stated size condition. No pool averaging enters those results. For comparison, the earlier “most lists” result requires a pool of size $L$ with $\log L/(\log h)^2\to\infty$.

**[REDUCED] Theorem 1.** Put $q_b=\Pr(I_i=1\mid R\le b)$. Any one of the following population conditions implies $\rho=o(1)$.

* **[REDUCED]** For some fixed $\epsilon>0$, $q_b\ge(2/3+\epsilon)p_0$ except at $o(\mu)$ indices below $\lfloor 2\mu/3\rfloor$.
* **[REDUCED]** $q_b\ge0.95p_0$ except at $o(\mu)$ indices in $0.08\mu\le b+1\le0.95\mu$. This needs no estimates nearer zero or nearer the mean.
* **[REDUCED]** For $m=\lfloor\mu\rfloor$,
$$
 \limsup\frac1\mu\sum_{b<m}(1-q_b/p_0)_+
 <\alpha_*-\frac{\alpha_*^2}{2}=0.09620443\ldots ,
 \qquad \alpha_*(1-\log\alpha_*)=1/3,\quad 0<\alpha_*<1 .
 \tag{1}
$$

**[PROVED]** The decisive distinction is between $R\le b$ and $R=b$. An exceptional equality level can carry the full exponent. The cumulative event has an automatic cap on the loss from such levels. The upper estimate for the void probability below pays no square-root factor.

### Exact recursion

**[PROVED]** Write $P_j=\Pr(Z=j)$, $W_b=\sum_{j\le b}P_j$, $A_b=\sum_{j\le b+1}jP_j$, $B_b=\sum_{j\le b}jP_j$. Assume $W_0>0$, since otherwise the target is immediate. Uniform choice of the held-out position gives
$$
 \Pr(I_i=1,R\le b)=A_b/T,\quad
 \Pr(I_i=0,R\le b)=W_b-B_b/T,\quad
 q_b=\frac{A_b}{TW_b+(b+1)P_{b+1}}.
 \tag{2}
$$
In particular $\alpha_b:=A_b/(\mu W_b)\ge q_b/p_0$. Put
$$
 G_b=\frac{W_{b+1}}{W_b},\quad
 L_b=\frac{\sum_{j\le b}W_j}{W_b},\quad E_b=\frac{L_b}{b+1},\quad
 z_b=\frac{A_b}{(b+1)W_b}.
$$
Summing by parts in this finite distribution gives $(b+1)W_{b+1}=A_b+\sum_{j\le b}W_j$. Therefore
$$
 \boxed{G_b=z_b+E_b,\quad G_b\ge1,\quad 0<E_b\le1,\quad
 L_{b+1}=1+L_b/G_b.}
 \tag{3}
$$
This operation uses cumulative integer counts. It requires no character expansion.

**[PROVED]** Define $\log_+ u=\log\max(1,u)$ for $u\ge0$. For any $1\le m<T$,
$$
 \sum_{b<m}\log_+ z_b
 \le \log(W_m/W_0)
 \le\sum_{b<m}\log_+ z_b+2\sqrt m .
 \tag{4}
$$
For the lower bound use (3). For the upper bound put $e_b=\log G_b-\log_+ z_b$. If $G_b\le1+E_b$ then
$\log G_b\le(G_b-1)/\sqrt{G_b}\le\sqrt{E_b(1-1/G_b)}$.
The first inequality follows from $2\sinh(u/2)\ge u$ for $u\ge0$. If $G_b\ge1+E_b$, the difference $\log G_b-\log(G_b-E_b)$ decreases in $G_b$ at fixed $E_b$. Its maximum there is $\log(1+E_b)\le E_b/\sqrt{1+E_b}$, again at most $\sqrt{E_b(1-1/G_b)}$. Now let $x_b=L_b(1-1/G_b)=1+L_b-L_{b+1}$. These numbers are nonnegative and $\sum_{b<r}x_b=r+1-L_r\le r$. The partial sums of $\sqrt{x_b}$ are at most $r$ by Cauchy. Summation with the decreasing weights $1/\sqrt{b+1}$ yields
$$
 \sum_{b<m}e_b\le\sum_{b<m}\sqrt{x_b/(b+1)}
 \le\sum_{b<m}(b+1)^{-1/2}\le2\sqrt m.
$$

**[PROVED] Sharpness for the converse.** To see why the square-root error cannot simply be erased from both sides, choose a scalar cumulative distribution with $W_m=1$ and $G_b=1+1/\sqrt{b+1}$ for $b<m$, determining $W_b$ backwards. The recursion (3) implies $L_b\ge\sqrt{b+1}$ by induction. Indeed, for $t=\sqrt{b+1}\ge1$, the next lower bound is $1+t^2/(t+1)=t+1/(t+1)\ge\sqrt{t^2+1}$. Thus $E_b\ge1/\sqrt{b+1}$, all $z_b\le1$ and the lower score is zero. But $\log(W_m/W_0)=\sum_{b<m}\log(1+1/\sqrt{b+1})=2\sqrt m+O(\log m)$. This establishes the leading constant for (4) over general scalar laws. It does not assert such an extremizer in the prime experiment.

**[PROVED]** The score using only the ordinary conditional odds
$$
 S_m=\sum_{b<m}\log_+\frac{Tq_b}{(b+1)(1-q_b)}
$$
differs from $\sum\log_+z_b$ by a number in $[0,m^2/(T-m)]$, since the odds in the summand are $z_b/(1-B_b/(TW_b))$ and $0\le B_b/W_b\le b$. In particular
$$
 \boxed{\quad\rho\le2nW_m\exp\{-S_m+m^2/(T-m)\}.\quad}
 \tag{5}
$$
The $2\sqrt m$ remainder belongs only to the converse estimate in (4). A still simpler lower score is $\sum_{b<m}\log_+(\mu q_b/((b+1)p_0))$. This pays neither remainder in the sufficient direction.

### Why the three tests work

**[PROVED]** Set $u_b=(b+1)/\mu$. Each good level with $q_b/p_0\ge c$ contributes at least $\log_+(c/u_b)$. For $r$ omitted levels the maximal loss against this lower comparison occurs at the first $r$ indices and is at most $r\log(e c\mu/r)$ for $r<c\mu$. It is $o(\mu)$ for $r=o(\mu)$. Taking the larger cutoff when needed, the first two tests give lower scores per unit $\mu$ of at least
$$
 \int_0^{2/3}\log(c/u)\,du
 =\tfrac23(1+\log(3c/2))>\tfrac23,\qquad
 \int_{0.08}^{0.95}\log(0.95/u)\,du=0.67204517\ldots>\tfrac23 .
$$
Use $W_m\le1$ and $\log(2n)=2\mu/3+O_x(1)$ in (5).

**[PROVED]** For the third test, relative to the reference $\log(1/u)$ the loss at $0<u\le1$ from a hit ratio $c\ge0$ is at most
$$
 \min\left(\log(1/u),\frac{\log(1/u)}{1-u}(1-c)_+\right).
$$
For $u\le c\le1$ this follows from convexity of $-\log c$ on the chord from $u$ to 1. The other cases are immediate. The coefficient $\log(1/u)/(1-u)$ decreases in $u$, with value 1 at the right endpoint by continuity. Thus the loss under a total deficit constraint is maximized by allocating the deficits to the lowest levels first, up to $1-u_b$ each. This follows by transferring any positive amount from a later level to an earlier unsaturated one. The limiting cost through $u=\alpha$ is $\alpha-\alpha^2/2$ and the limiting loss is $\alpha(1-\log\alpha)$, by the Riemann sums or Stirling. The reference score divided by $\mu$ tends to one. Hence (1) leaves a strict margin above $2/3$. This constant is sharp for this scalar loss allocation. No optimality for arithmetic panels is asserted.

### Why the equality-level exception rule needs repair

**[PROVED]** If $q_b^{=}$ denotes conditioning on $R=b$, the exact odds are
$$
 \frac{q_b^{=}}{1-q_b^{=}}=
 \frac{(b+1)P_{b+1}}{(T-b)P_b}
 =\frac{p_0}{1-p_0}\frac{r_{b+1}}{r_b},\qquad
 r_b=P_b/\Pr({\mathrm{Bin}}(T,p_0)=b).
 \tag{6}
$$
Thus the correct unaveraged sum uses log odds. Replacing it by a count of exceptions loses the entire cost of a possible jump at zero.

**[PROVED]** To test that logical implication, start from the binomial mass and add $1/n$ at zero. Let $a=\lfloor\mu\rfloor+2$. At $a,a+1,a+2$ subtract $n^{-1}$ times the Lagrange coefficients for evaluation at zero on those three nodes. They are $O(\mu^2)$ and the original masses there are $\asymp\mu^{-1/2}$. The resulting scalar mass is positive for large $h$, normalized, and has exactly the same mean and variance. It gives $q_b^{=}=p_0$ for every $1\le b<\lfloor\mu\rfloor$ if the position is held out uniformly from a count of that size. But $2nP_0\to2$ and $q_0^{=}/p_0=O(n^{-1/2})$. Its single exceptional logarithmic defect is of order $\tfrac12\log n$. Even the entropy of conditioning on each such level is $O(\log n)$. This scalar calculation isolates a logical issue in the exception rule. It makes no claim that the resulting distribution is realized by primes. It also shows why the old entropy criterion (19) cannot be equated to an arithmetic average of equality-level probabilities.

### An arbitrarily narrow one-sided test

**[PROVED]** The entire lower tail need not be given equal weight. For $0<\eta\le1$ let
$$
 f_b(j)=\eta^{b-j}\mathbf1_{\{j\le b\}},\quad
 W_b^\eta=\mathbb E f_b(Z),\quad
 q_b^\eta=\frac{\mathbb E[I_i f_b(R)]}{\mathbb E f_b(R)} .
$$
Take $f_b(j)=0$ directly for $j>b$. At $\eta=1$ the original cumulative comparison returns. Choosing $\eta=1/16$ suppresses a level $l$ below the cutoff by $16^{-l}$. These weights apply to exact observed counts.

**[PROVED]** Write $A_b^\eta=\sum_{j=1}^{b+1}j\eta^{b+1-j}P_j$. Uniform deletion gives $Tq_b^\eta\mathbb E f_b(R)=A_b^\eta$, with $\mathbb E f_b(R)\ge(1-b/T)W_b^\eta$. Also $(b+1)W_{b+1}^\eta\ge A_b^\eta$ and $W_{b+1}^\eta\ge\eta W_b^\eta$. Thus
$$
 \frac{W_{b+1}^\eta}{W_b^\eta}
 \ge \max\left(\eta,\frac{T-b}{b+1}q_b^\eta\right).
 \tag{7a}
$$
In the first test of Theorem 1 take $k=\lfloor2\mu/3\rfloor$ and let $r$ be the number of exceptions. For $c>2/3$, the least possible total log gain through $k$ under the comparison $q_b^\eta\ge cp_0$ on good levels is bounded below by
$$
 k\left(1+\log\frac{c\mu}{k}\right)
 - O(\log\mu+k^2/T) - r\log\frac{ec\mu}{r\eta}
$$
with the last term zero at $r=0$. This follows by Stirling and charging the $r$ largest omitted gains. Hence the first test remains sufficient for any fixed $\eta>0$. It even permits $\eta=\eta_h\downarrow0$ provided $r=o(\mu)$ and $r\log(1/\eta_h)=o(\mu)$. The exact-level endpoint $\eta=0$ loses the automatic floor. The middle-band test above was proved with the common cumulative weights $\eta=1$. At smaller $\eta$, ignoring the levels before that band would cost up to $0.08\mu\log(1/\eta)$ and is not justified by this argument.

## 2. A signed replacement test on the original rows

**[PROVED]** Freeze a row slot to replace and all the other rows, the face, the corner and the index $i$. There are $M=P-h$ possible rows in that slot. For a test set of levels $D$ write $N$ for the number of these rows giving $R\in D$, $H$ for those also hitting $i$, and $V$ for all rows hitting $i$. Prime replacement is an ordered uniform pair of distinct rows from the pool. With expectation over the frozen data, the exact formulas are
$$
 \Pr(R'\in D\mid R\in D)=\frac{\mathbb E N(N-1)}{(M-1)\mathbb E N},\quad
 \Pr(I_i'=1\mid R\in D)=\frac{\mathbb E(NV-H)}{(M-1)\mathbb E N},
 \quad
 \Pr(I_i=1\mid R\in D)=\frac{\mathbb EH}{\mathbb EN}.
 \tag{7}
$$
In the event that the level set is preserved at both ends, either hit has the same weighted count $\mathbb E H(N-1)$. These formulas include exactly the missing diagonal. In particular conditioning a fresh row a second time on the same level gives the wrong original conditional law unless the extra factor $N-1$ is harmless.

**[PROVED]** Let $X$ denote the full state including the held-out index and face and $K$ the symmetric row replacement kernel. For $\nu=\mathcal L(X\mid R\in D)$,
$$
 d_{\mathrm{TV}}(\nu K,\nu)=1-\Pr(R'\in D\mid R\in D).
 \tag{8}
$$
Indeed, relative to the stationary measure the outgoing density is $K\mathbf1_D/\Pr(D)$ by reversibility, and is bounded above by the conditional density on $D$. Integrating the deficit there proves equality. Thus the loss in bounding the hit error by full TV is precisely the exit probability. The needed absolute scale is $o(p_0)$ for a vanishing relative error. The signed difference in (7) instead uses $\mathbb E(NV-MH)$ and retains cancellation between the two directed flows.

### A single-swap formula for cumulative conditioning

**[PROVED]** Write $J=\sum_i I_i I_i'$ for the intersection count of two adjacent panels, with the original directions held fixed. Direct summation over the held-out position gives
$$
 \begin{split}
 T\mathbb E[(I_i'-I_i)\mathbf1_{R\le b}]
 &=\mathbb E[(Z'-Z)\mathbf1_{Z\le b}]
       -\mathbb E[(Z-J)\mathbf1_{Z=b+1}]\\
 &=\mathbb E[(Z'-Z)\mathbf1_{Z\le b<Z'}]
       -\mathbb E[(Z-J)\mathbf1_{Z=b+1}].
 \end{split}
 \tag{9}
$$
The second equality cancels the transitions with both ends below the cutoff by exchangeability. The two nonnegative quantities are respectively an upward crossing and the hits lost on the first boundary level. Estimating the exit probability alone discards their difference.

## 3. What changing the corner can and cannot force

**[PROVED]** At a fixed face let $C$ be the count in the excluded corner, $O$ the count opposite it, and $A_1,A_2$ the two adjacent counts. Put $D=C+Z$. For fixed corner counts $n_1,\ldots,n_4$ and a uniform excluded corner, the exact cumulative numerator, multiplied by $4T$, is
$$
 \sum_{j=1}^4(D-n_j)\mathbf1_{\{D-n_j\le b+1\}}.
$$
The corresponding denominator multiplied by $4T$ is
$$
 T\sum_{j=1}^4\mathbf1_{\{D-n_j\le b\}}+
 (b+1)\sum_{j=1}^4\mathbf1_{\{D-n_j=b+1\}}.
$$
A face with all $D>b+1$ columns in one corner contributes positive denominator and zero numerator. Thus no positive pointwise lower bound follows from the four-corner partition alone. The quantities must be summed before forming the ratio.

**[PROVED]** Average over which one of the two corner coordinates is resampled and call the adjacent cell that can change to the excluded cell $A$. Then
$$
 A_b=2\mathbb E[A\mathbf1_{Z\le b+1}]+\mathbb E[O\mathbf1_{Z\le b+1}].
 \tag{10}
$$
Define $C_b=\mathbb E[C\mathbf1_{Z\le b}]$, $L_b^{\mathrm{adj}}=\mathbb E[A\mathbf1_{Z\le b+1}]$. At a single held-out position, a hit in the opposite or the other adjacent cell is mandatory regardless of the replacing prime. Only the pair of cells $C,A$ needs to be tested.

**[PROVED] Under (D).** For the fresh unused row, uniformly in the original panel and every fixed column, either requested sign has probability $1/2+O(D_h)$, where $D_h=h^{-\delta+o(1)}$, $\delta=1/(2a)-1$. This is the one-column instance of the atom estimate in Prism_Two_Frontiers §2, including removal of the sampled primes. Consequently
$$
 T\mathbb E[(I_i'-I_i)\mathbf1_{R\le b}]
 =\tfrac12(C_b-L_b^{\mathrm{adj}})+O\big(D_h(C_b+L_b^{\mathrm{adj}})\big).
 \tag{11}
$$
The signs in (11) use the old level and the new hit. A currently excluded position contributes at $Z\le b$ and a currently included one at $Z\le b+1$. The formula for exact levels replaces these two inequalities by equality. Neither formula requires equidistribution of the replacement conditional on preserving the old level.

**[REDUCED]** Equations (9)–(11) give a sufficient test on a restricted band. For instance, for $0.08\mu\le b+1\le0.95\mu$ outside $o(\mu)$ exceptions, the inequality
$$
 2 C_b+\mathbb E[O\mathbf1_{Z\le b+1}]
 -2(C_b-L_b^{\mathrm{adj}})\ \ge\ 0.95\,\mu W_b
 \tag{12}
$$
suffices by (3). It is possible to replace the last signed term by a bound from (9) and (11) if the error is controlled relative to $\mu W_b$. This is a decomposition of the needed estimate. Symmetry alone gives no such control.

## 4. A Gibbs test with a bounded integrand

**[PROVED]** Let $F(s)=\mathbb E s^Z$ for $0\le s\le1$. Use $0^0=1$ and assume $F(0)>0$. Define
$$
 \ell(s)=\frac{F'(s)}{\mu F(s)},\qquad
 d(s)=\frac{1-\ell(s)}{1+\ell(s)},\qquad
 a(s)=\frac{\mathbb E I_i s^R}{\mathbb E s^R}.
$$
These are statistics of the original population. Differentiating the finite polynomial and counting gives
$$
 \ell(s)=\frac{a(s)}{p_0[1-(1-s)a(s)]},\qquad
 -\log P_0=\mu\int_0^1\ell(s)\,ds.
 \tag{13}
$$
Thus the average of $a(s)/p_0$ exceeding $2/3$ by a fixed margin suffices. The averaging in (13) is over the real variable $s$. It does not weight the integer levels equally.

**[PROVED]** For $\bar d=\int_0^1 d(s)\,ds$ the tangent identity
$$
 \frac{1-v}{1+v}=\frac23-\frac{25}{18}(v-1/5)
        +\frac{25}{18}\frac{(v-1/5)^2}{1+v}
 \tag{14}
$$
is exact. At $v=0$ the last term is $1/18$. The quantity $d(s)$ is bounded by one in absolute value regardless of the probability of a level. The sufficient inequality $\limsup\bar d<1/5$ therefore tolerates arbitrary failures on sets of $s$ of length $o(1)$.

**[PROVED] Endpoint gain without (D).** The unconditional variance from Prism_Millennium_Program §3.6 is $\operatorname{Var}Z=O(\mu)$. For any fixed $0<c<1$ and $1-c\log\mu/\mu\le s\le1$, Jensen gives $F(s)\ge s^\mu\ge \mu^{-c+o(1)}$. Under density $s^Z/F(s)$, the absolute displacement of the mean from $\mu$ is bounded by $\sqrt{\operatorname{Var} Z/F(s)}=o(\mu)$, by Cauchy and $s^{2Z}\le s^Z$. Thus $\ell(s)=1+o(1)$ uniformly there. Use this estimate only on that band, retaining the nonnegative remainder elsewhere in (14). It follows that
$$
 \boxed{\quad
 2nP_0\ll_x
 \exp\left[\frac{25}{18}\mu(\bar d-1/5)
             -(c/18+o(1))\log\mu\right].\quad}
 \tag{15}
$$
In particular $\bar d\le1/5$ suffices, even allowing an excess of $\alpha\log\mu/\mu$ with fixed $\alpha<1/25$. No square-root loss enters this estimate.

**[PROVED] Under (D).** Equation (57) of the Millennium manuscript controls $\mathbb E_s Z$ at $s=e^{-u}$, $0\le u\le\beta(\log h)^2/\mu$ for each $\beta<\delta/(2\log2)$. This can also be seen from its centered moments, by Taylor expansion of $e^{-u(Z-\mu)}$ through $r-1$, with $r$ the largest even integer below $c_1\log_2 h$, $2\beta\log 2<c_1<\delta$. The error is bounded by
$$
 e^{u\mu}\frac{u^r}{r!}(C r\mu)^{r/2}
 \le\exp\left[\left(\beta-\frac{c_1}{2\log2}+o(1)\right)(\log h)^2\right].
$$
For the first derivative use one fewer Taylor order and the same centered moment. The Poisson comparison has the same error, and the moment discrepancies are exponentially small. Hence (15) holds with its saving replaced by $(\beta/18+o(1))(\log h)^2$. In particular the admissible excess is $\alpha(\log h)^2/\mu$ for any fixed $\alpha<\delta/(50\log 2)$.

**[PROVED] Why an entropy bound on the conditioned history is insufficient.** For $\nu_b=\mathcal L(X\mid R=b)$ its KL cost is exactly $-\log\Pr(R=b)$ when the event has positive mass. After projecting to the held-out hit, the Bernoulli divergence for reducing the rate to $c p_0$ is
$$
 D({\mathrm{Ber}}(cp_0)\Vert{\mathrm{Ber}}(p_0))
 =p_0(1-c+c\log c)+O(p_0^2).
$$
A total entropy allowance of order $\log n$ is far larger than this one-bit cost. Pinsker gives an absolute bound of order $\sqrt{\log n}$ before truncation, while the desired relative test has absolute scale $1/n$. The scalar example after (6) also shows failure of this inference with the binomial mean and variance imposed exactly. The pivot in (13)–(15) normalizes rates before integration.

**[REDUCED]** Define $e(s)=-\log(1-(d(s)_+)^2)$ with value $+\infty$ when appropriate. The condition $\int_0^1 e(s)\,ds\le\log(25/24)$ implies $\bar d\le1/5$ by Jensen applied to the increasing concave function $\sqrt{1-e^{-u}}$. This is a sufficient entropy estimate on the normalized sign. It differs from KL on the conditioning event.

## 5. From a sequence of genuine row swaps to the one-column score

**[PROVED] Theorem 2 under (D).** Choose a sufficiently large fixed $C=C(a)$ and $r=\lceil C h/\log_2 h\rceil$ distinct prefix slots. Keep both corner rows, the face signs, the excluded corner and the column order. Draw $r$ ordered distinct new primes from outside the entire old panel and insert them successively into those slots. Each insertion uses an unused prime. Removed primes are set aside until the path finishes. The two endpoints are exchangeable, and every intermediate panel has the original uniform distinct-row marginal, by exchangeability of a single injection of $h+1+r$ primes. Write $I'_i$ for the final hit and use the original $R$ in
$$
 A(s)=\mathbb E[I_i(1-I_i')s^R],\qquad
 B(s)=\mathbb E[(1-I_i)I_i's^R],\qquad
 D_{\mathrm{swap}}(s)=\frac{B(s)-A(s)}{B(s)+A(s)}.
 \tag{16}
$$
This sign is the excess of gains over losses among discordant held-out columns, with the original history weighted by $s^R$.

**[PROVED]** Either $2nP_0\le 2/n$, or for every fixed $B_0>0$ the comparison
$$
 \boxed{\quad \sup_{0\le s\le1}|D_{\mathrm{swap}}(s)-d(s)|
               =O_{B_0}(h^{-B_0})\quad}
 \tag{17}
$$
holds under (D). In particular $B(s)+A(s)>0$ on this second branch for sufficiently large $h$. This compares the swap to the old pivotal probability. The mean of the old hit still requires estimation.

### Conditional mean of the fresh endpoint

**[PROVED]** For each fixed $B_0$ and all but $O(n^{-6})$ of the original panels, uniformly in the chosen face,
$$
 \mathbb E[Z'\mid H^+,y,c]=\mu(1+O_{B_0}(h^{-B_0})).
 \tag{18}
$$
We give details because a bare without-replacement coupling can lose the desired precision. Let $G$ denote the common rows. First allow the fresh suffix to use the $r$ removed primes. Temporarily prescribe $l$ of these old primes at specified distinct new slots, with $0\le l\le d$ for an arbitrary fixed $d$. Conditional on these prescriptions the other slots constitute a uniform completion of the common rows and those $l$ prescribed rows. Input (D) and the near-full projection estimate give mean $(1+O(\exp(-\Omega(h/\log h))))T/2^{h+1}$ per full word, simultaneously for these fixed-size prescriptions, outside the stated exceptional panels.

**[PROVED]** To spell out the uniformity, the precision proof of (7) in Prism_Barrier_Extensions gives error $2^{-\xi h/\log_2 h}$ at depth $J=h+1-\lceil C_0(h+1)/\log_2(h+1)\rceil$ with failure probability at most
$$
 n^{\,1-c_1 C_0/2+c_1\xi+o(1)},\qquad 0<c_1<\delta.
$$
Choose $C_0$ so that this exponent is below $-22$, and $C>C_0$. For a fixed old subset and slot assignment, the partially prescribed panel has its ordinary uniform injection law. Conditional Markov gives conditional failure at most $n^{-10}$ off a set of probability $O(n^{-12})$. Each fixed $d$ requires only $h^{O(d)}$ assignments. The bound is simultaneous over labels. To upgrade that precision to conditional means at all remaining slots, one can use (2) of Prism_Two_Frontiers for $s=1$. Here is the calculation specialized to this case.

**[PROVED]** For each column passing the prescribed rows, a remaining slot has centered test $2\mathbf1_{\rm match}-1$. The pool mean is $O(h^{-\delta+o(1)})$ in absolute value and its second moment is one. For any $\eta\in(0,\delta)$ the product average at $u$ distinct slots is bounded by $(e^2 h^{-\eta})^u$. Indeed the numerator is the coefficient of $\prod z_j$ in $\prod_p(1+\sum_j z_j f_j(p))$, with denominator $(M')_u$ for remaining pool size $M'$. On radius $h^\eta/M'$ use $\log|1+z|\le\Re z+|z|^2/2$. The quadratic cost $O(u^2 h^{2\eta}/M')=o(u)$ since $M'=h^{2+2\delta+o(1)}$. The high-order tail in the normalized conditional count past $u_0=\lceil h/(\log h)^2\rceil$ is $\exp(-\Omega(h/\log h))$, by summing $\binom{h+1}u(e^2h^{-\eta})^u$. The initial relative count is bounded by two. At orders up to $u_0$, the prescribed rows plus these slots lie below $J$. Their conditional normalized counts differ from one by at most $2^{-\xi h/\log_2 h}+2^{u_0+1}n^{-10}$ since a bad extension cannot add a position to the initial prefix. Inclusion and subtraction of the low-order slot counts costs at most $\sum_{u\le u_0}\binom{h+1}u2^u=\exp(o(h/\log h))$. The constant part reconstructs one. This proves the claimed uniformity. It uses no expansion in the contents of a fiber.

**[PROVED]** Now exclude all old primes from the refresh. If $N$ counts how many removed primes reappear, its factorial sums before exclusion satisfy
$$
 g_l=\mathbb E\binom Nl=\binom rl\frac{(r)_l}{(P-|G|)_l}
 \le\frac{\zeta^l}{l!},\qquad \zeta=\frac{r^2}{P-|G|}=h^{-2\delta+o(1)}.
$$
Every assignment in that sum has the conditional mean proved above. Therefore $\mathbb E[Z'\binom Nl]$ before exclusion equals $\mu g_l(1+O(\exp(-\Omega(h/\log h))))$ for $l\le d$, summing the three disjoint corner words. Bonferroni through $d-1$, with remainder bounded by the order-$d$ term, compares $\mathbb E[Z'\mathbf1_{N=0}]$ to $\mu\Pr(N=0)$ at relative cost $O(\zeta^d+\exp(-\Omega(h/\log h)))$. Take $2\delta d>B_0+1$ and divide by $\Pr(N=0)\ge1-\zeta$. This is (18). Only a fixed-order expansion in repeated row indices was used. A direct estimate $T\Pr(N>0)$ would be exponentially too large.

### Why exclusion of the held-out position matters

**[PROVED]** Conditional on the original panel, every old hit survives all $r$ replacements with probability at most $(1/2+O(D_h))^r\le e^{-c r}$ by the one-column estimate at each draw. With $J=\sum I_i I_i'$ this gives $\mathbb E[J\mid H^+,y,c]\le e^{-cr}Z$. Therefore
$$
 TA(s)=(1+O(e^{-cr}))F'(s),\qquad
 TB(s)=\mathbb E[(Z'-J)s^Z].
$$
The second formula has no $s^{-1}$ factor. Since $\mathbb E[Zs^Z]\le\mu F(s)$ by the decreasing weight, (18) yields
$$
 TB(s)=\mu F(s)\big(1+O_{B_0}(h^{-B_0})\big)+O(Tn^{-6}).
$$
If $P_0\ge n^{-2}$ the final term is absorbed uniformly in $s$. The two nonnegative terms can now be normalized even if $F'(s)$ vanishes. The map $(A,B)\mapsto(B-A)/(B+A)$ changes by at most $O(\epsilon)$ when each nonnegative term changes by a relative $O(\epsilon)$ and their sum stays positive. This proves (17).

**[REDUCED]** Combining (15)–(17), an estimate
$$
 \int_0^1D_{\mathrm{swap}}(s)\,ds
 \le\frac15+\alpha\,\frac{(\log h)^2}{\mu},
 \qquad 0\le\alpha<\frac{\delta}{50\log2},
 \tag{19}
$$
on the nontrivial branch suffices for $\rho=o(1)$ under (D). The numerator in (16) can be accumulated along the individual prime replacements as $\sum_{j=0}^{r-1}\mathbb E[(I_i^{(j+1)}-I_i^{(j)})s^R]$ with the *initial* $R$. Taking absolute values before this sum would lose the cancellation being tested. The denominator uses only the two endpoints.

**[PROVED]** There is also a cumulative version. In (16) replace $s^R$ by $\mathbf1_{\{R\le b\}}$. The two numerators times $T$ are $A_b(1+O(e^{-cr}))$ and $\mu W_b(1+O_{B_0}(h^{-B_0}))$, respectively, for $b\le\mu$ on the same branch. Indeed use $Z\le b$ in the second expression and the overlap bound on $J$. Thus the signed ratio differs by $O_{B_0}(h^{-B_0})$ from $(1-\alpha_b)/(1+\alpha_b)$. This yields a bounded swap test on the middle band of Theorem 1 using $\alpha_b$ directly. A signed ratio at most $1/39$ there gives $\alpha_b\ge0.95-o(1)$, with the strict integral slack of Theorem 1. The comparison uses cumulative counts only.

**[OPEN]** The bound (18) controls the fresh side of the swap. The signed difference in (19), or its middle-band alternative, still requires a lower bound for the old side. The estimate has not been proved for the prime population.

## 6. Every prescribed polynomial list

**[PROVED] Under (D).** Return to the $h$-row experiment. Let $K=h^{\gamma+o(1)}$, $T=\lfloor n(\log K+x)\rfloor$, $t=T/n$, $\lambda=e^{-x}$. The list is prescribed, or chosen after the permitted initial observation of at most $h-\lceil C h/\log_2 h\rceil$ rows with $C>2/\delta$. Fix a positive integer $d$ and assume
$$
 \gamma<\frac{\delta}{4\log 2},\qquad (d+1)\gamma\log2<\delta .
 \tag{21}
$$
Reveal the first $h-1$ rows. For each unused final prime $u$ let $B(u)$ be the set of missing list members and $U(u)=|B(u)|$. Let $Q$ be its count law over the $M=P-h+1$ unused primes, $g_z=\Pr_u(z\in B(u))$, $\Lambda=\sum_z g_z$. Let $Q_z$ be the law of $U-1$ given $z\in B(u)$ when $g_z>0$, with zero-weight terms always omitted. The target is $D_{\mathrm{loc}}=\sum_z g_z\,d_{\mathrm{TV}}(Q_z,Q)$.

**[PROVED] Theorem 3 under (D).** Uniformly in the prescribed list in the sense of the previous paragraph,
$$
 \boxed{D_{\mathrm{loc}}
 \le \lambda\,\min\left(1,\frac{(2^d+1)\lambda^d}{2d!}\right)
                 +o_{\Pr}(1).}
 \tag{22}
$$
Uniformity means a bound for every allowed selection rule, with constants independent of the rule. There is no selection after the last prefix is observed. At $a=1/3,\gamma=0.05,x=0$ we may take $d=13$, giving $8193/(2\cdot13!)=6.57858731\cdot10^{-7}$ after rounding. This constant is strictly positive. For a fixed exponent we cannot send $d$ to infinity in (21).

### Retaining the labels that carry the incidence mass

**[PROVED]** Write $S_z$ for the size of the prefix fiber of $z$ and $w_z=2^{-S_z}$. The mixed factorial estimates (2) and the endpoint calculation of Prism_Two_Frontiers give, conditionally on a good initial observation,
$$
 \mathbb E[(S_z)_l\,2^{-S_z}]
 = t^l e^{-t}(1+O(h^{-\epsilon})),\qquad l=0,1,2 .
 \tag{23}
$$
For details, bias the count by $(S_z)_l$ and subtract $l$ from it. Its residual factorial moments through order $c\log_2h-l$ equal $(2t)^s$ up to the same exponentially small relative error. The generating polynomial for retaining each residual position with weight $1/2$ has factorial derivatives $t^s$ with the same relative accuracy. Its constant coefficient is the biased expectation of $2^{-(S_z-l)}$. The endpoint test at degree $2d'+1\le c\log_2 h-l$ with $d'>(1+\epsilon')t$ gives (23) after multiplication by $2^{-l}\mathbb E(S_z)_l$. The fixed shift in degree is absorbed in the strict margin of (21). The exceptional initial probability is exponentially small.

**[PROVED]** In particular $\mathbb E\sum_z w_z(S_z-t)^2=(\lambda+o(1))t$. Choose a small $\xi>0$ with $(d+1)(1+\xi)\gamma\log 2<\delta$. Use for the proof the subset
$$
 \mathcal A=\{z:(1-\xi)t\le S_z\le(1+\xi)t\}.
$$
By (23), $\sum_{z\notin\mathcal A}w_z=o_{\Pr}(1)$. The prior two-moment calculation gives $\sum_z w_z\to\lambda$ and $\mathbb E_Q U^2=O_{\Pr}(1)$ for the first range in (21). For clarity, two distinct prefix counts give product weight expectation $(1+o(1))e^{-2t}$ by the same endpoint test at mean $2t$. Each squared weight has expectation $(1+o(1))e^{-3t/2}$. The total shared-prefix contribution is $O(K e^{-3t/2})=o(1)$, since each prefix has at most two names. The one-row absolute errors summed over pairs cost $O_{\Pr}(K^2 D_h(1+t))=o_{\Pr}(1)$ by (21). For a repeated prefix the exact double absence is possible only for an empty prefix and is bounded by the squared weight. This proves the two-moment statements used here.

**[PROVED]** By the one-row atom estimate $\sum|g_z-w_z|\le D_h\sum(1+S_z)=o_{\Pr}(1)$. Hence the outside incidence mass is $o_{\Pr}(1)$. Removing these names for an intermediate calculation changes $Q$ in TV by at most that mass. In the Palm terms the extra cost is bounded by
$$
 \mathbb E_Q[U\mathbf1_{\{\text{any outside miss}\}}]
 \le \sqrt{\mathbb E_Q U^2\sum_{z\notin\mathcal A}g_z}=o_{\Pr}(1).
$$
All labels are restored by this inequality. No prime row or column has been screened.

**[PROVED]** Each retained name has $w_z\ge \exp(-(1+\xi)t\log 2)$. For any $j\le d+1$ retained labels with distinct prefixes the simultaneous missing event is one prescribed sign atom on at most $j(1+\xi)t$ columns. Its probability is $\prod w_z$ with relative error at most
$$
 h^{-\delta+j(1+\xi)\gamma\log2+o(1)}=o(1).
$$
This is where the factor $\log 2$ is gained compared with using all $K^j$ subsets at their worst absolute error. Repeated prefixes cannot both miss inside $\mathcal A$, since the sizes there are positive. Their combined product weight is negligible because each prefix has at most two names and $\max_{\mathcal A}w_z=o(1)$.

**[PROVED]** Let $U_{\mathcal A}$ count misses in $\mathcal A$. For each $j\le d$ its conditional factorial moment is $\lambda^j+o_{\Pr}(1)$. The same statement holds uniformly for the count of other retained misses when any one retained $z$ is forced absent. Indeed insert $z$ in the atom estimate, divide by $g_z=w_z(1+o(1))$, and discard its prefix from the product sum at cost at most $2\max_{\mathcal A}w_z$ times a bounded factor. This is a relative comparison over realized active prefixes. No average over lists has been taken.

### The residual tail and an exact two-row test

**[PROVED]** For a count $X$ and $v<d$, inclusion and exclusion for the event $X=v$ through orders $d-1,d$ bounds its probability between the two corresponding alternating sums of $\binom{j}{v}\mathbb E\binom Xj$. The width is $\binom dv\mathbb E\binom Xd$. The two laws just compared therefore differ at $v$ by at most $\binom dv\lambda^d/d!+o_{\Pr}(1)$. Each upper tail from $d$ onward has probability at most $\lambda^d/d!+o_{\Pr}(1)$. Sum the errors, divide by two, multiply by the incidence mass tending to $\lambda$, and restore outside labels. This proves (22).

**[PROVED] Theorem 4.** For two independent draws $u,v$ from the unused pool given the prefix, count the diagonal exactly. Define
$$
 J(u,v)=\sum_{z\in B(u)\cap B(v)}\frac1{g_z},\qquad
 \begin{split}
 \Psi={}&\mathbb E_{u,v}\big[(J(u,v)+\Lambda)\mathbf1_{\{U(u)=U(v)\}}\\
 &-U(u)\mathbf1_{\{U(u)=U(v)+1\}}
 -U(v)\mathbf1_{\{U(v)=U(u)+1\}}\big].
 \end{split}
 \tag{24}
$$
Then, as a finite identity with no (D),
$$
 \Psi=\sum_z g_z\sum_{j\ge0}(Q_z\{j\}-Q\{j\})^2,\qquad
 0\le \Psi\le 2D_{\mathrm{loc}}.
 \tag{25}
$$
To verify this, the square of the Palm mass weights a pair of rows, both missing $z$ and having equal count, by $1/g_z$. The cross term records equality after removing one named miss from one row. The ordinary square has multiplier $\Lambda$. The diagonal's exact contribution to (24) is $(\#\{z:g_z>0\}+\Lambda)/M$, because $\mathbb E_u J(u,u)=\#\{z:g_z>0\}$. Thus the rest can equivalently be measured over ordered distinct extensions with coefficient $(M-1)/M$. No assumption of independent actual row slots is involved.

**[PROVED]** Truncating the count at $r\ge1$ and using Cauchy only on the first $r$ bins gives
$$
 D_{\mathrm{loc}}\le \tfrac12\sqrt{r\Lambda\Psi}
 +\frac{\mathbb E_Q[U(U-1)]+\Lambda^2}{2r}.
 \tag{26}
$$
For the tail use the first moments of each Palm law and of $Q$. This bound requires only tightness of the first two moments and the signed collision in (24).

**[REDUCED]** For every prescribed list under (D) with $\gamma<\delta/(4\log2)$ we therefore have
$$
 D_{\mathrm{loc}}=o_{\Pr}(1)\quad\Longleftrightarrow\quad\Psi=o_{\Pr}(1).
$$
Markov also permits testing a bounded version $\mathbb E\min(\Psi,1)\to0$. This is a statistic of two rows with the weight $1/g_z$ kept intact. The other missing labels can differ. The equal-count term and the neighboring-count terms must cancel.

**[OPEN]** An estimate forcing $\Psi\to0$ for every prescribed list at a fixed positive exponent has not been obtained. A small fixed error in (22) cannot be interpreted as that limit.

## 7. Replay and quantitative checks

**[PROVED] Finite identities.** The accompanying standard-library script checks (2)–(7a), the exact signed flow accounting in (7)–(9), and the two-row identity (25). Integer counts and rational expressions are tested before logarithms are printed. It also checks the moment-preserving scalar construction at $h=12$, where all masses are nonnegative. It uses no external analytic input. The first experiment reuses the 12 archived all-direction histograms. The second uses a new deterministic pseudorandom sample of frozen panels and exhaustive replacement, and the third uses fixed lists on fixed prefixes. The scripts do not prove any asymptotic estimate by sampling.

### Archived histograms

**[EMPIRICAL]** In the two streams of 14,080 sampled panels each, 11 of the 12 regularized telescoping sums from the previous paper's (20) are negative. The positive value is $0.00285770$ at $h=18$, stream 0. The comparison value $\tfrac12\log n$ there is $6.23832$. The previous (19) averages round to zero at six decimal places. Four are positive before rounding, with maximum about $1.276\cdot10^{-7}$. The minimum observed $q_b^{=}/p_0$ up to the mean and the minimum $q_b/p_0$ up to $\lfloor T/n\rfloor$ are both $0.97748308$, at $b=0$, $h=14$, stream 1.

**[PROVED] Exact implication on a finite histogram.** If the sample counts are $g_j$, define
$$
 D_{\mathrm{Abel}}=\max_{b\ge0}
 \frac{\mu\sum_{j\le b}g_j-\sum_{j\le b+1}jg_j}
      {\mu\sum_{j\le b}g_j+\sum_{j\le b+1}jg_j}.
$$
With the sample polynomial $F$, the coefficient partial sums of $\mu F-F'$ are bounded by $D_{\mathrm{Abel}}$ times the corresponding sums for $\mu F+F'$. For $s\in[0,1]$, summing with weights $s^b-s^{b+1}$ and retaining the last partial sum with its remaining weight proves $d(s)\le D_{\mathrm{Abel}}$ on the entire interval. This is a finite rational certificate, without numerical quadrature. Specifically $F(s)\propto\sum_jg_js^j$. The numerator uses coefficients $\mu g_j-(j+1)g_{j+1}$, and the denominator uses $\mu g_j+(j+1)g_{j+1}$.

**[EMPIRICAL]** All 12 archived histograms have $D_{\mathrm{Abel}}<1/80$, checked by rational comparison. The largest value is about $0.011341912$. The sample calculation concerns the empirical polynomials. Since $P_0$ itself enters their construction, it is not an independent population bound on $P_0$.

### New row-swap experiment

**[EMPIRICAL]** Set $Y=h^3$, $x=0$. At heights $8,10,12,14$ use $512,256,128,64$ sampled ordered frozen $h$-row panels, respectively. For each tested direction type, enumerate every prefix, excluded corner, old row and ordered distinct unused replacement. There are respectively $67$, $125$, $201$ and $311$ possible old rows. The held-out index is integrated by integer counting. Each frozen panel contributes many dependent observations. The tests below use $R=0$.

| Status | $h$ | Swapped slot | Original hit divided by $p_0$ | Fresh hit divided by $p_0$ | Probability of keeping $R=0$ |
|---|---:|---|---:|---:|---:|
| [EMPIRICAL] | 8 | Prefix | 1.055049 | 1.034712 | 0.011993 |
| [EMPIRICAL] | 10 | Prefix | 1.011660 | 1.028940 | 0.003438 |
| [EMPIRICAL] | 12 | Prefix | 1.070510 | 1.036883 | 0.001787 |
| [EMPIRICAL] | 14 | Prefix | 0.989500 | 0.992362 | 0.000501 |
| [EMPIRICAL] | 8 | Corner | 1.052938 | 1.051691 | 0.206230 |
| [EMPIRICAL] | 10 | Corner | 1.132845 | 1.141190 | 0.146334 |
| [EMPIRICAL] | 12 | Corner | 1.485397 | 1.490804 | 0.046108 |
| [EMPIRICAL] | 14 | Corner | 0.822255 | 0.814140 | 0.125691 |

**[EMPIRICAL]** At $h=14$ the prefix sample loses about $99.95\%$ of its conditioned mass in one swap, while the two normalized hit rates differ by about $0.00286$. The two corner rates at $h=12$ are both far from one. The comparison cannot justify substituting the unconditional hit rate after one swap. The block estimate (18) addresses a different, longer refresh.

**[PROVED] Exact counting algorithm.** In one frozen environment let $g_j$ count candidate rows at full three-cell level $j$ and $f_{j,i}$ count the ones also hitting $i$. For equality at $b$ the per-position integers in (7) are $N=g_b-f_{b,i}+f_{b+1,i}$, $H=f_{b+1,i}$, $V=\sum_j f_{j,i}$. Positions outside the eligible group use $f=0$ and mandatory ones use $f=g$. Summing these integer counts computes (7) without nested simulation of a rare conditional law. The replay checks the clock floor against a rational series for $\log2$. A separate pass checks the exact two-row residual (25) on eight fixed target words at $T=\lfloor n\log8\rfloor$ with all unused last-row primes.

### Reproduction

**[PROVED]** Run the Python check in the unzipped directory with Python 3.10 or later and assertions enabled. It reads the two supplied CSV files. The optional C++ command regenerates the new swap table using GCC with OpenMP. It preserves the increasing prime list. The legacy face histograms are the same inputs as in Prism_Frontiers_Replay.zip.

 
```bash
python3 Prism_Odds_Check.py > reproduced.txt
cmp audit.txt reproduced.txt
g++ -std=c++17 -O3 -march=native -fopenmp row_probe.cpp -o row_probe
OMP_NUM_THREADS=7 ./row_probe > regenerated.csv
cmp rows.csv regenerated.csv
```

**[OPEN]** The primary target would follow from the middle-band lower bound in Theorem 1 or the bounded signed comparison (19). For the secondary target the remaining statement is the decay of (24) for every fixed list. The two unresolved estimates concern different clocks. No implication from the numerical sizes of these tests to their population limits is used.
