# Signed prime replacements and a positive-tilt test for the last missing word

**Prism • 20 December 2026 • Full-alphabet covering**

**[PROVED] Dependencies.** This addendum uses the notation of Prism_Millennium_Program.md revision 3, §§1.7 and 5.2–5.6, Prism_Two_Frontiers.md §2, and Prism_One_Column.md §§4–5. The two arithmetic input statements used from the earlier work are specified in §6, including the precision lemma in Prism_Barrier_Extensions.md §3. Formulas with bare numbers refer to this addendum unless a prior manuscript is named.

**[REDUCED] Main result.** At the full clock, the Poisson law follows if a sequence of marked gain and loss integrals balances at the positive endpoints
$$
 s=\frac{u}{m},\qquad 1\le u\le2,\qquad m=T/n .
$$
It suffices to do this at fixed rational $u$ and for each fixed mark in §1. The proof uses opposite interpolation parities for the two directions of the Poisson recurrence. Neither the number of marks nor the order of interpolation has to grow with $h$ at fixed accuracy. A separate test with an explicit finite grid is necessary and sufficient. Its error in total variation is $O_x(1/h)$ in addition to the measured score times a constant. These are reductions. The arithmetic estimate for the signed integrals is **[OPEN]**, including under (D). The reduction from replacement integrals uses (D). The reduction from the true polynomial ratios is unconditional.

**[PROVED] Conventions.** Rows are sampled uniformly without replacement from the $P$ primes in $(Y,2Y]$. We keep the first $T$ increasing primes $\ell\equiv17\bmod32$ outside that interval. Columns have entries $(\ell/p)$, with multiplicity by position. Set
$$
 h=Y^{a+o(1)},\quad 0<a<1/2,\quad
 \delta=1/(2a)-1,\quad n=2^h,\quad
 T=\lfloor n(\log n+x)\rfloor,\quad
 \lambda=e^{-x},\quad \lambda_h=n(1-1/n)^T .
$$
Here $x$ is fixed, $\log$ is natural, $(b)_d$ is falling factorial and $0^0=1$. Then $\lambda_h=\lambda+O_x(h/n)$. Input (D) is Dirichlet GRH including the zeta case. Statements labeled under (D) and the proofs of those statements are conditional on that input. No use is made of (E). No numerical result verifies (D).

## 1. Route B, an exact marked calculation before any approximation

**[PROVED]** In an $h$-row panel let $X_y$ be the count in word $y$, $U$ the number of missing words, and $V_y=U-\mathbf1_{\{X_y=0\}}$. Use either of the nonnegative marks
$$
 g_v(V)=\frac{\mathbf1_{\{V=v\}}}{v+1},\qquad
 g_*(V)=\frac1{V+1}=\sum_{v\ge0}g_v(V).
$$
All expectations over words below are **sums**, with no division by $n$ unless written. Define
$$
 M_g(s)=\mathbb E\sum_y g(V_y)s^{X_y},\qquad
 R(s)=n(1+(s-1)/n)^T,\qquad L(s)=\frac{R'(s)}{R(s)}=\frac{m}{1+(s-1)/n}.
$$
We use $R(s)$ for the reference polynomial. The deleted hit count in §4 is denoted by $R_i$. Write $q_v=\Pr(U=v)$, $e_v=q_{v+1}-v q_v/(v+1)$ and $b_g=M_g(1)/n$. A subscript $v$ indicates $g_v$. Counting the $U$ absent and $n-U$ present words gives
$$
 M_v(0)=q_{v+1},\quad b_v=\frac{q_v}{v+1}+\frac{e_v}{n},
 \quad M_v'(1)=\frac{Tq_v}{v+1},\quad
 M_*(0)=1-q_0,\quad\sum_v|e_v|\le2. \tag{1}
$$
In particular $b_*\le1$. The mark stays on the original panel throughout.

**[PROVED]** Define
$$
 D_g(s)=M_g(s)-b_gR(s),\qquad
 d_v=q_{v+1}-\frac{\lambda_h q_v}{v+1}.
$$
Then $D_v(0)=d_v-\lambda_h e_v/n$ and $D_*(0)=\sum_v D_v(0)$. For every integer $k\ge1$,
$$
 \|d\|_1\le D_*(0) +2\sum_{v<k}[-D_v(0)]_+
        +\frac{2\lambda_h}{k+1}+\frac{2\lambda_h}{n}. \tag{2}
$$
Indeed $D_v(0)=(1-\lambda_h/n)q_{v+1}-\lambda_h(1-v/n)q_v/(v+1)$ for $v\le n$. Thus $\sum_{v\ge k}[-D_v(0)]_+\le\lambda_h/(k+1)$ as $\lambda_h\le n$. Apply $\sum_v|D_v(0)|=D_*(0)+2\sum_v[-D_v(0)]_+$ and charge $2\lambda_h/n$ for switching back to $d$. This is where the aggregate mark is needed. It also detects probability mass drifting to unbounded hole counts. There is no tightness hypothesis.

**[PROVED]** For $l>0$, denote by $d(l)$ the recurrence error with $l$ in place of $\lambda_h$. Iteration gives
$$
 q_j=q_0 l^j/j!+\sum_{v<j}(v+1)!\,l^{j-v-1}d_v(l)/j!.
$$
At a fixed $v$ the sum of the coefficients is at most $e^l$. Normalizing the first term to a probability law costs at most the same error in $\ell^1$. Conversely subtract the exact Poisson recursion. Thus
$$
 d_{\rm TV}(q,{\rm Pois}(l))\le e^l\|d(l)\|_1,\qquad
 \|d(l)\|_1\le 2(1+l)d_{\rm TV}(q,{\rm Pois}(l)). \tag{3}
$$
Changing the parameter from $\lambda_h$ to $\lambda$ costs at most $|\lambda_h-\lambda|$ in TV by the independent increment identity for Poisson variables. In this experiment $\{T_*\le T\}=\{U=0\}$ exactly.

**[PROVED] Connection to (77).** For $p=1/n$, $\pi_j=\Pr({\rm Bin}(T,p)=j)$, let $r_j=[s^j]M_v(s)/(n\pi_j)$ and $H_j=(j+1)\sum_{i\ge j+2}\pi_i$. The signed statistic in (77) is $S_v=\sum_{j=0}^{T-2} H_j(r_{j+2}-2r_{j+1}+r_j)$. Summing first up to $i-2$ gives $r_0-i r_{i-1}+(i-1)r_i$ with the zero multiple interpreted as zero. Averaging over $\pi$ and using $i\pi_i=(T-i+1)p\pi_{i-1}/(1-p)$ gives
$$
 S_v=\frac{M_v(0)}{\lambda_h}-b_v-\frac{mb_v-M'_v(1)/n}{1-p},
 \qquad d_v=\lambda_h S_v+\frac{\lambda_h}{n}
 \left(1+\frac m{1-p}\right)e_v. \tag{4}
$$
Consequently the error in replacing $\|d\|_1$ by $\lambda_h\sum_v|S_v|$ is at most $2\lambda_h(1+m/(1-p))/n$.

## 2. A signed integral with a uniform denominator

**[PROVED]** In an original panel replace $r=\lceil C h/\log_2 h\rceil$ distinct prefix slots by an ordered sample of $r$ unused primes. Set removed primes aside throughout the path. Write $W_y$ for the final count and $J_y$ for the number of positions hitting the same target at both endpoints. We can draw the old panel with an additional corner row and exclude it too. Forgetting this row leaves the exact joint law of the two $h$-row endpoints, by uniform injection sampling. Put
$$
 a_g(s)=\mathbb E\sum_y g(V_y)(X_y-J_y)s^{X_y-1},\qquad
 b_g^{\rm gain}(s)=\mathbb E\sum_y g(V_y)(W_y-J_y)s^{X_y}.
$$
Use a zero term at $X_y=0$ in the first expression. Below write $B_g=b_g^{\rm gain}$. For $s=e^{-t}$ set
$$
 \nu_0(t)=sL(s),\qquad
 \nu_g(t)=s\,\frac{L(s)R(s)+M_g'(s)}{R(s)+M_g(s)},\qquad
 \widehat\nu_g(t)=sm\,\frac{L(s)R(s)+a_g(s)}{mR(s)+B_g(s)} .
$$
Here the reference subscript $0$ on $\nu_0$ means the zero function as mark. To select $g_0$ we write $\nu_{g_0}$. For $0\le w\le1$ let
$$
 \chi_g(w)=\int_0^{-\log w}(\nu_0-\nu_g)\,dt
 =\log\frac{1+M_g(w)/R(w)}{1+b_g},\qquad
 \widehat\chi_g(w)=\int_0^{-\log w}
 \frac{s\{L(s)B_g(s)-m a_g(s)\}}{mR(s)+B_g(s)}\,dt. \tag{5}
$$
At $w=0$ the upper limit is infinity. Differentiate $\log(1+M_g/R)$ to get the first identity. The second integrand is exactly $\nu_0-\widehat\nu_g$. The denominator is at least $m\lambda_h$. No rare conditioning probability is divided out.

**[PROVED]** For a nonnegative polynomial $A(s)$, the function $sA'(s)/A(s)$ is the expectation of the exponent under weights proportional to its coefficients times $s^j$. Its derivative in $t$ is minus the variance. In particular $\nu_g$ is decreasing, $\nu_g(0)\le2m$, and
$$
 \int_0^\infty\nu_g(t)\,dt
 =\log\frac{n+M_g(1)}{\lambda_h+M_g(0)}\le \log(2n/\lambda_h).
 \tag{6}
$$
These statements also hold for any law on old panels, with any mark in $[0,1]$ fixed before the new rows are drawn.

**[PROVED] Under (D).** With $C$ sufficiently large depending on $a$, uniformly in $w$ and all such marks,
$$
 |\widehat\chi_g(w)-\chi_g(w)|=O_{a,x,A}(h^{-A})\quad\text{for every fixed }A. \tag{7}
$$
The proof uses the refresh estimate in §6. Outside a set of old panels of probability $O(n^{-6})$, it gives $\mathbb E[W_y\mid\text{old}]=m(1+O_A(h^{-A}))$ simultaneously for every $y$. Each old hit survives with probability at most $\epsilon=e^{-\Omega(r)}$, by the one-column sign estimate at each step. Thus
$$
 (1-\epsilon)M_g'\le a_g\le M_g',\quad
 |B_g-mM_g|\le O_A(h^{-A})mM_g+\epsilon sM_g'+O(nT n^{-6}).
$$
The exceptional term includes **every** target. By (6), $sM'_g\le2m(R+M_g)$. Dividing the second inequality by $m(R+M_g)$ costs at most $O_A(h^{-A})+2\epsilon+O_x(n^{-4})$. The numerator also has a relative comparison by nonnegativity. Hence $\widehat\nu_g=(1+O_A(h^{-A}))\nu_g$. Integrate by (6) and start with $A+2$ in place of $A$ to prove (7). This proof would fail if an unsigned $T$ error replaced the conditional mean estimate on typical panels.

### A finite necessary and sufficient score

**[PROVED]** Use nodes $t_0=0$ and $t_{j+1}=\min(2\log n,t_j+h^{-3}(1+t_j))$ until the right endpoint is reached. Let $Q_g$ be the trapezoidal sum for the second integrand of (5). There are $O(h^3\log h)$ nodes, shared by every mark. For any nonnegative decreasing function $f$ the two rectangle sums differ by at most
$$
 h^{-3}\sum_j(1+t_j)(f(t_j)-f(t_{j+1}))
 \le h^{-3}\left(f(0)+\int_0^{2\log n} f(t)\,dt\right).
$$
The inequality follows by expanding the finite sum and bounding the right rectangles by the integral. The omitted integral of the two true nonnegative functions is at most $3/(n\lambda_h)$ since positive powers at $n^{-2}$ contribute at most $n^{-2}$ times the polynomial mass at 1. Applied to $\nu_0,\nu_g$, the total deterministic quadrature error is bounded by
$$
 h^{-3}\big(3m+\log(n/\lambda_h)+\log(2n/\lambda_h)\big)
 +3/(n\lambda_h). \tag{8}
$$
The trapezoidal error from replacing the values of $\nu_g$ by $\widehat\nu_g$ is at most the uniform relative error times the upper rectangle sum for $\nu_g$. No derivative bound on the proxy is needed.

**[REDUCED] Theorem 1 under (D).** Write
$$
 \mathcal T_h=[Q_*]_++\sum_{v=0}^{h-1}[-Q_v]_+,\qquad
 \mathcal V_h=d_{\rm TV}(\mathcal L(U),{\rm Pois}(\lambda)).
$$
Then
$$
 \mathcal V_h\ll_{a,x}\mathcal T_h+h^{-1},\qquad
 \mathcal T_h\ll_{a,x}\mathcal V_h+h^{-1}. \tag{9}
$$
In particular (77) is equivalent to $\mathcal T_h=o(1)$. This is a grid of population expectations. Polynomial grid size does not assert a polynomial algorithm to evaluate them.

**[PROVED] Proof.** Equations (7)–(8) and the rectangle estimate give $Q_g=\chi_g(0)+O_{a,x}(h^{-2})$. The sign of $\chi_g(0)$ equals that of $D_g(0)$. As $M_g(0)\le1$ for each of the indicated marks, the mean value theorem gives
$$
 \lambda_h|\chi_g(0)|\le |D_g(0)|\le (2\lambda_h+1)|\chi_g(0)|.
$$
In (2) bound the signed aggregate by its positive part, then take $k=h$ and use (3). For the reverse direction $|D_*(0)|+\sum_v|D_v(0)|\le2\|d\|_1+4\lambda_h/n$. This proves both inequalities. The truncation loses only the negative Poisson tail in (2), even if $\mathbb E U$ is unbounded.

## 3. Stopping at strictly positive tilts

**[PROVED]** There is an alternative to integrating all the way to zero. For $d\ge1$ put
$$
 u_j=1+j/d,\quad w_j=u_j/m,\quad
 \omega_{d,j}=\prod_{i\ne j}\frac{u_i}{u_i-u_j},\qquad 0\le j\le d .
$$
We take $m\ge2$ in this section. Write $I_d f=\sum_j\omega_{d,j} f(w_j)$. Each polynomial with nonnegative coefficients satisfies
$$
 (-1)^d(I_d f-f(0))\ge0,\qquad
 \sum_j|\omega_{d,j}|\le (4d)^d/d!\le(4e)^d. \tag{10}
$$
Indeed, the interpolation remainder at zero is $(-1)^{d+1}\prod_j u_j$ times the $(d+1)$st derivative of $f(u/m)$ at an intermediate point, divided by $(d+1)!$. The denominator in the weight has magnitude $j!(d-j)!/d^d$ and the numerator is at most $2^d$. For the reference polynomial,
$$
 |I_d R-\lambda_h|\le
 E_d:=\lambda_h \exp\left(\frac2{1-1/n}\right)
 \frac{(2/(1-1/n))^{d+1}}{(d+1)!}. \tag{11}
$$
This follows by differentiating $R(u/m)=\lambda_h(1+u/[T(1-1/n)])^T$. For $d\ge T$ the remainder vanishes. We never use a derivative bound for $M_g$ in this argument.

**[PROVED]** For an even $d$ the aggregate mark needs an upper bound. For the individual marks use the lower bound of order $d+1$. As $\sum_v b_v=b_*\le1$, (2) gives
$$
 \boxed{\quad
 \|d(\lambda_h)\|_1 \le I_d D_*
 +2\sum_{v<k}[-I_{d+1}D_v]_+
 +E_d+2E_{d+1}+\frac{2\lambda_h}{k+1}+\frac{2\lambda_h}{n}.
 \quad} \tag{12}
$$
Here $d(\lambda_h)$ is the recurrence vector and the subscript of $I_d$ is an interpolation order. In particular there is no factor $k$ multiplying the interpolation remainders. Using the same parity for both terms would leave an uncontrolled remainder from an actual marked polynomial.

**[REDUCED] Theorem 2 under (D).** A sufficient condition for the full Poisson–Gumbel assertion is
$$
 \widehat\chi_g(u/m)\longrightarrow0
 \quad\text{for each fixed }u\in\mathbb Q\cap[1,2],\
 g=g_* \text{ or any fixed }g_v. \tag{13}
$$
For each fixed $d,k$ only the two node sets in (12) occur. The integral needed in (5) ends at $\log(m/u)$, at most $\log m$. In particular (13) does not probe $s$ smaller than $1/m$.

**[PROVED] Proof.** On each fixed node,
$$
 D_g(w)=R(w)(1+b_g)(e^{\chi_g(w)}-1).
$$
In this strip $R(w)\le\lambda_h e^{2/(1-1/n)}=O_x(1)$. Thus (7) and (13) give $D_g(w)=o(1)$ without any assumption about the magnitudes of the old marked polynomials. Take the upper limit in (12) at fixed even $d$ and fixed $k$, then send these constants to infinity. Equations (3) and (4) finish the implication. More quantitatively, if the largest absolute integral at the indicated nodes is $\varepsilon\le1$, the two data terms in (12) together are
$$
 O_x\!\left((1+2k)(4e)^{d+1}
       (\varepsilon+O_{a,x,A}(h^{-A}))\right).
$$
This also gives a finite separation statement. For any fixed distance from the Poisson law one can first choose $k$ and $d$ to make the explicit tails small enough. If that distance persists on a subsequence, some fixed mark and some fixed positive node have a swap integral bounded away from zero along a further subsequence. There is no claim of a converse to (13) for every node.


### Moving the comparison to a growing reference count

**[REDUCED] Theorem 2a under (D).** Let $H\to\infty$ with $H=o(h/\log h)$. Take $d=2\lceil4H\rceil$. For the aggregate mark use degree $D=d$ and for each fixed individual mark use $D=d+1$. The following condition is sufficient.
$$
 \max_{0\le j\le D}
 \left|\widehat\chi_g\left(\frac{H(2+\cos(j\pi/D))}{m}\right)\right|
 =O_g(e^{-14H}). \tag{13a}
$$
In particular for $H=\kappa\log h$, $\kappa>0$ fixed, there are $O_\kappa(\log h)$ positive endpoints per mark. Each endpoint requires the integral (5). The reference mass $R$ runs from $(1+o(1))\lambda h^\kappa$ to $(1+o(1))\lambda h^{3\kappa}$. The required precision in the normalized integral is $O_g(h^{-14\kappa})$. The constant 14 is sufficient. No optimality is asserted.

**[PROVED] Proof.** Equation (7) actually has error $\exp(-\Omega(h/\log h))$ by (20), the survival bound and (6). Thus it is negligible at the stated precision. Write $q=2+\sqrt 3$, $u_j=H(2+\cos(j\pi/D))$ and use the Lagrange weights for zero at these nodes. The two sign inequalities in (10) remain valid, with the respective parities. The absolute coefficient sum is $|T_D(-2)|\le q^D$, where $T_D$ is the Chebyshev polynomial. Indeed the nodes in the variable $u/H-2$ are the extrema of $T_D$, its values alternate as $(-1)^j$, and the extrapolation weights have these signs up to the factor $(-1)^D$.

**[PROVED]** The nodal polynomial in that variable is $2^{1-D}(z^2-1)\,{\rm U}_{D-1}(z)$, with $\mathrm{U}_{D-1}$ the second-kind Chebyshev polynomial. This follows from its zeros and leading coefficient. Evaluation at $-2$ gives
$$
 \prod_{j=0}^D u_j=3H^{D+1}2^{1-D}{\rm U}_{D-1}(2)
 =O\big(H^{D+1}(q/2)^D\big),
$$
using $\mathrm{U}_{D-1}(2)=(q^D-q^{-D})/(2\sqrt3)$. Consequently the analogue of (11) is bounded by
$$
 \lambda_h e^{3H/(1-1/n)}
 \frac{\prod_j u_j}{(1-1/n)^{D+1}(D+1)!}
 \le \exp\big((3+8\log(e q/16)+o(1))H\big).
$$
The limiting exponent is $-0.64504660\ldots$. The signed data term per mark is at most
$$
 O_g(q^D e^{3H/(1-1/n)}e^{-14H})
 =\exp\big((3+8\log q-14+o(1))H\big),
$$
with limiting exponent $-0.46433682\ldots$. Substitution in (12), first with $k$ fixed and then $k\to\infty$, proves the implication. If the bound in (13a) is uniform for $v<k=\lfloor e^{H/5}\rfloor$, the same argument gives TV error $O(e^{-H/5})$ with the implied constant depending on $a,x$ and the bound in (13a). The exponent check includes the factor $k$ on the data terms.

**[OPEN]** The arithmetic precision furnished by (20) controls replacement of the fresh side at that scale. It gives no matching estimate for the signed integral in (13a). For this stronger precision test one must retain the initial interval in (5) unless its error is shown to meet the required budget.

### The part of the integral that already cancels

**[PROVED] Under (D).** Let $0<\beta<\delta/(2\log 2)$ and $t_b=\beta(\log h)^2/m$. For some $\epsilon>0$ depending on $a,\beta$,
$$
 \left|\int_0^{t_b}(\nu_0-\widehat\nu_{g_*})\,dt\right|
 +\sum_{v<h}\left|\int_0^{t_b}(\nu_0-\widehat\nu_{g_v})\,dt\right|
 =O(h^{-\epsilon}). \tag{14}
$$
This controls marked errors together. Multiplying an individual error by the number of marks would not give the same conclusion.

**[PROVED] Proof.** Take a uniform old target $y$ and write $X=X_y$. Its centered moment at the largest even integer $d\le c\log_2 h$, $2\beta\log2<c<\delta$, is at most $(C_1 d m)^{d/2}$. Direct averaging of the conditional statement (20) would leave a bad-panel contribution bounded only by $T^d n^{-6}$. Instead use the unconditioned version of the slot calculation there, starting with **no** exposed primes and no exclusion. This gives
$\mathbb E(X)_j=m^j(1+O(e^{-\Omega(h/\log h)}))$ for $j\le d$.
The cost of passing to the centered $d$th moment is at most $\exp(O(d\log(h+d)))$, by the binomial formula and the number of partitions of up to $d$ objects. For the Poisson comparator the bound follows from the coefficient of $z^d$ in $\exp(m(e^z-1-z))$ on radius $\sqrt{d/m}$. These steps avoid multiplying a high factorial moment by an uncontrolled exceptional probability.

**[PROVED]** Choose $\alpha$ with $\beta\log 2/c<\alpha<1/2$. Markov gives
$$
 \Pr(|X-m|>h^{1/2+\alpha})\le
 \exp\{-(\alpha c/\log 2+o(1))(\log h)^2\}.
$$
For $s=e^{-t_b}$ the normalized variable $s^X/(R(s)/n)$ is at most $\exp((\beta+o(1))(\log h)^2)$ everywhere. On the complementary event its log is $O(t_b h^{1/2+\alpha}+m t_b^2)=O(h^{-\epsilon})$ for some $\epsilon>0$. Hence its $L^1$ distance to one is $O(h^{-\epsilon})$. For every realization $\sum_v g_v(V)=g_*(V)\le1$. Therefore
$$
 \sum_v|M_v(s)/R(s)-b_v|
 \le\mathbb E\left|s^X/(R(s)/n)-1\right|.
$$
The aggregate mark obeys the same bound. The logarithm of $1+z$ is 1-Lipschitz for $z\ge0$. Use (5) and (7), with $A$ large, to obtain (14). Thus the open integrals for (13) can start at $t_b$.

**[OPEN]** The interval that remains in this sufficient test is
$$
 \boxed{\qquad
 \frac{\beta(\log h)^2}{m} \ \le\ t\ \le\ \log(m/u).
 \qquad} \tag{15}
$$
Equation (14) controls neither its length nor the signs on it. The gain and loss must be compared inside the integral. The estimates so far do not imply (13).

## 4. The path identity and what reversibility actually gives

**[PROVED]** Use $h-1$ prefix rows $C$ and two distinct corner primes $p,q$. For this section put $U=U(C,p)$ and $U'=U(C,q)$. A shared prefix is one with a missing child for both completions, including opposite orientations. Count it twice if the prefix is empty and once otherwise. Write $C_{pq}$ for this count and $\rho=\Pr(C_{pq}>0)$. A shared prefix has at most one occupied corner in the four-cell face. Independently of the panel, choose a uniform prefix label among all $n/2$ labels and choose a uniform corner to exclude. Let $Z$ count the positions in the other three cells. Set
$$
 p_f=3/(2n),\quad\mu=Tp_f,\quad F(s)=\mathbb E s^Z,\quad
 \ell(s)=F'(s)/(\mu F(s)),\qquad d(s)=\frac{1-\ell(s)}{1+\ell(s)}.
$$
There are $2n$ choices, so $\rho\le 2nF(0)$. If $F(0)< n^{-2}$ this gives $\rho<2/n$. In all comparisons requiring a uniform relative estimate at zero, work on the other branch. The count polynomials in §1 are separate one-target objects.

**[PROVED]** Keep the prefix signs and excluded corner fixed in $r$ genuine prefix replacements. Write $Z_j$ for the count after $j$ replacements, $Z_0=Z,\ Z_r=W$ and $J_j$ for hits common to the initial and $j$th states, $J=J_r$. For a uniform held-out position $i$, use $I_i^{(j)}$ for its hit indicator, $R_i=Z-I_i^{(0)}$, and
$$
 A=\mathbb E[I_i^{(0)}(1-I_i^{(r)})s^{R_i}],\qquad
 B=\mathbb E[(1-I_i^{(0)})I_i^{(r)}s^{R_i}].
$$
The endpoints are exchangeable by swapping two blocks in the uniform injection of $h+1+r$ primes. Every intermediate panel has the same marginal. The path on visible panels generally fails the Markov property when $r\ge2$. Given the first two visible states the removed prime has zero chance of being the second incoming prime, whereas given just the second state any specified prime outside it has positive probability. The reverse path also reverses the slot order. No Markov property is used below.

**[PROVED] Exact signed sum.** With negative powers attached to identically zero coefficients interpreted as zero,
$$
 \begin{aligned}
 TA&=\mathbb E[(Z-J)s^{Z-1}],\qquad TB=\mathbb E[(W-J)s^Z],\\
 T(B-A)&=\sum_{j=0}^{r-1}\mathbb E\big[(Z_{j+1}-Z_j)s^Z
                +(J_{j+1}-J_j)(s^{Z-1}-s^Z)\big]\\
 &=\tfrac12\mathbb E[(W-Z)(s^Z-s^W)]-(1-s)TA . \tag{16}
 \end{aligned}
$$
For the first line count the original losses and new gains. At step $j$ the changes at positions originally hit have weight $s^{Z-1}$, the others $s^Z$. After summing, $J_0=Z$ gives the subtraction. Endpoint exchangeability symmetrizes the first term. The first two lines also hold with an arbitrary old mark inserted in all expectations. The last symmetry does not extend to an unchanged old mark.

**[PROVED] Under (D).** The first term on the last line is nonnegative since the weight decreases. It equals $\mathbb E[(W-Z)s^Z]=\mu F(s)-sF'(s)+O_A(h^{-A}\mu F(s))$ on the nontrivial branch by §6. The loss is $TA=(1+O(e^{-\Omega(r)}))F'$. Also $TB=(1+O_A(h^{-A}))\mu F$ by the survival estimate and $\mathbb E[Zs^Z]\le\mu F(s)$. The worst exceptional cost $O(Tn^{-6})$ is absorbed using $F\ge n^{-2}$. Thus
$$
 \frac{B-A}{B+A}=d(s)+O_A(h^{-A}) . \tag{17}
$$
The precise missing sign in an upper bound for $B-A$ is the **lower** bound on $TA$. Nonnegativity of the symmetric expression in (16) gives a lower bound for $B-A$ instead. Substituting its known conditional mean simply restores $\mu F-F'$ up to the stated relative errors on the two summands.

## 5. Four slopes for shared prefixes, five for the Gibbs score

**[PROVED]** Put $w(s)=s\ell(s)$. For $s>0$ its derivative is $\operatorname{Var}_s(Z)/(\mu s)\ge0$ under density $s^Z/F(s)$. For $1=s_0>s_1>\cdots>s_k>0$,
$$
 -\log F(0)\ge \mu\sum_{j=1}^k w(s_j)\log(s_{j-1}/s_j). \tag{18}
$$
Integrate $F'/F$ over the indicated subintervals and discard $[0,s_k)$. In fact $F(s_k)$ already satisfies this upper bound in exponential form.

**[REDUCED] Theorem 3.** A lower limit greater than $2/3$ for the sum in (18) implies $\rho=o(1)$ with a power saving. One choice is
$$
 (s_1,s_2,s_3,s_4)=(69/100,43/100,23/100,17/200).
$$
If the four $\ell(s_j)$ are at least $0.97-o(1)$ then the sum is at least $0.6672702059\ldots-o(1)$, giving $\rho\le n^{-0.00090530+o(1)}$. This follows from $2nF(0)$ and $\mu=(3/2)(\log n+x+O(1/n))$. Under (D), on the nontrivial branch one may replace each slope by $A(s_j)/B(s_j)$ in this test. Indeed $\ell(s)\le1/s$ as the decreasing weight cannot increase the mean, and the relative comparisons preceding (17) apply at each fixed node.

**[PROVED]** Four is the least number of positive probes for this lower rectangle argument at reference slopes exactly one. In $t=-\log s$ the reference integrand is $e^{-t}$. The optimum $H_k$ with $k$ right rectangles and discarded tail satisfies
$$
 H_0=0,\qquad H_k=\max_{t\ge0}e^{-t}(t+H_{k-1})=\exp(H_{k-1}-1).
$$
The first interval has length $t$ and the remaining integrand is a scaled copy. Thus $H_3=0.62591769\ldots<2/3$, whereas $H_4=0.68792029\ldots$. This optimality is limited to the specified rectangle bound.

**[REDUCED]** To bound the Gibbs statistic in One Column (19) itself, use $s_j=j^2/36$ for $j=1,\ldots,6$. On $[s_j,s_{j+1}]$ replace $w(s)$ by the lower bound $w_j=w(s_j)$ in $d(s)=1-2w(s)/(s+w(s))$. On $[0,s_1]$ use 1. Thus
$$
 \int_0^1 d(s)\,ds\le 1-\sum_{j=1}^5
   2w_j\log\frac{s_{j+1}+w_j}{s_j+w_j}. \tag{19}
$$
This upper bound is decreasing in each input by its integral representation. If the five slopes are at least $39/40-o(1)$, the right side is at most $0.192280671+o(1)$. Equation (17) then gives the requested strict Gibbs inequality under (D). Also $\ell=(1-d)/(1+d)$ is convex in $d>-1$. Jensen's inequality gives $\int\ell>2/3$ with a fixed margin when $\int d<1/5$ with a fixed margin. This proves $\rho=o(1)$ under the stated test.

**[PROVED] A finite shape check.** Global concavity of $\log F(s)$ in the variable $s$ would force $\ell(s)\ge1$ throughout. On the original table at $h=4,Y=22,x=0$ the first three mass numerators are $61,111,261$ out of $1920$. Hence $F''(0)F(0)-F'(0)^2=19521/1920^2>0$. At $h=2,Y=12,x=0$ the numerators are $(32,13,17,13,11,10)$ out of $96$ and $\mu=15/8$. Using $\mu F$ at each left endpoint and $F'$ at the right endpoint on 64 equal subintervals gives the rational lower bound $0.2781987106\ldots$ for $\int d$. These are finite failures of universal inequalities. They do not determine their asymptotic signs.

**[PROVED] Scope of the convexity argument.** Even exact regeneration of logarithmically many conditional moments together with reversibility cannot by itself prove (19). This next calculation concerns scalar probability laws only. All claims about prime panels continue to use their original distribution.

Let $\pi={\rm Bin}(T,p_f)$, $d=\lceil C_1\log h\rceil$ and $a_0=\lfloor\mu\rfloor+2$. Let $l_j$ be the interpolation coefficient for evaluation at zero at node $a_0+j$, using all $d+1$ consecutive nodes. Put $\varepsilon=\exp(-K(\log h)^2)$ and
$$
 \widetilde\pi=\pi+\varepsilon\left(\delta_0-\sum_{j=0}^d l_j\delta_{a_0+j}\right).
$$
Here $\delta_j$ denotes a point mass. The coefficients have magnitude at most $(C_2\mu)^d$, and the affected central binomial probabilities are $\asymp\mu^{-1/2}$ by Stirling since $d=O(\log h)$. A sufficiently large fixed $K$ gives positive masses, preserves moments through $d$ exactly and gives TV distance $\exp(-\Omega((\log h)^2))$ or smaller. The stationary kernel that draws an independent value with this scalar law is reversible and has the prescribed conditional moments for every initial value. For each fixed $0<s<1$ its generating polynomial is $\varepsilon(1+o(1))$ and the derivative is $o(\mu\varepsilon)$. Indeed the binomial polynomial and its derivative are exponentially small in $h$ up to polynomial factors, and $s^{a_0-1}$ dominates the interpolation cost. Thus $d(s)\to1$ and the integral tends to 1 by bounded convergence. This separates the requested sign from the proposed generic inputs. It does not construct an exceptional sequence of primes.

## 6. Arithmetic of the fresh endpoint for two different prefixes

**[PROVED] Theorem 4 under (D).** Take the injection path of §4 with $C$ sufficiently large. A first target specifies all refreshed prefix bits and the $p$ bit. A second specifies all refreshed prefix bits and the $q$ bit. Each target also specifies the retained prefix bits. Require that their full prefix names differ in at least one of the $h-1$ slots. Denote the two final counts by $X',Y'$. For every fixed $0<c<\delta$, outside a set of original panels of probability $O(n^{-6})$, simultaneously in the names and in $i+j\le c\log_2 h$,
$$
 \mathbb E[(X')_i(Y')_j\mid\text{old}]=
 m^{i+j}\left(1+O(e^{-\Omega(h/\log h)})\right). \tag{20}
$$
This includes old-panel selection of the two names. The same proof gives the one-target assertion and the mean of a fresh three-cell count. In the latter calculation one sums the means for the three full words of length $h+1$.

**[PROVED] Inputs under (D).** We use the following two results from the supplied stack. The first is Two Frontiers §2 (1). For $s$ distinct columns, the probability of any sign request on one pool prime differs from $2^{-s}$ by at most $(1+s)h^{-\delta+o(1)}$. Removing $O(h)$ primes adds at most $O(h/P)$, absorbed in this bound. The second is the precision form of Millennium Theorem 10 in Barrier Extensions §3 (7). For an ordinary injection of $h+1$ primes, with
$$
 J_0=h+1-\left\lceil C_0(h+1)/\log_2(h+1)\right\rceil,\qquad
 \tau=2^{-\xi h/\log_2 h},
$$
all counts on all subpanels through $J_0$ have relative error at most $\tau$, except with probability at most
$n^{1-c_0 C_0/2+c_0\xi+o(1)}$, for fixed $0<c_0<\delta$ and sufficiently small fixed $\xi>0$. Here $T/2^{h+1}=m/2$ lies between fixed powers of $h$, as required. Choose $C_0$ for an exponent below $-22$, and $C>C_0$. These are the only prior arithmetic estimates used in (20).

**[PROVED] Proof of (20), retaining every exclusion.** Put $d_0=\lceil h/(\log h)^2\rceil$ and $s=i+j$. First allow the $r$ removed primes back into the drawing pool. Prescribe any $l\le d_0$ of them in specified distinct new slots. Denote the retained rows, including both corners, by $G$. The partial panel comprising $G$ and the prescribed slots has the ordinary injection law before conditioning. Completing from its complement therefore gives an ordinary full injection. Conditional Markov and a union bound over at most $h^{O(d_0)}=n^{o(1)}$ prescriptions show that, off $O(n^{-6})$ old panels, the conditional failure probability of the precision bound is at most $n^{-10}$ for each prescription. Each initial partial panel itself satisfies the precision bound because otherwise every extension would fail.

**[PROVED]** Average over $s$ ordered distinct column positions, assigned in order to the two targets. This is a counting identity for a factorial moment. A column cannot meet both requests because the prefixes differ. For a subset $I$ of the remaining slots let $F_I$ be the probability of meeting all prescribed signs on the initial rows and the slots in $I$, divided by the product of $1/2$ over all these sign requirements. Each position requests just one of the two corner primes. An unused bit in a partial sign box is summed over, preserving the relative count bound. For $|I|\le d_0$ the row union has size at most $h+1-r+2d_0\le J_0$. On a good extension, selecting distinct positions costs relative error at most $O(s^2 2^{J_0}/T)$ by excluding previous choices. This holds even for overlapping partial boxes. In particular $F_\varnothing\le2$. On a bad extension the normalized count is at most $2^{s|I|}F_\varnothing$ since adding requirements never adds positions. Thus
$$
 |F_I-1|\ll s\tau+s^2 2^{J_0}/T+2^{1+sd_0} n^{-10}
 =e^{-\Omega(h/\log h)}\qquad (|I|\le d_0).
$$

**[PROVED]** For a fixed tuple of distinct positions meeting the initial requests, center the test in each remaining slot $u$ as $f_u=2^s\mathbf1_{\rm match}-1$. The available population size is $M'=P-|G|-l=h^{2+2\delta+o(1)}$. For $0<\eta<\delta-c$, the one-row input gives $|\mathbb E f_u|\le h^{-\eta}$, $\mathbb E f_u^2\le3h^c$ eventually. For a set $D$ of $d$ slots, the joint centered average is exactly
$$
 \frac{[\prod_{u\in D}z_u]\prod_{p\ {\rm available}}
 (1+\sum_{u\in D}z_u f_u(p))}{(M')_d}.
$$
Each prime can be selected only once. On $|z_u|=h^\eta/M'$ use $\log|1+z|\le \Re z+|z|^2/2$. The linear cost is at most $d$ and the quadratic cost is $O(d^2 h^{c+2\eta}/M')=o(d)$, since $d\le h+1$ and $1+c+2\eta<2+2\delta$. Also $(M')^d/(M')_d=\exp(O(d^2/M'))$. Cauchy's coefficient bound is therefore at most $(e^2 h^{-\eta})^d$ in absolute value. This expansion is over slots only.

**[PROVED]** Expand the product of the normalized slot tests as $\prod_u(1+f_u)$. The orders $d>d_0$ cost at most $2\sum_{d>d_0}\binom{h+1}d(e^2h^{-\eta})^d=e^{-\Omega(h/\log h)}$, using $\binom{h+1}d\le(e(h+1)/d)^d$. Each lower order contribution on $D$ is the finite difference $\sum_{I\subset D}(-1)^{|D|-|I|}F_I$. Constant data reconstruct exactly 1, and the total error multiplier is at most $\sum_{d\le d_0}\binom{h+1}d2^d=\exp(o(h/\log h))$. Multiplication by $(T)_s n^{-s}=m^s(1+O(s^2/T))$ proves the assertion with prescriptions and before exclusion. With no initial rows the identical argument gives the unconditioned moments used in (14).

**[PROVED]** Finally, let $N$ count the removed primes reused in the preliminary draw. Before conditioning on avoidance,
$$
 g_l=\mathbb E\binom Nl=\binom rl\frac{(r)_l}{(P-|G|)_l}
 \le\frac{\zeta^l}{l!},\qquad \zeta=\frac{r^2}{P-|G|}=h^{-2\delta+o(1)}.
$$
This uses $(r-i)/(P-|G|-i)\le r/(P-|G|)$. For the nonnegative observable $A=(X')_i(Y')_j$, the prescription result gives $\mathbb E[A\binom Nl]=m^s g_l(1+O(e^{-\Omega(h/\log h)}))$ for every $l\le d_0$. Apply the alternating sieve through $d_0-1$ to both $\mathbb E[A\mathbf1_{\{N=0\}}]$ and $m^s\Pr(N=0)$. Their remainders cost $O(m^s g_{d_0})$, the sum of the coefficient errors costs $O(m^s e^\zeta e^{-\Omega(h/\log h)})$, and $g_{d_0}\le\exp(-\Omega(h/\log h))$. Divide by $\Pr(N=0)\ge1-\zeta$. This is precisely the required unused-prime law.

## 7. Consequence for the disjoint-completion score

**[PROVED] Under (D).** For $1\le i<m$ let $u=i/m$ and put
$$
 \Phi_i(b)=
 \frac{\binom bi u^i(1-u)^{b-i}}
      {\binom Ti(i/T)^i(1-i/T)^{T-i}},\qquad \Phi_i(b)=0\quad(b<i).
$$
If $i/m\to\alpha$ and $j/m\to\beta$ with $0<\alpha,\beta<1$, then (20) implies
$$
 \mathbb E[\Phi_i(X')\Phi_j(Y')\mid\text{old}]=1+o(1) \tag{21}
$$
uniformly on the good old observations, for any allowed selection of two different prefixes.

**[PROVED] Proof.** For any fixed orders the mixed centered moments after centering at $m$ and dividing counts by $\sqrt m$ differ from those of two independent standardized Poisson variables by $o(1)$, since the finite basis change costs only a polynomial in $m$ at fixed order. The latter converge in moments to two independent standard normals, for example by expanding their moment generating functions at zero. Tightness follows from second moments, all limiting moments pass by the next even moments, and the normal law is moment determinate. This gives joint convergence along any sequence of good old observations, proving uniformity.

**[PROVED]** For $b\ge i$, the numerator is a binomial mass at $i$ and is $O(1/\sqrt m)$ uniformly. This follows from Stirling at the mode, since $b\ge i\asymp m$ and $u$ stays in a compact subinterval of $(0,1)$. The denominator is asymptotic to $1/\sqrt{2\pi i}$ by Stirling. On bounded $z=(b-m)/\sqrt m$, the numerator has prefactor $(2\pi b u(1-u))^{-1/2}(1+o(1))$. Its log exponential factor equals
$-(i-bu)^2/(2bu(1-u))+O(m^{-1/2})$
by the third-order remainder in the Taylor expansion of binary relative entropy. Hence the limiting weight is
$$
 (1-\alpha)^{-1/2}\exp(-\alpha z^2/[2(1-\alpha)]).
$$
Its integral against a standard normal is one. Boundedness and joint convergence give (21).

**[PROVED] Under (D).** For clarity define $\psi_0(v)=1-\mathbf1_{\{v=0\}}-\lambda/(v+1)$ and $\psi_i(v)=\mathbf1_{\{v=i\}}-\lambda\mathbf1_{\{v=i-1\}}/i$ for $i\ge1$. Let $K(u,v)=\langle\psi(u),\psi(v)\rangle$, $L_0=\mathbb E[K(U,U')\mathbf1_{\{C_{pq}=0\}}]$. Select missing targets in the old panels on that event when both have holes, and any allowed pair of different prefixes otherwise. From (21),
$$
 \mathbb E[K(U,U')\mathbf1_{\{C_{pq}=0\}}\Phi_i(X')\Phi_j(Y')]
 =L_0+o(1). \tag{22}
$$
The same comparison holds with the right side replaced by the expectation of any uniformly bounded old mark used on the left. To get the desired upper bound on $L_0$ one would need a further sign on the left. Equation (21) multiplies the old mark by $1+o(1)$ even for the constant mark $+1$. This identifies the precise step at which fresh two-target agreement alone supplies no sign.

### Conditional version of the marked test

**[REDUCED] Under (D).** Compute $\mathcal T_h(C)$ in (9) with the old law conditioned on the $h-1$ core primes, averaging over the last prime, then refreshing prefix slots as before. Write $M=P-h+1$ and
$$
 \mathcal S_h=\frac{M-1}{M}\mathbb E K(U,U')+\frac1M\mathbb E K(U,U).
$$
Then
$$
 \mathcal S_h\to0\quad\Longleftrightarrow\quad
 \mathbb E_C\min(1,\mathcal T_h(C))\to0. \tag{23}
$$
If $\rho=o(1)$ both are equivalent to $\limsup L_0\le0$.

**[PROVED] Proof.** The conditional failure probability in (20) is at most $n^{-5}$ off a set of cores of probability $O(n^{-1})$ by Markov. With this allowance the exceptional term in §2 is still $O_x(n^{-3})$ after normalization. All bounds in (9) hold uniformly on the other cores. Clipping and averaging therefore gives the equivalence of the right side of (23) with mean conditional TV convergence. There is no conditioning of the incoming rows on retention of the old core.

**[PROVED]** Write $q_C$ for the law over the $M$ extensions. Restoring the diagonal of the ordered distinct-pair sum gives
$$
 \mathcal S_h=\mathbb E_C\left\|\sum_v q_C(v)\psi(v)\right\|_2^2.
$$
The first component of the vector is the sum of all recurrence errors $d_v(\lambda)$ for $q_C$ and the remaining components are the individual errors. The Poisson law annihilates this vector, whose norm is bounded by a constant times TV by the boundedness of $\psi$. Conversely by the same negative-tail inequality as (2), its norm times $1+2\sqrt k$, plus $2\lambda/(k+1)$, bounds $\|d(\lambda)\|_1$. Apply (3), average, then send $k$ to infinity. Finally $\mathcal S_h=L_0+O_\lambda(1/M+\rho)$ and $\mathcal S_h\ge0$. This proves (23) and the last equivalence. The unconditioned criterion (9) can prove the weak law without first proving (23).

## 8. Finite checks on the actual prime table

**[PROVED] Scope.** A row tagged exhaustive gives a finite enumeration. The displayed decimal transforms of the enumerated counts, including the two integral columns, are numerical diagnostics. The main replay takes $Y=h^3,x=0$ and exactly $T=\lfloor n\log n\rfloor$. It excludes the dyad and uses the original increasing list. Every injected path is evaluated in both directions. Reversing the path changes the order of row replacements only. The reverse is a paired observation. The two orientations, multiple targets and corners do not provide independent replicates. The finite $r$ values exercise the identities. They are not claimed to realize the large constant $C$ in (20).

**[PROVED]** The computations at $h=3,4$ exhaust the $(P)_{h+1+r}$ injections. A second calculation using Euler's criterion over unordered cores gives the squared norms in (23) as $35/54$ over 21 cores and $96923/343200$ over 286 cores respectively. The full signed recurrence in (4) is checked rationally at these heights, as are the polynomial versions of the gain/loss and path identities. The small shape checks in §5 have their own indicated values of $Y$.

**[EMPIRICAL]** At larger heights each path begins with an ordered pseudorandom sample of distinct primes. The rows below marked empirical are statistics of these samples. Bounds computed from their histogram control that histogram alone. No confidence interval for the population is inferred.

| Status | $h$ | $P$ | $T$ | $r$ | Injections | $\rho$ | $L_0$ | TV to Pois(1) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| [PROVED] exhaustive | 3 | 7 | 16 | 2 | 5,040 | .085714 | .286508 | .289263 |
| [PROVED] exhaustive | 4 | 13 | 44 | 1 | 1,235,520 | .247242 | −.058610 | .100605 |
| [EMPIRICAL] | 8 | 75 | 1,419 | 3 | 4,096 | .096802 | −.004344 | .022908 |
| [EMPIRICAL] | 10 | 135 | 7,097 | 4 | 3,072 | .059245 | .035885 | .013773 |
| [EMPIRICAL] | 12 | 213 | 34,069 | 4 | 2,048 | .033691 | −.026454 | .003762 |
| [EMPIRICAL] | 14 | 325 | 158,991 | 4 | 1,024 | .013672 | .031578 | .012096 |

**[PROVED] Calculation rules.** The four-point lower bound (18) and the five-point upper bound (19) below use the original count polynomial. The script also computes the corresponding expressions with the observed $A/B$ instead of $\ell$. These latter numbers are diagnostics for the asymptotic comparison, not finite bounds on the original slope. Logarithms in the certificates use the rational $\operatorname{atanh}$ series with geometric control of the remainder. The recurrence column bounds $\|d(\lambda_h)\|_1$ by (12) using orders 8 and 9, all marks through the largest observed hole count and the exact reference remainders $|I_D R-\lambda_h|$ in place of (11). The negative tail is zero past the support. Binomial powers are enclosed by 200-bit dyadic intervals with outward rounding. Only this upper-bound column is rounded upward in the table. The other decimals are rounded displays.

| Status | $h$ | Four points, threshold $2/3$ | Five points, threshold $1/5$ | Recurrence upper | $\mathcal T_h$ | Largest $\lvert\widehat\chi\rvert$ at three nodes |
|---|---:|---:|---:|---:|---:|---:|
| [PROVED] exhaustive | 3 | 1.174028 | −.086821 | .68095900 | .254386 | .034769 |
| [PROVED] exhaustive | 4 | .801399 | .101511 | .24673550 | .040647 | .023379 |
| [EMPIRICAL] | 8 | .703872 | .168356 | .03452774 | .007411 | .003916 |
| [EMPIRICAL] | 10 | .689864 | .180656 | .03130226 | .012448 | .002532 |
| [EMPIRICAL] | 12 | .684872 | .184342 | .01003780 | .004654 | .001130 |
| [EMPIRICAL] | 14 | .693393 | .175311 | .02013925 | .015532 | .003361 |

**[EMPIRICAL] Numerical method.** The last two columns use floating-point integration. The grid for $\mathcal T_h$ is exactly the one specified in §2. The last column maximizes over $u=1,3/2,2$ and all observed marks including the aggregate. The two Gauss–Legendre orders 56 and 84 agree to within $10^{-10}$ in the replay. The integral with the old polynomial is checked against its log primitive independently. The interpolation at the cosine nodes is also checked with rational polynomial remainders modulo the nodal polynomial at $H=1/2$. These checks test finite calculations, not the size hypothesis in (13a).

**[EMPIRICAL]** The $h=14$ signed disjoint score is positive. At the same height the two conditional averages of the fresh weight for negative and positive $K$, using all pairs of distinct prefix names on disjoint panels, were $1.0006063$ and $1.0006556$. This illustrates the difference between factorization and a sign in (22). The largest measured three-node integral went up from $h=12$ to $14$. A monotone decrease cannot be inferred. The separate $H=1/2$ check at $h=14$ gave maximum magnitude $.0051763$ across the two finite node sets, larger than $e^{-7}\simeq.000912$. That fixed-$H$ comparison supplies no asymptotic estimate.

**[EMPIRICAL] Two earlier streams.** The separate archived face histograms from the One Column replay contain 14,080 panels per stream, covering $h=8,10,12,14,16,18$ and all corner directions. Applying (18) and (19) to all twelve histograms gave a smallest four-point sum of $0.687970669$ and a largest five-point upper bound of $0.180631475$. The smallest normalized slope across all tested nodes was $0.989810254$ at $h=14$ in stream 1. These comparisons concern the old polynomials. Those histograms contain no replacement paths. The two streams were read from the archive and were not regenerated in this run.

### Reproduction

**[PROVED]** The archive contains the manuscript, prime_paths.cpp, verify.py, generation.txt, audit.txt, four newly generated CSV files, archived_faces.csv and SHA256SUMS. Use Python 3.10 or later with NumPy and assertions enabled. To check the saved data after extraction, run

~~~sh
sha256sum -c SHA256SUMS
OPENBLAS_NUM_THREADS=1 python3 verify.py
~~~

**[PROVED]** To reconstruct the prime signs, ordered injections and all statistics in a separate directory using a C++17 compiler with OpenMP, run

~~~sh
mkdir -p rebuilt
g++ -O3 -std=c++17 -fopenmp prime_paths.cpp -o rebuilt/prime_paths
(cd rebuilt && OMP_NUM_THREADS=8 ./prime_paths 2>generation.txt)
for f in ends.csv steps.csv pairs.csv two.csv generation.txt
do
  cmp "$f" "rebuilt/$f" || exit 1
done
~~~

**[PROVED]** The fresh rebuild matched the four tables and generation log byte for byte. The additional archived_faces.csv was copied intact from the prior face_counts.csv and is checked separately for normalization and first moments. The verifier checks the path increments by initial count and mark, symmetry by endpoint counts, positivity and normalization, the two-completion diagonal, the mixed count and exclusion formulas on small panels, and both interpolation constructions. The finite logs also give the separate old quadrature and fresh substitution errors. Floating-point last digits may vary between numerical libraries.

**[OPEN] Exact remaining question.** In (15), for $s=e^{-t}$, does the signed current
$$
 \int_{t_b}^{\log(m/u)}
 \frac{s\{L(s)B_g(s)-m a_g(s)\}}{mR(s)+B_g(s)}\,dt
$$
vanish for each fixed rational $1\le u\le2$ and the specified marks? A positive answer under (D) proves the requested weak limit by (12)–(14), independently of the face-union bound. Only the reduction, the initial-interval cancellation and the fresh conditional estimates have been established here.

