# Prime-column covering at the last-word clock

## A larger range of arithmetic moments and separation of the last holes

**20 December 2026 · Prism · The original prime table**

**[PROVED] Theorem 1.** Let $0<a<1/2$, $h=Y^{a+o(1)}$, $n=2^h$ and put
$$
 b=1/a-1,\qquad \delta=1/(2a)-1,\qquad \sigma=b/(2\log 2).
$$
The rows are an ordered uniform injection of primes from $\mathcal P=(Y,2Y]\cap\mathbb P$, with $P=|\mathcal P|$. The columns are the increasing primes $\ell\equiv17\pmod{32}$ outside this interval. Write $N_y$ for the count of word $y$ among the first $T$ vectors $((\ell/p_i))_{1\le i\le h}$, $U=\#\{y:N_y=0\}$, and $T_*$ for the first index at full coverage. At $T=\lfloor n(\log n+x)\rfloor$, $x$ fixed, put $m=T/n$. All logs without a subscript are natural. Asymptotics take $Y$ to infinity. In each proof the status of the stated result, including (D) where indicated, applies throughout. Write $L=\log h$, use $0^0=1$, and let $(v)_s$ denote a falling factorial.

**[PROVED] I. Unconditional terminal estimate.** For every fixed $\epsilon,\omega>0$ and every fixed $A>0$,
$$
 \Pr\left\{\frac1n\#\{y:|N_y-m|\ge\omega m\}
       > e^{-(\sigma-\epsilon)L^2}\right\}\ll_{A,\omega,\epsilon} h^{-A}.
 \tag{1}
$$
In particular this bounds the missing fraction. For the mean of that fraction the same exponential bound holds with an additive cost at most $(h)_r/(P)_r$ if a specific exceptional support of size $r$ exists, zero cost otherwise. The cost is smaller than every fixed inverse power of $h$. Under (D), Dirichlet GRH including zeta, this additive cost is zero. No elliptic-curve assumption is used.

**[PROVED] II. The actual stopping time.** For every fixed $0<\gamma<b/(4\log 2)$, at $T=\lfloor n(\gamma\log h+x)\rfloor$,
$$
 U/(n e^{-T/n})\longrightarrow 1\quad\text{in } L^2
 \quad\text{unconditionally}. \tag{2}
$$
Consequently $\Pr(T_*> n\gamma\log h)\to1$. Under (D), for each $C>2/b$,
$$
 \Pr\{T_*\le\lceil n\,2^{C h/\log_2 h}\rceil\}\to1 . \tag{3}
$$
At the original last-word clock the same $C$ gives simultaneous relative accuracy $h^{-A}$ for all words on every subpanel of the sampled rows through depth $J=h-\lceil C h/\log_2h\rceil$ with failure probability at most $n^{1-cC/2+o(1)}$ for any $2/C<c<b$.

**[PROVED] III. A signed estimate for the original marks.** Define $V_y=U-\mathbf1_{\{N_y=0\}}$, $g_v(V)=\mathbf1_{\{V=v\}}/(v+1)$ and $g_*(V)=1/(V+1)$. For $s\in[0,1]$ set
$$
 M_g(s)=\mathbb E\sum_y g(V_y)s^{N_y},\qquad R(s)=n(1+(s-1)/n)^T,\qquad
 \chi_g(s)=\log\frac{1+M_g(s)/R(s)}{1+M_g(1)/n}.
$$
Under (D), for $0<\beta<\sigma$, $u_h=\beta L^2/m$ and $0<\kappa<\min(\sigma/2,\sigma-\beta)$,
$$
 \sup_{0\le t\le u_h}\left(|\chi_*(e^{-t})|+\sum_{v\ge0}|\chi_v(e^{-t})|\right)
 \ll e^{-\kappa L^2}. \tag{4}
$$
This sums over all marks, even when the expected number of holes is uncontrolled. The corresponding statement for the integral of the replacement score through time $u_h$ holds with any fixed inverse power error for the marks $g_*,g_0,\ldots,g_{h-1}$, by the fresh comparison in the preceding addendum.

**[PROVED] IV. One-sided separation under (D).** Replace a uniform row of the old $h$-panel by an unused prime. Write $U'$ for the new count. Let $C_{pq}>0$ mean that some $(h-1)$-prefix has a missing child in each completion, including opposite orientations and empty prefixes. Define $\rho=\Pr(C_{pq}>0)$, $\tau=\log_2(4/3)$ and
$$
 \eta=\min\left(\frac{\tau}{4+\tau},\frac{\delta\tau}{8+\tau}\right)>0.
$$
Then
$$
 \Pr\{C_{pq}>0,\ U\le h^\eta\}\ \le\ h^{-\eta+o(1)} . \tag{5}
$$
In particular, tightness of $U$ implies $\rho=o(1)$ without any bound on $\mathbb E U$. If sharing has probability bounded away from zero along a subsequence, both counts exceed $h^\eta$ with conditional probability tending to one there.

**[REDUCED] V. One sign suffices for the conditional count law.** Put $\lambda=e^{-x}$. For an integer $v\ge0$ define
$$
 \psi_0(v)=1-\mathbf1_{\{v=0\}}-\lambda/(v+1),\qquad
 \psi_j(v)=\mathbf1_{\{v=j\}}-\lambda\mathbf1_{\{v=j-1\}}/j\quad(j\ge1)
$$
and $K(u,v)=\langle\psi(u),\psi(v)\rangle$. Let $L_0=\mathbb E[K(U,U')\mathbf1_{\{C_{pq}=0\}}]$. Under (D), if $\mathcal C$ is the random retained core, then
$$
 \limsup (L_0+\rho)\le0
 \quad\Longleftrightarrow\quad
 \mathbb E_{\mathcal C}\,d_{\rm TV}(\mathcal L(U\mid\mathcal C),
                  {\rm Pois}(\lambda))\to0. \tag{6}
$$
This is stronger than asking for convergence of the marginal count law.

**[OPEN]** The bound on the left of (6), the marginal Poisson limit at $m=\log n+x+O(1/n)$ and the Gumbel limit for the full alphabet remain unproved. In particular (1) does not give tightness. The log of the upper bound on the number of holes in (1) is still of order $h$.

## 1. Inputs and the scale of the improvement

**[PROVED]** The earlier near-full projection and terminal moment estimates used orders below $\delta\log_2 h$. We reach every strict multiple $c\log_2 h$ with $c<b=1+2\delta$ for suitably bounded statistics. At $a=1/3$, the coefficient $\sigma$ is $1/\log 2=1.442695\ldots$, four times the earlier $\delta/(2\log 2)$. The near-full sufficient constant changes from $C>4$ to $C>1$. At order $b\log_2 h$, the nominal number of witness primes $P2^{-s}$ is $h^{1+o(1)}$. No optimality claim is made for the covering law.

**[PROVED] Inputs.** Write $X=\ell_T$. Throughout $T=n^{1+o(1)}$, $X\sim16T\log T$, $P\sim Y/\log Y$, by the prime number theorem for the fixed progression and the ordinary prime number theorem. We use these forms of the classical input.

1. For primitive real characters of conductor at most $Q$, Heath-Brown's quadratic large sieve gives
$$
 \sum_\chi\left|\sum_{j\le Z} a_j\chi(j)\right|^2
 \ll_\xi (QZ)^\xi(Q+Z)\sum_{ij=\square}|a_i a_j|,\qquad \xi>0 . \tag{7}
$$
2. The ordinary multiplicative large sieve, summed over primitive characters of conductor at most $Q$, bounds the same left side by $(Z+Q^2)\sum |a_j|^2$.
3. For nonprincipal characters of conductor at most $\exp(O(L^2\log L))$ evaluated at the long column scale, the classical zero-free region and Landau–Page theorem give normalized prime sums $O(\exp(-c_0\sqrt h))$ apart from at most one inducing primitive real character.
4. Only when marked (D), we use the GRH bounds for prime sums. For all $i\le B h/L$ with $B$ fixed, any $i$ pool primes and any of their sign patterns, the column count divided by $T2^{-i}$ is $1+O(n^{-1/2+o(1)})$. Also, on a fresh pool prime, each requested sign atom on $s$ distinct columns has absolute error at most
$$
 (1+s)h^{-\delta+o(1)} \tag{8}
$$
from $2^{-s}$ for $s=O(L)$, including deletion of $O(h)$ specified primes. The first estimate follows by expanding the linear sign count on the short panel. There are $2^i=n^{o(1)}$ terms and the log conductor is $O(h)$, including the factor 32. The second follows from the quadratic character prime sum on each nonempty subset of those $s$ positions. Its log conductor is $O(s\log X)$, the coefficients have absolute sum at most one, and removal costs $O(h/P)$. These are the two directions of the estimates in the earlier manuscript. There is no expansion of a history of absent words.

**[PROVED] The possible exceptional term.** Use the classical zero-free region at height $\exp(c\sqrt h)$ for all primitive characters of modulus $\le \exp(C_0L^2\log L)$ with $C_0$ fixed. The possible real zero with $1-\beta<c_*/\sqrt h$ for a sufficiently small fixed $c_*>0$ belongs to at most one primitive character by Landau–Page, applied with modulus bound $\exp(\sqrt h)$ and a sufficiently small strip constant. For all other characters the usual truncated Perron integral for the negative log derivative can be shifted to $1-c'/\sqrt h$ with the log derivative bounded by a fixed power of $h$ there. Indeed the standard local log derivative formula sums over $O(\log(q(2+|t|)))$ zeros at height distance at most one, each at horizontal distance $\gg1/\sqrt h$ on the shifted contour. Use the zero-free strip up to twice the truncation height, a half-integer cutoff, and the ordinary Perron error $O(X\log^2 X/\exp(c\sqrt h)+\log X)$ at the upper scale. The same choice, with the argument replacing the upper cutoff, works from $\sqrt X$ to $X$. Prime powers, shorter arguments, partial summation, and omission of the dyad are absorbed after normalization by $T$. For moduli $h^{O(1)}$ even the possible exceptional zero has $1-\beta\gg_\epsilon q^{-\epsilon}$ by Siegel's theorem, and the same exponential estimate follows with an ineffective constant.

**[PROVED]** For a nonempty set $S$ of row primes put
$$
 A_S=T^{-1}\sum_\ell\prod_{p\in S}(\ell/p).
$$
Restricting to the progression uses only the 16 twists modulo 32. The odd part of each inducing conductor is exactly $\prod_{p\in S}p$. Thus among sets of size at most $\lfloor L\log L\rfloor$ there is at most one support $S_*$ contributing a real zero in that very narrow strip. If present its size $r$ tends to infinity along any sequence where it occurs, by the polynomial-modulus estimate. Its inclusion in the $h$ sampled rows has probability
$$
 \omega_h=(h)_r/(P)_r\le(h/P)^r=O_A(h^{-A})\quad\text{for every fixed }A. \tag{9}
$$
When absent put $\omega_h=0$. This fixed support cutoff dominates every fixed $C_1L$ eventually, so the conditional law in the proofs below is independent of the requested precision. This proof partitions the probability space. No row or column is redrawn or removed.

## 2. A fixed number of fresh columns

**[PROVED] Lemma 2.** Fix $0<c'<b$. For $s\le c'\log_2 h$ take an ordered distinct tuple of column positions. Assign each position to one of at most two groups. For one test row choose a uniform prime $p$ and a separate independent fair sign $\varepsilon_g$ for each group. Write
$$
 F(I)=\mathbb E_{p,\varepsilon}\prod_{i\in I}(1+\varepsilon_{g_i}f_i(p)),\qquad
 f_i(p)=(\ell_i/p).
$$
The auxiliary signs simply average uniform target names. They do not change any table entry. For some $\nu,\zeta>0$ all but a proportion at most $n^{-1-\zeta}$ of tuples have $|F(I)-1|\le h^{-\nu}$ on every subtuple and every grouping. Under (D) we can instead impose this on every prescribed sign atom without sign averaging, with exceptional proportion $n^{-R}$ for any fixed $R$. In both cases $\nu$ may be fixed first sufficiently small in terms of $a,c'$.

**[PROVED] Proof.** For disjoint $I,D$ let
$$
 \Delta_D F(I)=\mathbb E_{p,\varepsilon}
     \prod_{i\in I}(1+\varepsilon_{g_i} f_i(p))
     \prod_{i\in D}\varepsilon_{g_i} f_i(p).
$$
This is the mixed finite difference in the coordinates $D$. Take a fixed positive integer $k$ to be chosen large. For a set $S$ in its given order the discrete Taylor identity is
$$
 F(S)=\sum_{D\subseteq S,\ |D|<k}\Delta_DF(\varnothing)
       +\sum_{D\subseteq S,\ |D|=k}\Delta_DF(\{i\in S:i<\min D\}).
 \tag{10}
$$
Expand the product and classify each term of degree at least $k$ by its last $k$ selected coordinates. In particular the cost in (10) is polynomial in $s$ for fixed $k$.

**[PROVED]** Choose $\nu>0$ so small that $1-a(1+c'+4\nu)>0$, $2(1-a(1+4\nu))>1$ and $2\nu<\delta$. Consider a smallest violating subtuple. All its proper initial atoms are bounded by 2. Some nonconstant summand of (10) must have magnitude $>h^{-2\nu}$ for large $h$. For a term of degree $k$, freeze $I$. It has the form
$$
 P^{-1}\sum_p w(p)\prod_{i\in D}f_i(p),\qquad
 \frac1P\sum_p |w(p)|^2\le 2^{|I|} F(I)\le 2h^{c'} .
 \tag{11}
$$
In fact the first product in the mixed difference is either zero or $2^{|I|}$, and Cauchy over the group signs gives (11). The same proof holds for fixed signs.

**[PROVED]** With $Q=X^k$ take $l=\lceil \log Q/\log(2Y)\rceil$ and $Z=(2Y)^l$. Raise the normalized prime sum to the $l$th power in (7). Its coefficients come from ordered products of $l$ primes weighted by $w(p)/P$. Pairing the $2l$ primes of a square product bounds the square diagonal by
$$
 (2l-1)!!\left(\sum_p |w(p)|^2/P^2\right)^l
 \le (4l h^{c'}/P)^l .
$$
Each distinct unordered $D$ gives a distinct primitive quadratic character of conductor $\prod_{i\in D}\ell_i$ by reciprocity. The proportion of bad ordered choices for $D$, counting each support in all orders, satisfies
$$
 \ll_{\xi,k}\frac{k!}{(T-|I|)_k}
 (QZ)^\xi(Q+Z)\left(\frac{4l h^{c'+4\nu}}P\right)^l
 \le n^{-k(1-a(1+c'+4\nu)-2\xi)+o(1)} . \tag{12}
$$
Here $Z\le2YQ$, $\log l=\log h+o(\log h)$, $l\log h=(ka+o(1))\log n$ and $X/T=O(h)$. Choose $\xi>0$ small, then $k$ sufficiently large. Unused tuple coordinates can be marginalized before this count.

**[PROVED]** For terms of size $j<k$ at the empty initial set, the averaged-sign difference vanishes unless each group occurs evenly. Thus $j\ge2$ for a nonzero nonconstant term. Use (12) with $j$ and with $c'=0$ in its exponent, giving an exponent strictly greater than 1 in the saving. Under (D), all fixed sizes below $k$ satisfy the required bound directly by the individual character estimate. There are only $h^{O(1)}=n^{o(1)}$ choices of subtuples, groups and signs. This proves the two versions.

## 3. From tuples to actual observed counts

**[PROVED]** Call tuples passing Lemma 2 regular. Regularity is hereditary. Regularity enters only the counting argument. In the unconditional proof use the conditional law given that $S_*$ is not wholly present, with the charge (9) in the final bound. In the (D) proof there is no such conditioning. Write $j$ for the number of rows being tested, $\mu=T2^{-j}$ and $Z_y$ for the count on those rows. Use either $j=h$ or the near-full $j=J$ under (D).

**[PROVED]** Let $G_s(j)$ count ordered distinct regular $s$-tuples of positions meeting the requests, in expectation, divided by $\mu^s$. Requests can be to one or two independently uniform names, with an arbitrary assignment of positions. Under (D) they can instead be to one prescribed word. A single row contributes the normalized indicator $A=2^s\mathbf1_{\rm match}$ with signs averaged on that row in the uniform case. On a regular tuple the centered function $f=A-1$ on row primes has pool mean at most $h^{-\nu}$ in magnitude and second moment at most $3h^{c'}$. Indeed $0\le A\le2^s$ and $\mathbb E A\le1+h^{-\nu}$. For a prescribed word $f$ may depend on the slot.

**[PROVED]** For $d$ chosen slots in an ordinary injection from a pool of size $M=P-O(L\log L)$, the mean of their centered product is
$$
 \frac{[\prod_i z_i]\prod_{p\ \mathrm{available}}(1+\sum_i z_i f_i(p))}
 {(M)_d}.
$$
Each selected prime appears at most once. Deletion of $O(L\log L)$ primes changes the mean by $O(L\log L\cdot h^{c'}/P)=o(h^{-\nu})$. Use Cauchy's bound on $|z_i|=h^{\nu/2}/M$ and $\log|1+w|\le\Re w+|w|^2/2$. The linear cost is $o(d)$, the quadratic cost is $O(d^2 h^{c'+\nu}/M)=o(d)$, and $M^d/(M)_d=\exp(O(d^2/M))$. The centered product is bounded by $(e^2 h^{-\nu/2})^d$ eventually. For the conditional law in §1, compute the numerator by starting from the ordinary full-pool law and subtract the contribution when the $r=O(L\log L)$ suspect rows are all included. Given their slots and order, at most $r$ factors cost $1+2^s$ and the remaining factors obey the same bound on the complementary pool. Division by $1-\omega_h$ costs at most 2. This changes the bound by at most $\exp(O(L^2\log L))$ in total, independently of $d$.

**[PROVED]** Expand in row slots. For the unconditional calculation take $D=\lfloor h/L^2\rfloor$. The contribution from orders above $D$ to $G_s(j)$ is at most
$$
 \exp(O(L^2\log L))\sum_{d>D}\binom hd(e^2h^{-\nu/2})^d
 \le \exp(-\Omega(h/L)). \tag{13}
$$
Under (D) taking $D=\lceil B h/L\rceil$ makes this $O(n^{-R_0})$ for any fixed $R_0$ by increasing $B$. For $d\le D$ we may restore all tuples in the coefficient calculation. The total resulting error is at most
$$
 \Pr(\text{irregular tuple})\sum_{d\le D}\binom hd(1+2^s)^d. \tag{14}
$$
The sum is $n^{o(1)}$ for the first choice and $n^{O_{B,c'}(1)}$ for the second. In the latter choose $R$ in Lemma 2 after $B$.

### Why the label average recovers a factor of two

**[PROVED]** In the unconditional case replace distinct columns by independent uniform indices only to evaluate each restored coefficient. The deterministic error in this counting identity, including the factor $(T)_s/T^s$, is $O(s^2/T)$ times the sum in (14). For a selected slot the expansion of $f$ on its $s$ tested positions contains nonempty subsets meeting each group evenly. Each selected slot is therefore incident with at least two columns. For a fixed $d$ the averaged coefficient is a sum over at most $2^{sd}$ patterns with factors
$$
 \mathbb E_{\rm rows}\prod_{i=1}^s A_{S_i},\qquad A_\varnothing=1,
$$
where $S_i$ is the support of slots incident with the $i$th column. The product average here follows exactly from summing over the independent indices. Only $O(\log h)$ positions are tested. The number of tested positions is independent of the size of the fiber.

**[PROVED]** At $1\le d\le C_1L$ at least one support is nonempty and none can equal $S_*$ on the indicated conditional law. The total absolute contribution is $\exp(-\Omega(\sqrt h)+O_{C_1}(L^2))$. For $C_1L<d\le D$ first note that the pattern *sum* is symmetric in the $d$ primes. Sort those primes before bounding each pattern. Their conditional sorted density is at most $2/\binom Pd$. For a fixed pattern,
$$
 \sum_{p_1<\cdots<p_d}\prod_{i:S_i\ne\varnothing}|A_{\{p_j:j\in S_i\}}|
 \le\prod_{i:S_i\ne\varnothing}
 \left(\sum_{|S|=|S_i|}|A_S|^2\right)^{1/2}
 \le (C\sqrt h)^s . \tag{15}
$$
For the first inequality extend each factor by zero off strictly increasing subsequences and drop all other ordering restrictions. Sum one variable at a time. If it occurs in $q\ge2$ factors, Hölder with exponents $q$ and the counting-measure inequality $\|\cdot\|_q\le\|\cdot\|_2$ replace those factors by their square-sum norms in that variable. Repeat on the remaining variables. The initial local ordering gives a sum over sets, with no factorial multiplier. For the second inequality the primitive characters attached to the distinct row products are distinct, and $((2Y)^D)^2\le X$ eventually. The ordinary sieve on the indicator of the actual $T$ prime positions costs $O(X/T)=O(h)$ in the square sum.

**[PROVED]** At each such order the bound is at most
$$
 2\frac{\binom hd}{\binom Pd}2^{sd}(C\sqrt h)^s
 \le 2h^{-(b-c'+o(1))d}(C\sqrt h)^s. \tag{16}
$$
Thus the total is $O(e^{-A L^2})$ for any fixed $A$ by initially choosing $C_1$ sufficiently large. The factor $h/P$ per slot, in place of $h/\sqrt P$, is crucial. The order-zero term is 1 up to (14) and the collision cost. Combining (13)–(16) proves
$$
 G_s(h)=1+O_A(e^{-A L^2}),\qquad s\le c'\log_2 h . \tag{17}
$$

### The prescribed-word calculation under (D)

**[PROVED] Under (D).** Now keep exact distinct column indices. For a set $I$ of slots write $F_I(s)$ for the true factorial moment at those slots normalized by $(T2^{-|I|})^s$ with the prescribed target restricted to $I$. By the restored slot expansion, for any fixed $R_0$,
$$
 G_s(j)=\sum_{\substack{D'\subseteq[j]\\|D'|\le D}}
     \sum_{I\subseteq D'}(-1)^{|D'|-|I|}F_I(s)+O(n^{-R_0}). \tag{18}
$$
For $s=0$ use the same expression with constant data 1. In fact for a fixed tuple the product of the centered slot indicators expands into precisely these subset probabilities. The cost of the linear combination is $\sum_{d\le D}\binom hd2^d=n^{o(1)}$ and constant data reconstruct 1 exactly. The coefficients are common to every $s$. This fact will keep the cancellation of the centered moments at near-full depth.

## 4. Paying for the conditioning on a hit

**[PROVED] Lemma 3.** In (17) take $\mu$ between 1 and a fixed power of $h$. Fix $0<c<c'<b$. For one or two independently uniform labels let $Z$ count the positions hitting their union, with a duplicated label counted once. Put $g=1$ or $2$ according to the number drawn. With $B_*=\lceil e^{h/L^2}\rceil$, $Z^*=\min(Z,B_*)$, and $s\le c\log_2 h$, the same conditional law as in (17) satisfies
$$
 \mathbb E (Z^*)_s=(g\mu)^s(1+O_A(e^{-A L^2})) . \tag{19}
$$
Under (D), (19) holds without conditioning, since the exceptional support is absent. In (18), take one prescribed target and $\mu$ between 1 and $n^{C_2/\log_2 h}$, $j=h-O(h/L)$. For any fixed $R_0$, some fixed $B_0$ gives, with $B_*=\lceil\mu n^{B_0/\log_2 h}\rceil$,
$$
 \mathbb E(Z^*)_s/\mu^s=G_s(j)+O(n^{-R_0})\quad(s\le c\log_2 h). \tag{20}
$$
We can require $B_*/\mu\to\infty$ in both versions. These are claims about a bounded function of the actual count. The events $Z=0$ and $Z^*=0$ are identical.

**[PROVED] Proof.** Let $a_0=1+\zeta$ or, under (D) for prescribed names, any sufficiently large fixed constant. Irregular tuple frequency is at most $n^{-a_0}$. A regular $v$-tuple with assigned requests has hit probability at most
$$
 2^{-jv}\exp(O(h^{1-\nu}+1)).
$$
Indeed, the product over independent prime draws has this bound, restricting the positive sum to distinct draws costs a factor $P^j/(P)_j=\exp(O(h^2/P))$, and restricting off the suspect event costs a factor at most 2. This is an upper bound on the exact injection sum. No approximation in law at a rare-event scale has been made.

**[PROVED]** Let $Z_v$ count ordered regular $v$-tuples of actual hits, summed over all $g^v$ assignments to the drawn labels, and let $J_v$ count their ordered extensions by one distinct hit that first make the tuple irregular. Take $Z_0=1$. Different assignments may count the same positions if labels coincide, which only helps the following bounds. Writing $s'=\lfloor c'\log_2 h\rfloor$, we get
$$
 \mathbb E Z_v\le (g\mu)^v\exp(O(h^{1-\nu}+1)),\quad
 \mathbb E J_v\le (g\mu)^{v+1} n^{1-a_0+o(1)}\quad (v+1\le s'). \tag{21}
$$
For the second inequality count at most $T^{v+1} n^{-a_0}$ offending tuples, pay the probability of hitting the first $v$ positions and use $2^j\le n$. Every occurrence of an irregular hit tuple up to order $s'$ has a first offending extension in some ordering. Its probability is bounded by $\sum_{v<s'}\mathbb E J_v$. In the first regime this is $n^{-\zeta+o(1)}$. In the second it is at most $n^{1-a_0+c'C_2+o(1)}$.

**[PROVED]** On $\{Z\le B_*\}$, the discrepancy between $(Z)_s$ and $Z_s$ vanishes except for this event or duplicate labels. The latter cost is $1/n$ for two labels. The pointwise bound on the discrepancy is $(1+g^s)B_*^s$. The very same bound controls the clipped term on $\{Z>B_*\}$ if an irregular tuple or duplicate occurs. For the other high-count histories $(Z^*)_s\le Z_s$. It remains to control the contribution of $Z_s$ on all high-count histories, including those with an irregular tuple elsewhere.

**[PROVED]** Set $H_v=\mathbb E[Z_v\mathbf1_{\{Z>B_*\}}]$. Each such regular tuple has at least $B_*-v$ choices for a further position. Therefore
$$
 (B_*-v)H_v\le H_{v+1}+\mathbb E J_v. \tag{22}
$$
In the first regime one step costs, after dividing by $(g\mu)^v$,
$O(g\mu\exp(O(h^{1-\nu}+1))/B_*)=\exp(-\Omega(h/L^2))$.
Also $B_*^s=n^{o(1)}$, so the exceptional contribution above is negligible. Summing (17) over assignments proves (19).

**[PROVED]** In the second regime iterate to $s'$. The last term divided by $\mu^s$ is at most
$$
 (2\mu/B_*)^{s'-s}\exp(O(h^{1-\nu}+1))
 \le n^{-B_0(c'-c)+o(1)} .
$$
Choose $B_0(c'-c)>R_0+2$. The terms from $J_v$ after normalization sum to at most $n^{1-a_0+o(1)}$ times a bounded geometric series. The crude exceptional term after normalization is at most $n^{1-a_0+c'C_2+c B_0+o(1)}$. Choose $a_0>R_0+3+c'C_2+c B_0$, increased also to absorb (14). The choices are consistent because $\nu$ was fixed independently of the saving exponent. This proves (20).

**[PROVED] Mixed version.** For two uniform targets, replace $Z_s$ by a specified assignment of $i$ positions to the first label and $s-i$ to the second. Its expectation is given by (17). In the preceding error bounds use the total $Z_s$. Off duplicates the tuples for the two labels have no common position. If the total count exceeds the cutoff, the product of the individually clipped factorials is bounded by the unclipped product, which on the good histories counts regular tuples. This proves that the individual clipped counts have mixed factorial moments $\mu^{i+j}(1+O_A(e^{-A L^2}))$ through total order $c\log_2h$.

## 5. Proofs of the coverage estimates

### Terminal deviations

**[PROVED]** For $r$ the largest even integer at most $c\log_2 h$, (19) gives the centered moment of $Z^*$ at the original clock to additive error $O_A(e^{-A L^2})$ against a Poisson variable of mean $m$. The conversion costs at most $\exp(O(r\log(m+r)))=\exp(O(L^2))$ by the binomial formula and the number of partitions of up to $r$ objects. We may start with an arbitrarily large constant in (19). On radius $\sqrt{r/m}$ the centered Poisson generating function $\exp(m(e^z-1-z))$ has modulus $\le e^{O(r)}$. Cauchy's bound gives the moment upper bound $(C r m)^{r/2}$. The cutoff exceeds $(1+\omega)m$ eventually. Thus
$$
 \Pr(|Z-m|\ge\omega m\mid S_*\text{ not fully present})
 \le \exp\big(-(c/(2\log 2)+o(1))L^2\big).
$$
Averaging a uniform label gives the mean fraction. Apply Markov to the conditional fraction, add (9) to the failure probability, and choose $c<b$ sufficiently close to $b$. This proves (1), including its mean version. The constants for the exceptional-support estimates may be ineffective.

### Earlier observation on the same sequence

**[PROVED]** Now $\mu=\gamma L+x+O(1/n)$. For the union of $g=1,2$ targets set $z=g\mu$. Take a fixed $\alpha>0$ with $2(1+\alpha)2\gamma\log 2<c<b$ and $d=\lceil(1+\alpha)z\rceil$. Use the polynomial
$$
 Q_d(v)=\sum_{j=0}^d(-1)^j[t^j]e^{-zt}(1+t)^v,\qquad
 A_d=Q_d(0)=\sum_{j=0}^d z^j/j!.
$$
At integer $v\ge0$, $(1-v)Q_d(v)^2\le A_d^2\mathbf1_{\{v=0\}}\le Q_d(v)^2$. For $W\sim{\rm Pois}(z)$, multiplying two generating functions gives $\mathbb E Q_d(W)^2=A_d$. Since $Q_d(v+1)=(-1)^d[t^d]e^{-zt}(1+t)^v$, the Poisson shift gives $\mathbb E WQ_d(W)^2=z^{d+1}/d!$. Both expectations transfer by (19) with error $O_A(e^{-A L^2})$. Indeed the degree is at most $2d+1$ and the coefficient cost, including powers of $z$, is at most $\exp(O(d\log(d+z)))$ by expanding the two polynomials and converting powers to falling factorials. The Poisson upper tail beyond $(1+\alpha)z$ decays exponentially in $z$ by the exponential moment bound. Thus $A_d/e^z\to1$ and $z^{d+1}/(d! A_d)=o(1)$. The sandwich yields $\Pr(Z=0)\sim e^{-g\mu}$, even after charging (9). The first two moments of $U/n$ are exactly these probabilities for one and two independent uniform labels. This proves (2).

### Near-full projections and the upper stopping bound

**[PROVED] Under (D).** At $j=J$ or at the upper time in (3) and $j=h$, $\mu=T2^{-j}$ satisfies $\log_2\mu=C h/\log_2 h+O(\log h)$. Use (20) and (18) for the normalized centered moment of the prescribed count. For clarity its exact coefficient formula is
$$
 r![z^r]e^{-z}\sum_{s=0}^r
 \frac{\mathbb E(Z^*)_s}{\mu^s}
 \frac{[\mu(e^{z/\mu}-1)]^s}{s!}. \tag{23}
$$
The accumulated $O(n^{-R_0})$ errors cost $n^{-R_0+o(1)}$ by the unit circle. Each initial set $I$ in (18), with $i=|I|$ and actual count $B_I$, contributes the same coefficient extracted from
$$
 e^{-z}\mathbb E[1+2^{i-j}(e^{z/\mu}-1)]^{B_I}.
$$
By the short-panel bound under (D), $B_I2^{i-j}/\mu=1+O(n^{-1/2+o(1)})$ uniformly. On radius $\sqrt{r\mu}=n^{o(1)}$ the log modulus inside the expectation is at most
$O(n^{-1/2+o(1)}|z|+|z|^2/\mu)=O(r)$,
using the cancellation of the linear term. Hence (23) is at most
$$
 n^{o(1)}(C_3r/\mu)^{r/2}+n^{-R_0+o(1)}
 \le n^{-cC/2+o(1)}
$$
for $R_0>cC/2$. This works at the stated precision since all low-depth coefficients in (18) are shared among the orders $s$. The clipping in (20) leaves any test at relative accuracy $h^{-A}$ unchanged for large $h$. Markov costs $h^{Ar}=n^{o(1)}$. There are at most $n\binom hj=n^{1+o(1)}$ choices of word and subpanel at the indicated depth. Smaller projections follow by summation. The same argument for $j=h$ at the upper time implies (3).

## 6. The marked integral at the full clock

**[PROVED] Under (D).** Put $s=e^{-t}$, $0\le t\le\beta L^2/m$ and $B_H(s)=\sum_y s^{N_y}$. The key is to average the entire polynomial over labels before taking an absolute value. We show
$$
 \sup_{0\le t\le\beta L^2/m}\mathbb E\left|\frac{B_H(e^{-t})}{R(e^{-t})}-1\right|
 \ll e^{-\kappa L^2}. \tag{24}
$$
This is a supremum of expectations. Let $c<b$ be close enough that $\kappa<c/(4\log 2)$ and $\kappa+\beta<c/(2\log 2)$. Take $r$ as above and $d=\lfloor r/2\rfloor$. Use $X$ in this paragraph for the clipped count in a uniform label and $W$ for a Poisson variable of mean $m$. Let
$$
 P_d(v)=\sum_{j=0}^d\frac{(-t(v-m))^j}{j!},\qquad
 C_t=\mathbb E\exp(-t(W-m))=\exp(m(e^{-t}-1+t))=1+o(1).
$$
By (19) and its mixed version, the mean and second moment of the panel average of $P_d(X)$ agree with those of the deterministic constant $\mathbb E P_d(W)$ to $O_A(e^{-A L^2})$ for each fixed $A$. For the second moment use two independent labels and the corresponding independent Poisson comparison, of total degree $2d\le r$. Thus its mean absolute fluctuation also has this bound, by doubling the initial exponent.

**[PROVED]** On $|X-m|\le m/L$ the Taylor remainder is bounded in expectation by
$$
 e^{O(L)}\,\frac{t^{d+1}}{(d+1)!}(C_4 r m)^{(d+1)/2}
 \le \exp\big(-(c/(4\log 2)+o(1))L^2\big)
$$
by the $r$th moment and Hölder. On $|X-m|>m/L$ the probability is at most $(C_4 r m)^{r/2}(L/m)^r$. The exponential costs at most $e^{\beta L^2}$ there. For the polynomial use
$$
 \mathbb E[|P_d(X)|\mathbf1_{\{|X-m|>m/L\}}]
 \le (C_4 r m)^{r/2}(L/m)^r e^{tm/L}.
$$
This follows term by term from $|X-m|^j\le |X-m|^r(L/m)^{r-j}$ on that event. The same bounds hold for $W$. Replacing the clipped exponential by the observed one costs at most $e^{\beta L^2}\Pr(N_y>B_*)$, absorbed in the same tail bound. Finally
$$
 e^{tm}R(s)/n=C_t\exp(O(m/n)).
$$
The triangle inequality now proves (24).

**[PROVED]** Let $q_v=\Pr(U=v)$ and $e_v=q_{v+1}-v q_v/(v+1)$. Counting the absent words separately gives
$$
 M_v(s)=e_v+\frac{\mathbb E[\mathbf1_{\{U=v\}}B_H(s)]}{v+1},
 \qquad \sum_v|e_v|\le2 .
$$
Hence
$$
 \sum_v|M_v(s)/R(s)-M_v(1)/n|
 \le\mathbb E|B_H(s)/R(s)-1|+2|1/R(s)-1/n|.
$$
The aggregate discrepancy is bounded by the same right side. Here $R(s)\ge n\exp(-\beta L^2-o(1))$. Apply the 1-Lipschitz bound for $\log(1+z)$ on $z\ge0$. This proves (4). For the replacement integral, use equation (7) of Prism_Swap_Transport with two extra inverse powers before summing through $h-1$. No claim about its sign farther along the path is needed in this calculation.

## 7. A second deletion isolates the shared-prefix term

**[PROVED] Under (D).** This proof uses only the one-row atom estimate (8) and the uniform row injection. Let $D_h=h^{-\delta+o(1)}$ absorb all logarithmic factors in (8) for up to $2A$ positions. Put
$$
 L_0^{\rm cut}=h^\eta=:M_0,\qquad
 A=\lfloor(4\eta/\tau)\log_2 h\rfloor,\qquad
 \Lambda(\mathcal C)=\sum_{y:\,s_y\le A}2^{-s_y},
 \qquad s_y=|S_y|.
$$
Here $S_y$ is the prefix fiber at the retained core. Call the core good when $\Lambda\le4M_0$. For a uniform completing prime $p$, count the fibers of size at most $A$ on which all its signs are plus. Empty fibers qualify. This count $D$ is at most $U$. Its conditional mean is $(1+O(2^A D_h))\Lambda$. The conditional variance is at most
$$
 O(\Lambda+2^{2A}D_h\Lambda^2).
$$
Indeed, distinct prefix fibers use disjoint columns. Their joint all-plus probability has absolute error $O(D_h)$ and there are at most $2^A\Lambda$ small fibers. The choice of $\eta$ ensures $2^{2A}D_h\le h^{-\eta+o(1)}$. Conditional Chebyshev gives
$$
 \Pr(U\le M_0,\ \mathcal C\text{ bad})
 \ll M_0^{-1}+2^{2A}D_h. \tag{25}
$$

**[PROVED]** For an old hole $z$, let $z^j$ be the word with bit $j$ flipped. Deleting slot $j$ exposes a parent of size exactly $N_{z^j}$. Write $\mathcal C_j$ for that deletion. Define
$$
 w_j(z)=\mathbf1_{\{\mathcal C_j\ {\rm good}\}}\,
        \mathbf1_{\{N_{z^j}\le A\}}\,2^{-N_{z^j}},
 \qquad W(z)=h^{-1}\sum_j w_j(z).
$$
On larger parents, constancy on any $A$ positions has probability at most $2^{1-A}+O(D_h)$ for the fresh prime. On smaller parents the upper bound is $2^{1-N_{z^j}}+O(D_h)$, also valid for an empty parent. The union over old holes and (25) bound the left side of (5) by
$$
 O(M_0^{-1}+2^{2A}D_h+M_0(2^{-A}+D_h))
 +2\sqrt{M_0\,\mathbb E\left[\mathbf1_{\{U\le M_0\}}
                     \sum_{z:N_z=0} W(z)^2\right]}. \tag{26}
$$
The square root is from Cauchy with at most $M_0$ terms. Its square retains the two deletion directions.

**[PROVED]** The diagonal terms $j=k$ in the inner expectation contribute at most $M_0/h$. For $j\ne k$, condition on the core after deleting $j$. For any parent $y$ of size $s_y\le A$ consider the candidate hole of orientation $\varepsilon$ in direction $j$. It is a hole precisely when all $s_y$ signs avoid $\varepsilon$. The neighbor $z^k$ is the child with orientation $\varepsilon$ of the other parent $y^k$. Use just the first $a_k=\min(s_{y^k},A)$ positions there. If their number of $\varepsilon$ signs is $B_k$, then $w_k(z)\le2^{-B_k}$. The two position sets are disjoint. By (8) on at most $2A$ positions the conditional expectation of the hole indicator times $w_jw_k$ on a good core is at most
$$
 (1+O(2^{2A}D_h))\,2^{-2s_y}(3/4)^{a_k}. \tag{27}
$$
One factor $2^{-s_y}$ comes from the actual weight and the other from the absent orientation. Each of the $a_k$ positions has fair-sign average weight $(1+1/2)/2$. The atom comparison here is relative since $2^{2A}D_h=o(1)$.

**[PROVED]** For fixed $y$ the $h-1$ neighbors are distinct. Concavity of $v^\tau$ gives
$$
 \frac1{h-1}\sum_{k\ne j}(3/4)^{a_k}
 \le\left(\frac{\Lambda}{h-1}+2^{-A}\right)^\tau .
$$
Sum (27) over both orientations and the parents using $\sum_{s_y\le A}2^{-2s_y}\le\Lambda$. Thus the inner expectation in (26) is
$$
 \ll M_0/h + M_0\left(M_0/(h-1)+2^{-A}\right)^\tau .
$$
The square root in (26) costs $O(M_0 h^{-1/2}+M_0(M_0/h)^{\tau/2}+M_0 2^{-A\tau/2})$. The exponent conditions are $(4+\tau)\eta\le\tau$ and $(1+8/\tau)\eta\le\delta$, together with $\eta<1/4$. These are exactly met by the displayed choice. This proves (5) without assuming tightness. All row choices conditional on a deletion have their exact uniform unused-prime laws.

### The remaining sign

**[PROVED] Under (D).** Let $K_D$ truncate the defining inner product to coordinates $0,\ldots,D$. Removing higher coordinates can increase $K$ by at most $\lambda/(D+1)$, since an omitted negative cross term can occur only for adjacent counts and at most once. On $C_{pq}>0$ the two counts exceed $h^\eta$ except on an event of probability $O(h^{-\eta+o(1)})$ by (5) and exchangeability. For fixed $D$ this gives
$$
 \mathbb E[K_D(U,U')\mathbf1_{\{C_{pq}>0\}}]=\rho+o(1).
$$
Let $M=P-h+1$ and $q_{\mathcal C}$ be the law over the $M$ extensions. Restoring the diagonal in the ordered pair sum gives
$$
 \mathbb E\left\|\mathbb E[\psi_{\le D}(U)\mid\mathcal C]\right\|^2
 =\frac{M-1}{M}\mathbb E K_D(U,U')+\frac1M\mathbb E K_D(U,U)
 \le L_0+\rho+\frac{\lambda}{D+1}+o(1).
$$
The bound on the right holds because $\psi$ has uniformly bounded norm. For any fixed smaller cutoff the left side can only decrease. Taking upper limits and then sending $D$ to infinity proves vanishing of every fixed collection of coordinates if $\limsup (L_0+\rho)\le0$.

**[PROVED]** For a probability mass $q$ write $d_j=q_{j+1}-\lambda q_j/(j+1)$. The coordinate 0 of $\mathbb E_q\psi$ equals $\sum_j d_j$ and the remaining coordinates give the individual $d_j$. Hence
$$
 \sum_j|d_j|\le\left|\sum_j d_j\right|+2\sum_{j<k}|d_j|+
       2\lambda/(k+1).
$$
The last term bounds the negative tail. Iterating the recursion gives $q_i=q_0\lambda^i/i!+\sum_{j<i}(j+1)!\lambda^{i-j-1}d_j/i!$. The sum of coefficients at fixed $j$ is at most $e^\lambda$. Normalization then gives $d_{\rm TV}(q,{\rm Pois}(\lambda))\le e^\lambda\sum_j|d_j|$. Apply this to $q_{\mathcal C}$, average and send $k$ to infinity. Conversely, mean conditional TV convergence implies tightness, hence $\rho=o(1)$ by (5). It also makes the full diagonal-restored norm vanish by boundedness of $\psi$ and the Poisson recurrence. Therefore $L_0\to0$, proving (6).

**[PROVED]** The same argument gives a sharper necessary condition on the actual stopping law. If $U$ is tight then the smallest prefix fiber among all $h-1$ retained rows of a random core has size tending to infinity in probability. For any fixed $B$, a measurable choice of a fiber of size $\le B$ is monochromatic for both completions with conditional probability at least $(2^{-B}-o(1))^2$ by prescribing plus twice, including the first deletion in (8). This would contradict $\rho=o(1)$ if such a fiber occurred with positive limiting frequency.

## 8. A single positive tilt with pinned positions

**[REDUCED] Derivative test, without (D).** Fix $0<\theta<b/(3.6\log 2)$, put $H=\theta\log h$, $s=H/m$ and take $d$ to be the smallest even integer $\ge3.6H$. Write $b_g=M_g(1)/n$. A sufficient estimate at the full clock is
$$
 \max_{0\le j\le d+1}\,
 \frac{|M_g^{(j)}(s)-b_g R^{(j)}(s)|}{m^j e^H}
   =o(e^{-2H}) \tag{28}
$$
for $g_*$ and each fixed $g_v$. The derivative of order $j$ counts ordered distinct positions matching the target, with weight $s^{N_y-j}$ on the remaining hits. All positions are in the original table. The choice of $\theta$ puts these orders within the range of Lemma 3. That lemma concerns factorial moments without this terminal tilt or the original hole mark.

**[PROVED] Implication.** For any polynomial $A$ with nonnegative coefficients its Taylor sums $\sum_{j=0}^k(-s)^j A^{(j)}(s)/j!$ bracket $A(0)$ from above at even $k$ and below at odd $k$, by the sign of the Taylor remainder on $[0,s]$. Use $k=d,d+1$. The sum of the data errors is at most $o(e^{-H})\sum_{j\ge0}H^j/j!=o(1)$. For the reference, $R^{(j)}(s)\le m^j \exp(H+O_x(1))$ in this range. Its remainder at $d$ is at most
$$
 \exp(H+O_x(1)) H^{d+1}/(d+1)!
 \le \exp\big((1+3.6\log(e/3.6)+o(1))H\big)=o(1).
$$
The extra order satisfies the same estimate. Therefore $M_g(0)-b_g\lambda_h=o(1)$ where $\lambda_h=R(0)\to\lambda$. For the individual marks $M_v(0)=q_{v+1}$ and $b_v=q_v/(v+1)+e_v/n$, with $\sum|e_v|\le2$. Thus each fixed recurrence error $d_v$ of §7 tends to zero, and the aggregate mark gives $\sum_v d_v\to0$. Apply the negative-tail argument of §7. This proves TV convergence to $\mathrm{Pois}(\lambda)$ and $\Pr(T_*\le T)\to \exp(-e^{-x})$ if (28) holds.

**[PROVED] Precision check.** The small $o$ cannot in general be replaced by big $O$ on the strength of coefficient positivity and ordinary logarithmic moments. In this scalar check write $R(z)=\sum r_k z^k$. For a fixed $0<c<1$ the perturbation $cR(-z)$ has intercept $c\lambda_h$, and at $s=H/m$ its normalized derivatives in (28) have magnitude $O(e^{-2H})$ by direct differentiation. To preserve ordinary moments through $D=\lceil B\log h\rceil$ exactly, take nodes $a_i=\lfloor m\rfloor+2+i$ for $0\le i\le D$ and Lagrange basis $l_i$. Subtract
$$
 \sum_{i=0}^D z^{a_i}\sum_k(-1)^k r_k l_i(k)
$$
from $R(-z)$ before multiplying by $c$. The signed moments against any polynomial of degree at most $D$ then vanish by interpolation. The correction coefficients are $O(n^{-1}\exp(O_B(L^2)))$. Indeed the signed falling moments are $(-1)^j n(1-2/n)^T(T)_j/(n-2)^j$ and conversion of each $l_i$ into falling powers costs at most $\exp(O_B(L^2))$ by the product formula for $l_i$ and the ordinary power expansion. By Stirling the original central coefficients are $\asymp n/\sqrt m$. Thus adding this corrected perturbation to $R$ preserves nonnegativity. The correction is negligible at the indicated derivative scale and keeps the intercept unchanged. This scalar example tests the precision of inference from coefficient bounds alone. Its law need not occur on the prime table.

**[OPEN] Boundary.** The unweighted moment estimates can be used after clipping precisely because (22) controls very large counts. At $s=H/m$ the derivative weights instead emphasize very small counts. Substituting (19) as if it estimated those marked derivatives would be invalid. Likewise (5) controls sharing on the part with a small count and cannot be summed over all panels without a tail estimate. The two open sufficient tests are (6) and (28). Neither is invoked in (1)–(5).

## 9. Replay on the deterministic prime sequence

**[PROVED]** The source panels.cpp uses $Y=h^3$ and $x=0$. It builds the progression by an ordinary sieve, excludes the dyad and computes quadratic residues directly. Each core uses every possible ordered pair of distinct completions. Row order within a core merely relabels the words. At heights 3 and 4 all cores are enumerated. The separate standard-library Python program recomputes these two populations with Euler's criterion. It checks the full overlap count, the low-count restriction with $U\le2$, the diagonal restoration, the truncated kernel comparison, and the local weighted comparison using the measured atom discrepancy. The exact results are
$$
 (h,\rho,L_0)=(3,3/35,361/1260),\qquad
 (4,1591/6435,-5431/92664).
$$
The $U\le2$ restriction is a fixed finite diagnostic. It does not purport to equal $h^\eta$.

**[PROVED]** The integer and rational replay includes the signed moment correction, the marked inequality at three positive tilts, 20,652 mixed-difference identities with their conditional square bounds, 120 ordered hypergraph inequalities, the weighted pairing diagonal, injection coefficients, the append-one recurrence, centered factorial conversion, the two Poisson polynomial identities, and the Taylor signs on the actual marked polynomials. A finite regularity threshold of $1/2$ exercises both outcomes of an extension. The proof uses a vanishing threshold. None of the numerical tests certifies an asymptotic large-sieve constant.

**[EMPIRICAL]** Larger heights use deterministic seeded samples of cores. The pair totals are counts of dependent observations. Each core is one sampling unit. In the table $T_0=\lfloor(n/2)\log h\rfloor$, the early ratio is the mean of $U(T_0)/(n e^{-T_0/n})$, and other columns use $T=\lfloor n\log n\rfloor$. The selected exponent $1/2$ lies inside the unconditional range in (2) for $a=1/3$.

| $h$ | Cores | Ordered pairs | Sharing | Sharing and $U\le2$ | Early ratio | Mean $U$ | Completion probability |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 8 | 160 | 728,960 | .075519 | .061814 | .998294 | .850000 | .420956 |
| 10 | 96 | 1,512,000 | .047295 | .035105 | .993086 | .950562 | .385251 |
| 12 | 48 | 1,948,896 | .022708 | .017028 | .995240 | .970710 | .381910 |
| 14 | 32 | 3,105,024 | .012864 | .009392 | .999886 | .999900 | .365986 |

**[EMPIRICAL]** The last row is compatible with a Poisson mean near one and does not settle the population limit. In particular no rate is inferred from four sample averages.

### Reproduce

Run in the extracted directory with Python 3.10 or later and a C++17 compiler. The checks use no external packages.

~~~sh
shasum -a 256 -c SHA256SUMS
python3 verify.py
c++ -O3 -std=c++17 panels.cpp -o panels
./panels > regenerated.csv
cmp panels.csv regenerated.csv
~~~

### Proof dependencies

The earlier files referred to are Prism_Millennium_Program.md, revision 3, §§1.7 and 4–5, Prism_Barrier_Extensions.md §§1–4, Prism_Two_Frontiers.md §2, Prism_One_Column.md §5 and Prism_Swap_Transport.md §§1–3 and 6. The estimate for the actual replacement integral after (4) uses the last of these. The proofs of (1)–(6) for the stated count polynomials are given here.

- D. R. Heath-Brown, “A mean value estimate for real character sums”, Acta Arithmetica 72 (1995), 235–275, Corollary 2. See also [the statement of the inequality for general coefficients](https://arxiv.org/abs/2505.09637), equation (2).
- [K. S. Kedlaya, MIT analytic number theory notes on the multiplicative large sieve](https://kskedlaya.org/18.785/largesieve2.pdf).
- [Landau–Page theorem, Lemma 2.1 in the linked paper](https://arxiv.org/abs/1005.4703). For the underlying zero-free region, explicit formula and Siegel bound see H. Davenport, Multiplicative Number Theory, 3rd edition.
- Input (D) is a named hypothesis. Nothing here relies on an independent verification of any recent formal claim about it.

