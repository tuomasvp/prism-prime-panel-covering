# Prism addendum | Prescribed words after revealing most rows

**20 December 2026 · Proof draft for comparison with revision 3 of the Millennium Program**

## What changes

There are two distinct inputs. **(D)** is the Riemann hypothesis for the Riemann zeta function and primitive Dirichlet $L$-functions, as in Prism §4.2. **(E)** is the Riemann hypothesis for the completed $L$-functions of elliptic curves over $\mathbb Q$. These are the scopes reported for families 384 and 386, respectively. All uses here are explicit. The external formal builds have not been repeated here. No higher symmetric power hypothesis is used.

The main advance comes from (D), Theorem 10's method and an endpoint polynomial of growing degree. The targets may have entropy zero. They may even be selected after looking at a typical panel with only $O(h/\log h)$ rows left to sample. The final section on earlier constructions records consequences of (D) for translated prime searches.

**Main results.** For a list of $K=h^{o(1)}\to\infty$ targets, Theorem C1 gives a Poisson limit for the missing count even with just one row left. It computes exactly how the conditional law of the missing names separates from the independent reference. Theorem C2 gives uniform relative probabilities of prescribed final orders when $\lceil C h/\log_2 h\rceil$ rows remain. For a deterministic list, Theorem D gives a Gaussian limit for the normalized elliptic trace at the completing prime, independent of the Gumbel time. Section 7.1 characterizes when the final primes have independent Gaussian marks. These conclusions leave the full $2^h$-word conjecture open.

### Model and first results

Let $0<a<1/2$, $h=Y^{a+o(1)}$, $n=2^h$ and $\delta=1/(2a)-1$. Use the actual increasing primes $\ell\equiv17\pmod{32}$ outside $(Y,2Y]$, and $h$ ordered distinct row primes drawn uniformly from that interval. Let $P$ be the size of the row pool. Write $w_\ell=((\ell/p_i))_{i=1}^h$ with Legendre symbols. In particular $P=h^{1/a+o(1)}$. Logs are natural unless indicated.

Fix $C>2/\delta$. Allow either no preview, $j=0$, or the preview
$$
 k=\left\lceil C h/\log_2 h\right\rceil,\qquad j=h-k.
$$
Write $\mathcal F_j$ for the first $j$ sampled rows and the information they reveal. A list of distinct targets may depend on $\mathcal F_j$ and on the deterministic column list. Its size $K$ is deterministic. Denote by $U_{\mathcal W}(T)$ its number of missing words and by $T_{\mathcal W}$ its completion index.

**Theorem A. Prescribed lists under (D).** All assertions below with a preview hold conditionally, uniformly on events of prefix probability tending to one, and hence also in the full sampling law.

**Slowly growing lists.** If $K\to\infty$ and $\log K=o(\log h)$, then for every fixed real $x$ and $T=\lfloor n(\log K+x)\rfloor$,

$$
 U_{\mathcal W}(T)\Rightarrow{\mathrm{Pois}}(e^{-x}),\qquad
 \Pr(T_{\mathcal W}\le T)\longrightarrow\exp(-e^{-x}).
 \tag{A1}
$$

**Polynomial lists.** If $K=h^{\gamma+o(1)}$ for $0<\gamma<\delta/(4\log 2)$, then

$$
 T_{\mathcal W}/(n\log K)\longrightarrow1\quad\text{in probability}.
 \tag{A2}
$$

For such polynomial lists at the centered time in (A1), the factorial moment of each fixed order $m$ with $m\gamma<\delta/(2\log 2)$ tends to $e^{-mx}$. There is no assertion of all orders at a fixed positive $\gamma$.

**Finite lists.** For every fixed finite list at $T=\lfloor nx\rfloor$ with $x>0$, its individual counts converge jointly to independent Poisson laws of mean $x$. At $T/n\asymp h$ the corresponding centered counts divided by $\sqrt{T/n}$ tend jointly to independent standard normals, with convergence of all fixed mixed moments on the stated good prefixes. The list can include the constant words in both results.

In Prism_Power the sufficient exponent for the location claim on deterministic lists was $\delta/(16\log2)$ with a minimum-entropy condition and without (D). Here that sufficient exponent increases by a factor of four under (D). For $a=1/3$ the constants are approximately 0.04508 and 0.18034. The original unconditional result is retained. The old fixed-time all-minus statement already appears with separate analytic input in Prism_First_Primes, Theorem 3.

**Theorem B. Law of the actual hit positions under (D).** For $m$ distinct distinguished labels, record at every column which of the $m$ labels it hits, or zero if it hits none. Set $h^{-A}\le T/n\le h^A$ for a fixed $A>0$. If
$$
 \mu=mT/n\le\gamma\log h,\qquad \gamma<\frac{\delta}{2e\log2},
 \tag{B1}
$$
the law of this entire recorded sequence is within $O(h^{-\kappa})$ in total variation of the following reference, for some $\kappa>0$ depending on the fixed margins.

* Without a preview, the reference is independent over columns with probability $1/n$ for each distinguished label.
* With a preview, keep the actual prefix of each column. The reference gives each compatible distinguished label probability $2^{-k}$ independently from column to column. Incompatible labels have probability zero.

Here the reference describes the comparison law only. The prime table, its order, and all sampled rows in the experiment are unchanged. This statement concerns the marked hit sequence. Section 6 treats the missing set at a different clock. For a single fixed word the no-preview result implies TV convergence of its first index to a geometric variable of parameter $1/n$, including the tail beyond the tested prefix. This strengthens convergence on fixed rescaled intervals.

## 1. Two arithmetic estimates

Assume (D). For $X=\ell_T$ we have $\log X\sim h\log2$ by the fixed progression prime number theorem. The following two estimates hold on the whole indicated time range. They are the two directions of Prism (44)–(46).

1. For a fixed constant $B>0$, any $i\le B h/\log h+1$ prescribed distinct rows and any specified signs, the count among the first $T$ columns is $T2^{-i}(1+O(n^{-1/2+o(1)}))$.
2. For $s\le c\log_2h$ distinct columns, $0<c<\delta$, the fraction of all pool primes with any specified vector of $s$ signs is
$$
 2^{-s}+O(h^{-\delta+o(1)}).
 \tag{1}
$$
The orientations in (1) are prescribed, including all plus and all minus.

For clarity, conditional on (D), the prime ideal theorem for an abelian field of degree $d$ and absolute discriminant $\Delta$ gives a completely split prime count up to $X'$ of
$$
 \frac{\operatorname{li}(X')}{d}
 +O\!\left(\sqrt{X'}\left(\log X'+\frac{\log\Delta}{d}\right)+1+\#\{\text{ramified primes}\}\right).
$$
This follows by dividing the prime ideal count by $d$, bounding primes of residue degree at least two by $O(\sqrt{X'})$ after division, and using abelian factorization. The constants are uniform. To count a specified involution $g$, subtract complete splitting in the full field from complete splitting in the fixed field of $\langle g\rangle$, allowing for ramification.

For the first estimate use the compositum of the 32nd cyclotomic field and the fields of the square roots of the $i$ primes. The degree is $16\cdot2^i$, by odd ramification and independent square classes. Quadratic reciprocity gives $(\ell/p)=(p/\ell)$ since $\ell\equiv1\pmod4$. The Frobenius element $(17,\text{signs})$ is an involution. The logarithmic root discriminant is $O(1+i\log Y)$ by the discriminant of a product basis. Subfields have no larger root discriminant. Subtracting the row dyad costs $O(Y)$, and comparison with $i=0$ gives the stated relative error. For (1) use the square roots of the $s$ distinct column primes, degree $2^s$ and logarithmic root discriminant $O(1+s\log X)$. Complete splitting deals directly with the identity. Subtract counts at $Y,2Y$ and divide by $P$. The error is $O(Y^{-1/2}\log Y(\log Y+s\log X))$, as claimed. Removing an exposed prefix costs another $O(h/P)$ in the absolute proportion.

## 2. Interpolation with different requests in different slots

For $1\le s\le c\log_2 h$, let $q=2^{-s}$. For a given ordered tuple of $s$ distinct columns and each remaining slot $i$, let $A_i(p)$ indicate the prescribed $s$ signs in that slot, and put $w_i(p)=A_i(p)/q-1$. Given the first $j$ rows the remaining pool has size $M=P-j$. For $0<\eta<\delta-c$ let $\epsilon=h^{-\eta}$. By (1),
$$
 \left|M^{-1}\sum_p w_i(p)\right|\le\epsilon,\qquad
 M^{-1}\sum_p w_i(p)^2\le3h^c .
 \tag{2}
$$
These hold uniformly, since $h^c h/P=o(h^{-\eta})$.

For a subset $I$ of $d$ different slots, the without-replacement average of their product equals
$$
 \frac{[\prod_{i\in I}z_i]\prod_{p}\left(1+\sum_{i\in I}z_iw_i(p)\right)}{(M)_d}.
 \tag{3}
$$
Each term uses any one prime at most once. The coefficient is indexed by labelled slots, so there is no further $d!$. Throughout, $(u)_d$ denotes a falling factorial. On $|z_i|=u=1/(M\epsilon)$, use $\log|1+z|\le\Re z+|z|^2/2$ and (2). The numerator polynomial has modulus at most
$$
 \exp\left(d+\frac{3d^2 h^c}{2M\epsilon^2}\right)=\exp(d+o(d)).
$$
Indeed $h^{1+c+2\eta}/M=o(1)$ because $1/a=2+2\delta$. Since $(M)_d=M^d\exp(-O(d^2/M))$ for $d\le h$, multivariate Cauchy bounds (3) by $(e^2\epsilon)^d$ for large $h$. This estimate works even if every slot asks for a different orientation. It produces no $2^s$-term expansion of a fiber.

For arbitrary full words $z_1,\ldots,z_s$, repetitions allowed, let $F(I)$ be
$$
 \frac{2^{s(j+|I|)}}{(T)_s}
 \sum_{\ell_1,\ldots,\ell_s}^{\ne}
 \Pr\bigl(w_{\ell_t}|_{[j]\cup I}=z_t|_{[j]\cup I}\ 
                  \text{for all }t\mid\mathcal F_j\bigr).
 \tag{4}
$$
All columns in the ordered sum come from the first $T$ primes. Write $R$ for the $k=h-j$ remaining slots. The subset difference
$$
 B(I)=\sum_{L\subseteq I}(-1)^{|I|-|L|}F(L)
$$
equals the same prefix sum with the normalized product of the $w_i$ on $I$ inserted. Thus $|B(I)|\le F(\varnothing)(e^2\epsilon)^{|I|}$. Inverting the difference gives $F(R)=\sum_{I\subseteq R} B(I)$.

Choose $D_0=\lceil B h/(\log h)^2\rceil$ for fixed $B>0$. Provided $F(\varnothing)\le2$, the total absolute cost of $|I|>D_0$ is at most
$$
 2\sum_{d>D_0}\left(\frac{e^3h^{1-\eta}}d\right)^d
 \le \exp\left(-(B\eta+o(1))h/\log h\right).
 \tag{5}
$$
The cost of reconstructing the terms of order $\le D_0$ from their initial values is bounded by
$$
 \sum_{d\le D_0}\binom hd 2^d=\exp(o(h/\log h)).
 \tag{6}
$$
Constant data $F(I)=1$ reconstruct exactly one. Thus it suffices to have $|F(I)-1|\le\exp(-\Omega(h/\log h))$ through $D_0$. With $j=0$ this follows from the first estimate of §1. Indeed, assigning $s$ distinct positions to boxes of sizes $b_y$ and requests of multiplicity $m_y$ gives exactly $\prod_y(b_y)_{m_y}$. The relative cost of excluding equal positions is $O(s^2/\min b_y+s^2/T)$ over the requested boxes.

## 3. How much of the panel can be seen first?

The precision of the preview matters in (6). A bound by fixed inverse powers of $h$ alone would not suffice. We record the stronger consequence of the centered-moment proof of Theorem 10.

Choose $C_0<C$ and $0<c_0<\delta$ with $c_0 C_0/2>1$. Let $J=h-\lceil C_0 h/\log_2 h\rceil$. For all sufficiently small fixed $\xi>0$, with probability $1-O(n^{-\beta})$ for some $\beta>0$, simultaneously for every projection onto at most $J$ slots and every one of its words, the relative count error is at most
$$
 \tau_h=2^{-\xi h/\log_2 h}.
 \tag{7}
$$

**Proof of the precision claim.** Let $r$ be the largest even integer $\le c_0\log_2 h$. At depth $i$ let $N_i$ be the count in an independent uniform word, $\lambda_i=T2^{-i}$, and $G_s(i)=\mathbb E(N_i)_s/\lambda_i^s$, $s\le r$. With $j=0$, apply (3)–(5) to the request that all $s$ positions hit the same word and average the word over all labels. Use $c_0$ instead of $c$ and the longer truncation $D_1=\lceil B_1 h/\log h\rceil$. The averaged quantity depends only on the subset size $i$. It equals $G_s(i)T^s/(T)_s$. The tail now costs $\exp(-(B_1\eta+o(1))h)$, so for any fixed $A_1$ we can take $B_1$ large enough to get
$$
 G_s(J)=\sum_{d\le D_1}\binom Jd\sum_{i=0}^d(-1)^{d-i}\binom di G_s(i)
 +O(n^{-A_1}).
$$
The total absolute coefficient cost is $n^{o(1)}$. This also holds for $s=0$ with $G_0=1$.

To keep the centering intact use
$$
 \mathbb E(N_J/\lambda_J-1)^r
 =r![z^r]e^{-z}\sum_{s=0}^r
       G_s(J)\frac{[\lambda_J(e^{z/\lambda_J}-1)]^s}{s!}.
$$
Each initial index $i$ thus contributes the same coefficient extracted from
$e^{-z}\mathbb E[1+2^{i-J}(e^{z/\lambda_J}-1)]^{N_i}$.
This identity follows by binomial expansion and retains repeated positions. By §1, uniformly $N_i2^{i-J}/\lambda_J=1+O(n^{-1/2+o(1)})$ for $i\le D_1$. On $|z|=\sqrt{r\lambda_J}=n^{o(1)}$, the log modulus for each realized count is bounded above by
$$
 O(n^{-1/2+o(1)}|z|)+O(|z|^2/\lambda_J)=O(r).
$$
Here $|z|/\lambda_J=o(1)$ and the linear term cancels against $-z$. Cauchy's bound, and the unit circle for the interpolation error, give
$$
 \mathbb E(N_J/\lambda_J-1)^r
 \le n^{o(1)}(C_1r/\lambda_J)^{r/2}+n^{-A_1+o(1)}
 \le n^{-c_0 C_0/2+o(1)}.
$$
This uses only $h^{-A}\le T/n\le h^A$. Markov costs $\tau_h^{-r}=n^{c_0\xi+o(1)}$. Summing over all $2^J\binom hJ\le n^{1+o(1)}$ choices gives (7) if $1+c_0\xi<c_0 C_0/2$. Marginalizing counts handles all smaller projections.

**Conditioning.** We have $j+D_0\le J$ eventually. Restrict to prefixes for which the conditional probability of failure of (7) is at most $n^{-\beta/2}$. Markov loses $O(n^{-\beta/2})$ of the prefixes. Such a prefix itself satisfies (7), since otherwise conditional failure would be certain.

For every set of $\le D_0$ remaining slots, the good full histories in the conditional expectation in (4) have relative error
$$
 O(s\tau_h+s^2 2^J/T)=\exp(-\Omega(h/\log h)).
$$
On failure, the normalized count is at most $2^{sD_0}F(\varnothing)$ by the deterministic prefix count, and $F(\varnothing)\le2$. Thus the bad contribution is at most $2^{1+sD_0}n^{-\beta/2}=n^{-\beta/2+o(1)}$. This estimate is simultaneous over all requests. We never condition the remaining row draws on the good full histories in (3).

Combining with (5)–(6) proves, for some $\nu>0$,
$$
 \boxed{\quad |F(R)-1|\le E_h:=\exp(-\nu h/\log h)
 \quad\text{for every }s\le c\log_2h
 \text{ and all requests}.\quad}
 \tag{8}
$$
The same accuracy holds for $F(\varnothing)$ and for one or two remaining slots. For $j=0$ there is no exceptional set. Only fixed constants $c<\delta$ and $C>2/\delta$ are used. In particular (8) tolerates targets selected by an arbitrary rule based on the prefix.

## 4. A growing-degree endpoint calculation

Select any $m$ distinct names. Write $Z$ for the number of columns hitting their union, $\mu=mT/n$. Assigning each distinct ordered position to one of the $m$ labels and summing (8) gives
$$
 \mathbb E[(Z)_s\mid\mathcal F_j]=\mu^s(1+O(E_h+s^2/T)).
 \tag{9}
$$
This uses exactly $m^s$ nonnegative terms. With separately specified multiplicities the same calculation gives the mixed factorial moments of individual counts, each normalized by $(T/n)^s$ where $s$ is the total degree.

Take $d$ largest with $2d+1\le c\log_2 h$. Define the Poisson orthogonal polynomials and an endpoint test by
$$
 e^{-\mu t}(1+t)^u=\sum_{i\ge0}C_i(u)t^i/i!,\qquad
 Q_d(u)=\sum_{i=0}^d(-1)^i C_i(u)/i!,\qquad
 A_d=Q_d(0)=\sum_{i=0}^d\mu^i/i!.
$$
For $B\sim{\mathrm{Pois}}(\mu)$, multiplying two generating functions and averaging gives $e^{\mu tv}$ at arguments $t,v$. Hence $\mathbb E Q_d(B)^2=A_d$. The shift identity $Q_d(u+1)=(-1)^d C_d(u)/d!$ and the Poisson size bias give
$$
 \mathbb E[BQ_d(B)^2]=\mu^{d+1}/d!.
$$
For every nonnegative integer $u$,
$$
 (1-u)Q_d(u)^2\ \le A_d^2\mathbf1_{\{u=0\}}\ \le Q_d(u)^2.
$$
This is where the endpoint problem for limited independence helps. Both test degrees grow with $h$. Neither is a fixed-degree test on a frozen last-row fiber.

Here is an explicit error check for transfer. The sum of the absolute falling-factorial coefficients of $Q_d$ is at most $e^{1+\mu}$, by expanding the generating function. For its square use
$$
 (u)_i(u)_j=\sum_{v\le\min(i,j)}\binom iv\binom jv v!(u)_{i+j-v},
 \quad u(u)_i=(u)_{i+1}+i(u)_i.
$$
When $\mu=O(\log h)$ the total cost in (9) is at most $\exp(O(\log h\log\log h))$ times $E_h+O(d^2/T)$. Thus for some $\nu'>0$ and $R_h=\exp(-\nu' h/\log h)$,
$$
 \frac1{A_d}-\frac{\mu^{d+1}}{d! A_d^2}-R_h
 \le\Pr(Z=0\mid\mathcal F_j)
 \le\frac1{A_d}+R_h .
 \tag{10}
$$
If $\limsup\mu/\log h<\delta/(2\log2)$ choose $c<\delta$ with $d\ge(1+\varepsilon)\mu$ eventually. Poisson Chernoff bounds give $\Pr(B\ge d)\le\exp(-\Omega_\varepsilon(d))$, using the exponent $d\log(d/\mu)-d+\mu$. Since $A_d=e^\mu\Pr(B\le d)$, (10) gives
$$
 \Pr(Z=0\mid\mathcal F_j)=e^{-\mu}(1+O(h^{-\epsilon_1}))
 \tag{11}
$$
for some $\epsilon_1>0$. The cost of the lower test relative to $e^{-\mu}$ is bounded by $\mu\Pr(B=d)/\Pr(B\le d)^2$. This explicit relative precision is needed for simultaneous absences.

**Conclusions.** At the stated clock the factorial moment of order $m$ of the number of missing names equals the sum over $(K)_m$ ordered choices of the probability in (11). The floor costs $O(m/n)$ in $\mu$. If $\log K=o(\log h)$, every fixed $m$ is allowed. Factorial moments yield (A1), since the Poisson law is moment determinate. The exceptional preview probability also suffices for unconditional moments here, since $K^m$ is at most polynomial. The assertion is uniform on the good prefixes by the same argument applied along arbitrary choices of them.

For $K=h^{\gamma+o(1)}$, the centered-clock condition is $m\gamma<\delta/(2\log2)$. At $(1-\varepsilon)n\log K$, $m=1,2$ give a mean asymptotic to $K^\varepsilon$ and variance little-oh of the squared mean. At $(1+\varepsilon)n\log K$, $m=1$ gives a mean tending to zero. Take $0<\varepsilon<1$ and intersect the two good-prefix events. This proves (A2). The same proof gives concentration of the total missing fraction about $e^{-T/n}$ in relative error for $1\le T/n\le\gamma\log h$, $\gamma<\delta/(4\log2)$, by taking the sum over all $n$ names and keeping the calculation conditional on good prefixes.

The mixed moments after (9) give the fixed-time Poisson statement directly. For $T/n\asymp h$, passage to any fixed centered standardized mixed moment costs a fixed power of $h$, absorbed by $E_h$. Independent Poisson variables of diverging means standardized in this way have independent Gaussian limits. This proves the last claim in A. At the full clock a further consequence, stated with any fixed sufficiently small loss $\varepsilon>0$ in the exponent, is the uniform bound
$$
 \sup_{z}\Pr(z\text{ missing}\mid\mathcal F_j)
 \le\exp\left[-\left(\frac{\delta}{2\log2}-\varepsilon\right)(\log h)^2\right].
$$
Use the upper test alone, $A_d\ge\mu^d/d!$ with $\mu=T/n$, and choose $c<\delta$ sufficiently close to $\delta$. Here one needs a sharper coefficient bound than $e^{1+\mu}$ in the preceding transfer. The finite sum is at most $e(d+1)(1+\mu)^d$. The resulting total cost is $\exp(O((\log h)^2))$ and (8) still absorbs it. The supremum is over conditional probabilities of single words. Summation over the full $2^h$ alphabet cannot be paid for by this bound.

## 5. From counts to the specific prime positions

We now prove B. Fix $s$ requested labels with repetitions allowed. Enumerate ordered distinct tuples of positions compatible with their exposed prefixes, giving each such tuple equal weight. Write $\mathbb E_*$ for this counting average. Its support is nonempty for large $h$ by (7). For a specific tuple, let $V_i$ be the fraction of the $M$ unused primes meeting the $s$ sign requests at slot $i$ and $q=2^{-s}$. By the one- and two-slot versions of (8),
$$
 \mathbb E_*V_i=q(1+O(E_h)),\qquad
 \mathbb E_*V_i^2=M^{-1}\mathbb E_*V_i+
 (1-M^{-1})q^2(1+O(E_h)).
$$
The second formula uses the same prescribed sign vector at two different slots. It holds because (8) allows arbitrary suffixes, so the second slot can copy the first. The first term accounts exactly for drawing the same unused prime twice in the square. In particular
$$
 \mathbb E_*|V_i/q-1|^2\ll 2^s/M+E_h.
$$

Let $R_*$ be the tuple's probability of satisfying all the remaining slots divided by $q^k$. Its mean is $F(R)/F(\varnothing)=1+O(E_h)$. At each step of the actual ordered draw at most $k$ acceptable primes have been used. Thus, by multiplication of conditional lower bounds,
$$
 R_*\ge\prod_{i\in R}\max(0,\min(1,V_i/q-k/(Mq))).
$$
For factors in $[0,1]$ a product has deficit at most the sum of deficits. Using $\mathbb E_*|R_*-1|=2\mathbb E_*(1-R_*)_++\mathbb E_*R_*-1$ gives
$$
 \mathbb E_*|R_*-1|
 \ll h\sqrt{2^s/M}+h^2 2^s/M+h\sqrt{E_h}.
 \tag{12}
$$
The signed mean here controls the positive tail without requiring a worst-case estimate on an individual tuple.

For the specified $m$ names, sum the absolute differences in probabilities of inclusion over all $s$-element sets of marked positions. A mark records both the index and its named label. Incompatible or conflicting assignments have probability zero in both laws. The sum is bounded by
$$
 C\frac{\mu^s}{s!}\big(h\sqrt{2^s/M}+h^22^s/M+h\sqrt{E_h}\big)
$$
by (12). The number of ordered compatible tuples at fixed label assignment is $(T)_s 2^{-js}F(\varnothing)$ and $q^k=2^{-ks}$. This accounts for all $m^s$ assignments and the factor $s!$.

To check the passage to exact configurations, take $r=\lfloor c\log_2 h\rfloor$. For a pattern with $u<r$ marks, use inclusion-exclusion on the additional marks through order $r-u-1$. The error is at most the sum of inclusion probabilities of its $r$-mark extensions. In the sum over all patterns each $s$-mark set is used at most $2^s$ times. The probability of at least $r$ marks is at most the expected number of $r$-subsets. For both laws this expectation is $O(\mu^r/r!)$ by (9) and the prefix count for the reference. Thus the TV error is bounded by a constant times
$$
 \frac h{\sqrt M}e^{2\sqrt2\mu}+\frac{h^2}M e^{4\mu}
 + h\sqrt{E_h}e^{2\mu}+(2e\mu/r)^r .
 \tag{13}
$$
Take $2e\gamma\log2<c<\delta$. Since $h/\sqrt M=h^{-\delta+o(1)}$ and $2\sqrt2/(2e\log2)<1$, all terms are $O(h^{-\kappa})$ for some $\kappa>0$. This proves B. For a single fixed word, stop at $T=\lfloor n\gamma\log h\rfloor$. The reference tail is at most $h^{-\gamma+o(1)}$, and the actual tail is within the TV error of it. This proves the geometric comparison on the whole index set.

## 6. The last row, the missing set and the last arrivals

### 6.1 A conditional transition for small lists

Assume (D). Let $K\to\infty$ with $\log K=o(\log h)$, and fix $x\in\mathbb R$. Index the $K$ words of a deterministic list, or select and index the list at the allowed initial preview in A. Write $T=\lfloor n(\log K+x)\rfloor$, $t=T/n$ and $\lambda=e^{-x}$. After the list is fixed, reveal a total of $h-b$ rows, leaving any deterministic $b\ge1$ rows at the end. Write $\mathcal H=\mathcal F_{h-b}$ and $q=2^b$. Let $\mathcal M\subseteq[K]$ be the missing indices and $\mathsf B_p$ the product law on subsets of $[K]$ including each index independently with probability $p=e^{-t}$. This reference has expected count $Kp\to\lambda$.

**Theorem C1.** The count obeys
$$
 d_{\mathrm{TV}}\big(\mathcal L(|\mathcal M|\mid\mathcal H),{\mathrm{Pois}}(\lambda)\big)
 \ \xrightarrow{\Pr}\ 0,
 \qquad 1\le b\le h-j .
 \tag{C1}
$$
This includes conditioning on the first $h-1$ rows. For the set of missing indices, if $t/q\to\theta\in[0,\infty]$, the exact limiting distance is
$$
 \boxed{\quad
 d_{\mathrm{TV}}\big(\mathcal L(\mathcal M\mid\mathcal H),\mathsf B_p\big)
 \ \xrightarrow{\Pr}\ 
 \sum_{v=1}^\infty e^{-\lambda}\frac{\lambda^v}{v!}
 \left[2\Phi\!\left(\frac{\sqrt{v\theta}}2\right)-1\right].
 \quad} \tag{C2}
$$
Here $\Phi$ is the standard normal CDF and $\Phi(+\infty)=1$. All these bounded distances converge also in mean to their stated constants. At one remaining row the distance is $1-\exp(-\lambda)$, the largest possible given agreement on the empty set. When $2^b/\log K\to\infty$ it vanishes. The change occurs at $b=\log_2\log K+O(1)$. It is a statement about lists with $\log K=o(\log h)$.

For example, at $x=0$ and one row left, the conditional probability of completing the list tends to $e^{-1}$. The full set of missing identities has limiting distance $1-e^{-1}$ from the independent reference, even though its size is asymptotically Poisson with mean one.

**Proof, step 1. Prefix moments beyond the initial preview.** First assume $2\le q\le 2t^2$. Below, all estimates on the randomness between the initial preview and $\mathcal H$ hold on the good initial prefixes of §3. They apply without an exceptional initial event if $j=0$. For a label $z$ let $y(z)$ be its projection on the first $h-b$ slots and $S_y$ the number of columns with that prefix. Put
$$
 w_z=(1-1/q)^{S_{y(z)}},\qquad W=\sum_{z\in\mathcal W} w_z.
$$
For distinct prefix labels and total degree $s\le c\log_2 h$, the conditional joint falling-factorial moments of the $S_y$ equal
$$
 (qt)^s(1+O(E_h+s^2/T)).
 \tag{C3}
$$
Indeed, in §§2–3 stop (4) at the first $h-b$ positions. The difference bounds and the low orders in (5)–(7) are identical, and the normalization is $2^{h-b}=n/q$. This also works for repeated requests within one prefix count.

With probability tending to one all requested $S_y$ are at most $Lqt$ for a fixed sufficiently large $L$. For example take order $\lceil 4t\rceil$ in (C3). The denominator at $S_y>Lqt$ is at least $((L-3)qt)^{\lceil 4t\rceil}$ eventually since $q\ge2$. A union bound over $K$ names suffices for $L=10$. This use of growing moments is legitimate since $t=o(\log h)$.

**Step 2. A reference with computable probabilities.** For a set $A$ of $m$ distinct list indices let $\nu_y$ count how many lie above $y$. For every fixed $m$ and every fixed $B_0>0$, uniformly on the preceding size event,
$$
 \Pr(A\subseteq\mathcal M\mid\mathcal H)
 =\prod_{y:\nu_y>0}(1-\nu_y/q)^{S_y}
       +O(K^{-B_0}),
 \tag{C4}
$$
where $0^0=1$. To prove it, count hits to $A$ and compare inclusion probabilities on $s$ distinct columns with the probabilities obtained by assigning a uniform independent suffix to each column. A specified choice of its compatible label at each of these columns requires one prescribed vector of $s$ signs in each of the $b$ remaining slots. At every draw, even after the preceding primes have been removed, (1) gives a relative error $h^{-\delta+o(1)}$ for $s\le R=\lceil B_1 t\rceil$, with any fixed $B_1$. Here $2^s=h^{o(1)}$, the removed fraction is $O(h/P)$ and $b=O(\log t)$. Multiplication of conditional bounds gives probability $q^{-s}(1+O(h^{-\delta+o(1)}))$ for the assignment. Summation over compatible assignments preserves the relative error, including zero probabilities.

The reference mean is $\sum \nu_y S_y/q\le mLt$. Its sum of inclusion probabilities at order $s$ is at most $(mLt)^s/s!$. Bonferroni through order $R-1$ in each law therefore costs at most
$$
 O\left(h^{-\delta+o(1)}e^{mLt}+(emLt/R)^R\right).
$$
Choose $B_1$ sufficiently large in terms of $m,L,B_0$. Both terms are $O(K^{-B_0})$ by $\log K=o(\log h)$. The product in (C4) is the exact reference avoidance probability. This calculation uses relative estimates only for requests on $O(\log K)$ columns.

**Step 3. Shared prefixes.** The following averages are over $\mathcal H$ given the initial preview. For one or two distinct prefix labels and any $0\le u_y\le 2/q$,
$$
 \mathbb E\left[\prod_y(1-u_y)^{S_y}\mid\mathcal F_j\right]
 =\exp(-qt\sum_y u_y)+O(K^{-B_0})
 \tag{C5}
$$
for arbitrary fixed $B_0$. To see this, expand the product by the finite Bonferroni inequalities for weights in $[0,1]$. At total order $s$ the expected unsigned coefficient is $(qt\sum_y u_y)^s/s!$ times $1+O(E_h+s^2/T)$ by (C3). The sum of the reference means is at most $4t$. Truncate at a sufficiently large multiple of $t$ as in step 2 and bound the exponential series remainder by the first omitted absolute term using Taylor's integral remainder. This proves (C5).

In particular, up to arbitrary inverse powers of $K$, the first and second moments of $w_z$ are $e^{-t}$ and $e^{-(2-1/q)t}$, and the product moment at distinct prefixes is $e^{-2t}$. At a single prefix there are at most $q$ requested suffixes. Thus
$$
 \mathbb E\left[\sum_y\left(\sum_{z:y(z)=y}w_z\right)^2\ \middle|\ \mathcal F_j\right]
 \ \ll\ Kq\,e^{-(2-1/q)t}+o(1)=o(1).
 \tag{C6}
$$
The last estimate is uniform since $q\le 2t^2$ and $2-1/q\ge3/2$. Consequently $W\to\lambda$ in probability by the first and second moments, and $\max_z w_z\to0$. The shared-prefix contribution has been counted with its multiplicity.

**Step 4. Total variation.** Let $\mathsf B_{\mathbf w}$ be the product law with probabilities $w_z$. For each fixed $m$ the sum over unordered $m$-sets of the absolute differences between their inclusion probabilities under the true conditional law and $\mathsf B_{\mathbf w}$ tends to zero in probability. For distinct prefixes this follows by (C4) with $B_0>m$. For a repeated prefix the reference term in (C4) is at most $\prod_{z\in A}w_z$ by $1-\nu/q\le(1-1/q)^\nu$. The sum of these products over collisions for $m\ge2$ is bounded by the random sum inside (C6) times $W^{m-2}/(m-2)!$. This tends to zero.

To pass to exact sets use the truncation in §5 at a fixed order $R_0$. Every error at order $s<R_0$ is used at most $2^s$ times. The two order-$R_0$ sums are bounded by $W^{R_0}/R_0!+o_{\Pr}(1)$ each, with multiplier at most $2^{R_0}+1$ accounting for the remainder and the large-set tail. First take $h\to\infty$ and then $R_0\to\infty$. This proves
$$
 d_{\mathrm{TV}}(\mathcal L(\mathcal M\mid\mathcal H),\mathsf B_{\mathbf w})
 \xrightarrow{\Pr}0 .
 \tag{C7}
$$
Under the product law the count has TV distance at most $\sum_z w_z^2$ from Poisson of mean $W$, by coupling each Bernoulli with a Poisson variable of the same mean. This gives (C1) in the indicated range.

**Step 5. The likelihood ratio at the transition.** For a uniformly selected label set of fixed cardinality $v$, consider
$$
 \log(w_z/p)=t+S_{y(z)}\log(1-1/q).
$$
The empirical law of $(S_{y(z)}-qt)/\sqrt{qt}$ over the $K$ labels tends weakly in probability to a standard normal. For each fixed moment, (C3) implies the corresponding centered moment limit and also the two-label product limit for distinct prefixes, since the transfer costs a fixed power of $qt=O(t^3)$. Moment determinacy gives one- and two-label convergence. At most a fraction $q/K$ of ordered label pairs share a prefix. Testing any bounded continuous function and taking its variance proves the empirical assertion. Thus any fixed number of uniformly drawn distinct labels have asymptotically independent standardized counts in this conditional empirical law. Sampling with replacement in that empirical statement would cost at most $\binom v2/K$.

If $t/q\to\theta<\infty$, then $q\to\infty$. Taylor expansion gives limiting log ratio $-\theta/2+\sqrt{\theta}\,Z$ for a standard normal $Z$. If $t/q\to\infty$, the deterministic term $t+qt\log(1-1/q)$ is at most $-t/(2q)$ and the standard deviation is $O(\sqrt{t/q})$. The log ratio thus goes to $-\infty$ in empirical probability. The latter argument includes $q=2$.

For $A$ distributed according to $\mathsf B_p$, the density of $\mathsf B_{\mathbf w}$ relative to $\mathsf B_p$ is
$$
 L(A)=\frac{\prod_z(1-w_z)}{(1-p)^K}
 \prod_{z\in A}\frac{w_z}{p}\frac{1-p}{1-w_z}.
$$
With probability tending to one the maximum weight is below $1/2$. The prefactor tends to one by (C6) and $W\to\lambda$, and the extra factors $(1-p)/(1-w_z)$ tend to one for any fixed $|A|$. The TV distance is $\mathbb E_{\mathsf B_p}(1-L)_+$. This **bounded** test retains the entire rare tail through normalization. Given $|A|=v\ge1$, the limit of that expectation is
$$
 \mathbb E(1-\exp(\sqrt{v\theta}\, Z-v\theta/2))_+
 =2\Phi(\sqrt{v\theta}/2)-1
$$
for finite $\theta$, by completing the square in the Gaussian integral. It is one for infinite $\theta$ and zero for $v=0$. Truncate the binomial count at a large fixed value and then let the cutoff grow. This proves (C2) using (C7).

For $q>2t^2$ first reveal enough additional rows to leave $b'=\lceil\log_2(t^2)\rceil$. At that finer resolution $t/2^{b'}\to0$ and the whole conditional law is close to $\mathsf B_p$ in mean TV. Conditional expectation and convexity give the same conclusion for the coarser observation, completing the proof. In particular, without any extra observation after the initial preview the law of the missing index set is close to $\mathsf B_p$. The same unconditioned comparison holds for independent uniform columns by the exact inclusion probabilities $(1-m/n)^T$ and step 4. Thus the product reference in (C2) may equally be replaced by either unconditioned law.

**Boundary of the argument.** For $K=2^h$ even the $m=1$ proof of (C4) would use $R$ of order $h$, whereas (1) has useful relative precision only below a constant times $\log h$. This leaves the last-row problem open for the full alphabet.

### 6.2 Relative probabilities of the final ordered labels

This section uses (D). It gives the link to the December 19 input in §7. Use the same preview as in A, and write $T_z$ for the index of the first column with label $z$. Each index is finite by the Chinese remainder theorem and Dirichlet's theorem in a reduced progression. Ties are impossible for distinct words. Let $Z_*$ be the last word of the list to occur and $G=T_{\mathcal W}/n-\log K$.

**Last-label law.** In the range of (A1), for each fixed $x$,
$$
 \mathbb E\sup_{\mathcal B\subseteq\mathcal W}
 \left|\Pr(Z_*\in\mathcal B,\ G\le x\mid\mathcal F_j)
 -\frac{|\mathcal B|}K\exp(-e^{-x})\right|\ \longrightarrow0 .
 \tag{14}
$$
The supremum is computed for each realized preview. The corresponding statement with $G\le x$ suppressed and multiplier one also holds. This is a result about the identity of the last word of a specified small list. At the full-alphabet clock the identity of a missed word is a different conditional problem.

**Several clocks.** Fix a finite grid $x_1<\cdots<x_b$. Use the initial block through $\lfloor n(\log K+x_1)\rfloor$ and the $b-1$ consecutive intervals between successive endpoints. Their lengths $L_i$ are at least a constant times $n$ for large $h$. None of these operations changes the order of the columns.

For $s\le c\log_2 h$, assign each requested position both a word and a block. If $s_i$ requests use block $i$, replace $(T)_s$ in (4) by $\prod_i(L_i)_{s_i}$ and sum only over compatible block indices. Then (8) holds with this normalization. Here are the details needed for uniformity. Subtract the endpoint estimates of §1 to obtain the first arithmetic bound for each block, losing at most $O(1+\log K)=n^{o(1)}$ in the relative error. The second arithmetic bound is identical. Apply §3 separately to each block and intersect the finitely many events. The request counts on a good projection multiply across blocks because their positions are disjoint. The bound on a bad projection by $2^{sD_0} F(\varnothing)$ still holds. The proof of (3)–(6) applies to each ordered tuple with no dependence on its allowed blocks.

For $m$ distinct words $z_u$ and grid values $t_u$, the event that all $T_{z_u}>n(\log K+t_u)$ is the zero event for a single count. In block $i$ count hits to any of the $m_i$ words whose required interval includes that block. Its factorial moment of order $s$ is
$$
 \left(\frac{\sum_i m_i L_i}{n}\right)^s
 \left(1+O(E_h+s^2/\min_i L_i)\right).
$$
Indeed, assigning each of the $s$ slots to a block and one of its $m_i$ words gives the multinomial identity, with only the falling-to-ordinary power error in each block. Apply (10)–(11) with mean $m\log K+\sum_u t_u+O(m/n)$ to obtain
$$
 \Pr(T_{z_u}/n-\log K>t_u\ \text{for all }u\mid\mathcal F_j)
 =K^{-m}e^{-\sum_u t_u}(1+o(1)).
 \tag{15}
$$
This holds uniformly on good prefixes for each fixed grid and order $m$. The whole grid can use the same event for all fixed orders since the event in (7) only concerns block counts.

Write $Z_1,\ldots,Z_r$ for the final $r$ labels, in reverse order of first appearance, with $Z_1=Z_*$. Let $X_i=T_{Z_i}/n-\log K$. Let $\xi_i$ be independent exponential variables of mean one and $G_i=-\log(\xi_1+\cdots+\xi_i)$.

**Theorem C2.** Under the hypotheses of (14), for each fixed $r$ and each bounded continuous test function $f$ on $\mathbb R^r$,
$$
 \mathbb E\max_{\mathbf z\in\mathcal W^r_{\ne}}
 \left|(K)_r\,\mathbb E\left[
 \mathbf1_{\{(Z_1,\ldots,Z_r)=\mathbf z\}}f(X_1,\ldots,X_r)
 \mid\mathcal F_j\right]-\mathbb E f(G_1,\ldots,G_r)\right|\to0 .
 \tag{C8}
$$
This includes rectangle indicators with limiting boundary measure zero. In particular every specified order of the final $r$ labels has probability $(1+o(1))/(K)_r$ with uniform relative precision on typical initial previews. For a deterministic list one may even condition on the prescribed order without changing the law of that preview by more than $o(1)$ in TV. Indeed the conditional likelihood ratio follows from (C8) with $f=1$. This assertion concerns the earlier preview in A. The last-row observation in C1 reveals much more.

**Proof.** In (15) the $o(1)$ can be taken to be $O(h^{-\epsilon})$ for each bounded number of requests. The same holds for any two cutoffs $-v-1,-v$ with integers $0\le v\le\lfloor(\log K)/2\rfloor$. The two block lengths are now at least a constant times $n$ and the mean is $O(\log K)=o(\log h)$. The proof of (11) gives the asserted power saving uniformly. Intersect the good events for these $O(1+\log K)$ grids and any fixed grids used below. Their exceptional probability is bounded by an inverse power of $n$, hence negligible even after multiplication by $K^r$.

On a compact time interval, fix ordered disjoint bins $I_i=(a_i,b_i]$, with $a_i\ge b_{i+1}$. Require $T_{z_i}/n-\log K\in I_i$. For these to be the last $r$ labels it suffices that all remaining labels be at most $a_r$ in rescaled time. It is necessary that they be at most $b_r$. For either cutoff $u$, exclude other labels above $u$ by Bonferroni. At any fixed order $l$ the unsigned contribution, multiplied by $K^r$, tends uniformly to
$$
 \prod_i(e^{-a_i}-e^{-b_i})\cdot\frac{e^{-lu}}{l!}.
$$
This follows by taking differences in (15) for the $r$ specified labels and summing over $\binom{K-r}{l}$ choices of the other labels. Letting both parity truncations increase gives the multiplier $\exp(-e^{-u})$ times the bin product. Shrinking the mesh sandwiches the measure between Riemann sums for the density
$$
 \mathbf1_{x_1>\cdots>x_r}\exp(-e^{-x_r})\exp\left(-\sum_i x_i\right).
$$
The contribution from two specified labels in the same bin, with all specified times in a fixed compact interval, is $o(1)$ after multiplying by $K^r$ and taking the mesh to zero. This follows from (15) for the specified labels alone, since the sum of squared bin intensities tends to zero. The change of variables $u_i=e^{-x_i}$ identifies the density with that of $(G_i)$.

**Tightness at relative precision.** Put $V=\lfloor(\log K)/2\rfloor$ and take $A$ a large positive integer. On the specified ordering event with $X_r\in(-v-1,-v]$ for $A\le v<V$, the $r$ designated words are absent at $-v-1$ and all $K-r$ others have appeared by $-v$. The former event has probability $O(K^{-r}e^{rv})$. Conditional on it and the preview, the missing count $D_v$ among the other labels at $-v$ satisfies for each fixed $l$
$$
 \mathbb E(D_v)_l=(K-r)_l(e^v/K)^l(1+O(h^{-\epsilon})).
$$
Use the two-clock version of (15) divided by the probability of the conditioning event. For any fixed integer $L>2r$ compare the centered moment of degree $2L$ with that of a binomial variable of mean $\mu_v=(K-r)e^v/K$. Each transferred term costs $O_L(h^{-\epsilon}(1+\mu_v)^{2L})$ using the finitely many falling factorial coefficients. The centered binomial moment is $O_L((1+\mu_v)^L)$ by expanding independent centered indicators, since each surviving index occurs at least twice and contributes at most a constant times its success probability. Hence
$$
 \Pr(D_v=0\mid\text{designated words absent at }-v-1,\mathcal F_j)
 \ll_L e^{-Lv}+h^{-\epsilon}.
$$
The total contribution multiplied by $K^r$ is $O_L(e^{-(L-r)A})+o(1)$ since any fixed power of $K$ is $h^{o(1)}$. If $X_r\le -V$, all other labels have appeared by $-V$. The same centered moment estimate without conditioning on the designated absences bounds that probability by $O_L(K^{-L/2}+h^{-\epsilon})=o(K^{-r})$.

Finally if $X_r>-A$ and $X_1>B$, all designated labels are absent at $-A$ and one is absent at $B$. By (15) the probability multiplied by $K^r$ is at most $O_r(e^{(r-1)A-B})$ for fixed $A,B$. Increase $B$ and then $A$. This proves tightness uniformly over the prescribed tuples, at the relative scale in (C8). Since $(K)_r/K^r\to1$, the compact calculation completes the proof. Summing the $r=1$ estimate over an arbitrary preview-dependent class proves (14).

### 6.3 Further consequences

**Rare conditioning.** Let $\mathcal V$ be the event of no hit to $m$ distinct prescribed words through $T$, where $\limsup mT/(n\log h)<\delta/(2\log 2)$ and $T/n$ is in the range of B. The words may be preview-dependent. Then
$$
 d_{\mathrm{TV}}(\mathcal L(\mathcal F_j\mid\mathcal V),\mathcal L(\mathcal F_j))
 =O(h^{-\epsilon_2})
 \tag{16}
$$
for some $\epsilon_2>0$. We use $\mathcal F_j$ here to denote the revealed row tuple. In fact (11) has uniform relative error $O(h^{-\epsilon_1})$ off a set of probability $O(n^{-\beta/2})$. That set contributes at most $O(n^{-\beta/2}e^{mT/n})$ to the relative mean error. Integrate the absolute difference of the likelihood ratio $\Pr(\mathcal V\mid\mathcal F_j)/\Pr(\mathcal V)$ from one and divide by two. This proves (16). With deterministic targets the same conclusion applies to any fixed choice of $j$ row positions by exchangeability of the rows, transporting the target coordinates with them.

**Typical polynomial lists.** There is a distinction between arbitrary lists and typical ones, already present in Prism_Power. For $K=h^{\gamma+o(1)}$, $\gamma<\delta/(4\log2)$, pick a pool of $L$ labels by any prefix rule with $L/K\to\infty$ uniformly. For most $K$-subsets of that pool, the conditional completion CDF at the clock of (A1) tends to the same Gumbel CDF. Here “most” means convergence in probability over the preview and an independent uniform choice of the sublist after that preview.

To prove this, fix a good prefix. By (11) for $m=1,2$ the number $V$ of missing pool labels satisfies $KV/L\to e^{-x}$ in probability. For two independent suffix histories, the intersection of the two missing sets has expected size $O(L/K^2)$ by the uniform one-label estimate. Their union therefore has size $V'$ with $K V'/L\to2e^{-x}$. A uniform sublist avoids a fixed $v$-set with probability $(L-v)_K/(L)_K$, which tends to $e^{-t}$ if $Kv/L\to t<\infty$ and $K/L\to0$, by taking logs of the product. Apply this bounded function to $V$ and $V'$ to compute the first and second moments of the conditional completion CDF over the sublist. Its variance tends to zero. This argument also permits the pool to lie in a single, adaptively selected prefix class with $2^k$ possible suffixes.

## 7. A December 19 application at the prime that completes the list

**Theorem D. Elliptic trace of the completing prime, assuming (D) and (E).** Use a deterministic list as in (A1), and write $\ell_*=\ell_{T_{\mathcal W}}$. For each positive integer $u$ let
$$
 E_u:\quad y^2=x(x+u)(x+4u),\qquad a_p(E_u)=p+1-\#E_u(\mathbb F_p)
$$
at good primes. Take $d$ to be any deterministic squarefree product of column primes, including the empty product, satisfying
$$
 \sqrt{h/Y}\,(\log Y)^2\log(2Yd)=o(1).
 \tag{17}
$$
There is **no size restriction on the random prime** $\ell_*$ in what follows. Then
$$
 \boxed{\quad \left(\frac{T_{\mathcal W}}{n}-\log K,\ 
 \frac1{\sqrt h}\sum_{i=1}^h\frac{a_{p_i}(E_{d\ell_*})}{\sqrt{p_i}}\right)
 \ \Rightarrow\ (\mathcal G,\mathcal N) .\quad}
 \tag{18}
$$
Here $\mathcal G$ has CDF $\exp(-e^{-x})$, $\mathcal N$ is standard normal, and the limits are independent. In particular $d=1$ works throughout $0<a<1/2$. For a fixed number of factors among the first $O(nh)$ columns, (17) holds for $a<1/3$. For $O(h)$ such factors it holds for $a<1/5$. These are sufficient ranges. The choice of $d$ can vary with $Y$.

**Why the prime in (18) can depend on the entire panel.** Substitution $x=uX$ in the quadratic character sum gives $a_p(E_u)=(u/p)a_p(E_1)$ for $p\nmid 6u$. The discriminant of the displayed equation is $2304u^6$. The row primes are good once $Y>3$, and consequently
$$
 \frac{a_{p_i}(E_{d\ell_*})}{\sqrt{p_i}}
 =Z_{*,i}\,\lambda_{p_i,d},\qquad
 \lambda_{p,d}=\frac{a_p(E_d)}{\sqrt p}.
 \tag{19}
$$
This holds even if $\ell_*\mid d$. The elliptic estimate will be applied to the deterministic curve $E_d$ over the row dyad. There is no assumption of independence between $\ell_*$ and the panel.

**Uniform centering.** The estimates used below are
$$
 |\lambda_{p,d}|\le2,\qquad
 \left|\frac1P\sum_{Y<p\le2Y}\lambda_{p,d}\right|
 \ll \frac{(\log Y)^2\log(2Yd)}{\sqrt Y},\qquad
 \frac1P\sum_{Y<p\le2Y}\lambda_{p,d}^2\longrightarrow1 .
 \tag{20}
$$
The first follows from Hasse. For the third, squares of the traces equal those of the fixed curve $E_1$, which has nonintegral $j$-invariant $16\cdot13^3/9$ and hence no complex multiplication. The fixed-curve Sato–Tate theorem gives the second moment 1 for the normalization $a_p/\sqrt p$, also on a dyad by subtraction. This use of Sato–Tate is qualitative. No uniform error in that theorem is needed.

For the middle bound we include the conductor dependence. Let $N$ be the conductor of $E_d$. The conductor divides the minimal discriminant in absolute value, so $N\le2304 d^6$. Use the classical modularity, functional equation and order-one continuation of the completed elliptic $L$-function. Normalize $L(s)=L(E_d,s+1/2)$ so the center is $1/2$ and the gamma factor is $\Gamma(s+1/2)$ times an exponential factor of logarithmic derivative $\frac12\log N-\log(2\pi)$. By (E) all completed zeros are $\rho=1/2+i\gamma$. Pair the zeros about the center in the order-one Hadamard product. The functional equation removes the linear exponential factor in that centered product, with any central zero kept separately. At $2+it$, the real logarithmic derivative of the completed function is the sum of $(3/2)/((3/2)^2+(t-\gamma)^2)$ with multiplicity. Stirling's bound and absolute convergence of the Euler logarithmic derivative give
$$
 \sum_\gamma(1+(t-\gamma)^2)^{-1}\ll\log(N(|t|+3)).
$$
Subtract the logarithmic derivatives at $\sigma+it$ and $2+it$. Each zero contributes a difference bounded by a constant times $\log Y/(1+(t-\gamma)^2)$ for $1/2+1/\log Y\le\sigma\le2$. Thus
$$
 |L'/L(\sigma+it)|\ll \log Y\,\log(N(|t|+3)).
$$

The coefficients of $-L'/L$ have absolute value at most twice the von Mangoldt function, and are $\lambda_{p,d}\log p$ at good primes. At half-integers $X\asymp Y$, use truncated Perron at $1+1/\log Y$ to height $Y^2$. The error is $O(Y(\log Y)^2/Y^2)$, by the harmonic sum in the distance from $X$ for $X/2\le n\le3X/2$ and absolute convergence outside. Shift to $1/2+1/\log Y$ without poles. The vertical integral costs $O(\sqrt Y(\log Y)^2\log(2Yd))$ by integrating $1/|s|$ up to height $Y^2$, and the horizontal contributions are smaller. Subtract two such sums within the dyad, discarding prime powers at cost $O(\sqrt Y(\log Y)^2)$. There are no bad primes in the dyad. Partial summation removes $\log p$ and division by $P\sim Y/\log Y$ proves (20).

**The random winner.** Fix an auxiliary preview as in A, even though the targets here are deterministic. For every $z$ in the list put
$$
 B_z=\frac1{\sqrt h}\sum_{i=1}^{j} z_i\lambda_{p_i,d},
 \qquad D_z=\frac1{\sqrt h}\sum_{i=j+1}^{h} z_i\lambda_{p_i,d}.
$$
For each deterministic $z$, $B_z$ tends to a standard normal, uniformly in its signs. Indeed the mean has absolute value at most $\sqrt h$ times the absolute pool mean, which is $o(1)$ by (17)–(20). With independent sampling the variance tends to one since $j/h\to1$, and the centered summands are bounded by $4/\sqrt h$. The elementary triangular array CLT applies. The total variation cost for returning to distinct sampling is at most $\binom h2/P=o(1)$ for the **whole row sample**. This coupling is used only for probabilities on the ordinary scale. The proof of (18) never divides this error by a rare probability. Section 7.1 separately budgets that cost for a stronger conditional result.

For each fixed $\varepsilon>0$, bounded independent summands and the union bound give
$$
 \Pr\bigl(\max_{z\in\mathcal W}|D_z|>\varepsilon\bigr)
 \le 2K\exp(-c\varepsilon^2 h/k)+\binom h2/P=o(1)
$$
for large $h$, since the uniform absolute mean is $o(1)$, $h/k\asymp\log h$ and $\log K=o(\log h)$. The coupling cost is paid once. Apply (14) to the preview-measurable class $\mathcal B=\{z:B_z\le t\}$. This gives
$$
 \Pr(G\le x,\ B_{Z_*}\le t)=
 e^{-e^{-x}}\frac1K\sum_{z\in\mathcal W}\Pr(B_z\le t)+o(1)
 \ \longrightarrow\ e^{-e^{-x}}\Phi(t).
$$
Equations (19) and the uniform suffix bound finish the proof. If one centers each $\lambda_{p,d}$ by its exact pool mean before multiplying by the sign, the probabilistic argument requires only (D) and the first and third assertions of (20). The role of (E) is to control the uncentered statistic uniformly in the stated twists.

### 7.1 When do the last primes have independent elliptic traces?

The final $r$ labels have a simple universal order law. The traces at their first hitting primes retain information about the geometry of the original list. Continue to use deterministic lists in (A1), (17), and the reverse order of §6.2. Define
$$
 M_i=\frac1{\sqrt h}\sum_{l=1}^h\lambda_{p_l,d\ell_{T_{Z_i}}},
 \qquad
 \Sigma(\mathbf z)_{ij}=\frac1h\sum_{l=1}^h z_{i,l}z_{j,l}.
$$
For each fixed $r$, $u\in\mathbb R^r$ and bounded continuous test function $f$, uniformly in the prescribed distinct tuple $\mathbf z$, we have
$$
 \mathbb E\left[f(\mathbf X)e^{i u\cdot\mathbf M}
       \mid (Z_1,\ldots,Z_r)=\mathbf z\right]
 =\mathbb E f(\mathbf G)\,
   \exp(-u^\top\Sigma(\mathbf z)u/2)+o(1).
 \tag{D1}
$$
This formulation allows a varying or singular covariance matrix. Thus the unconditional mark law is approximated in characteristic functions by a Gaussian mixture with the matrix of a uniform ordered tuple. For every fixed $r\ge2$ the trace vector tends to independent standard normals **if and only if**
$$
 \frac1{K(K-1)}\sum_{z\ne z'\in\mathcal W}
 \left(\frac{z\cdot z'}h\right)^2\longrightarrow0 .
 \tag{D2}
$$
Here and below tuples are drawn without replacement.

**Proof.** By (19), on the conditioning event the $i$th mark is $B_{z_i}+D_{z_i}$. The suffix bound for a single deterministic tuple is $O_r(\exp(-c\varepsilon^2 h/k)+h^2/P)$ for any fixed $\varepsilon>0$. This time we divide by the order probability. By (C8) the loss is at most $O(K^r)=h^{o(1)}$, while the preceding bound decays as a fixed power of $h$. Thus the suffix is still negligible. Multiply the conditional expectation in (C8) by the unit-modulus preview factor $\exp(i\sum_i u_i B_{z_i})$ and integrate. The absolute error is $o(1)$ after the normalization by $(K)_r$. In the independent sampling comparison for the preview the coefficients on row $l$ are $h^{-1/2}\sum_i u_i z_{i,l}$. The total mean is $o(1)$ by (17), and the variance is $u^\top\Sigma(\mathbf z)u+o(1)$ by (20) and $k/h\to0$. The sum of the third absolute centered moments is $O_{r,u}(h^{-1/2})$. Expanding the independent characteristic functions and using the single coupling error $O(h^2/P)$ now proves (D1), including zero limiting variance.

If (D2) holds, every off-diagonal entry for a uniform fixed tuple tends to zero in probability, so (D1) gives independence in the limit. Conversely, use the first two coordinates at frequencies $(1,1)$ and $(1,-1)$ with $f=1$. If both converge to the independent-normal values then the average of $\cosh((z\cdot z')/h)$ over distinct pairs tends to one. The inequality $\cosh t\ge 1+t^2/2$ proves necessity.

For an example, take $K=\lceil\log h\rceil$ different words with exactly one minus sign each. All pair overlaps equal $1-4/h$, so the last two marks converge to the **same** normal variable. Their centered first-hit times still have the universal law in §6.2. Alternatively take $K$ distinct rows of a Sylvester Hadamard matrix of order $2^{\lceil\log_2K\rceil}$, repeated horizontally and truncated at $h$ coordinates. Every overlap in absolute value is at most $2K/h$. In that case the last marks are asymptotically independent. The independent or correlated behavior refers to elliptic marks, while the two lists obey the same completion law.

### 7.2 A modular check and its scope
 On $E_1$, doubling $(2,6)$ gives $(0,0)$ and $(-1,0)$ is an independent point of order two. Hence $8$ divides the group order at every good odd prime. For any column $\ell$ we have $a_\ell(E_1)\equiv2\bmod8$. Reciprocity and the twist identity give
$$
 \#E_p(\mathbb F_\ell)\equiv
 \begin{cases}0\pmod8 & (\ell/p)=1,\\4\pmod8 & (\ell/p)=-1.\end{cases}
$$
In the earlier base-1633 problem this also translates the strict Euler half-exponent hit $1633^{(q-1)/2}\equiv-1\pmod q$ at **primes** $q\equiv1\bmod8$, $q\nmid1633$, into $\#E_{1633}(\mathbb F_q)\equiv4\bmod8$. This preserves the previously recorded failures. It does not certify composite inputs as primes.

The direction of (19) matters. The row dyad has no progression restriction. Directly imposing the column class $17\bmod32$ on a trace sum introduces nonquadratic twists, which are outside the statement (E) used here. Moreover a bound for one trace average does not bound the probability of simultaneous absences. Equation (18) concerns a statistic of the completing prime within the list range already proved in A.

## 8. Which earlier prime-search restrictions can be relaxed?

The three improvements here use (D) alone. The extra December 19 statements about rank and Tate–Shafarevich groups are not needed. In a reduced progression modulo $Q$ the classical GRH estimate is
$$
 \psi(X;Q,b)=X/\varphi(Q)+O(\sqrt X\log^2(2XQ)).
 \tag{21}
$$
In this section $X\asymp2^L$ and $Q\le X$. Subtract at both endpoints of any interval of length $H$ within that dyadic scale. Removing prime powers costs $O(\sqrt X\log^2 X)$ by a trivial count. Thus
$$
 H/\varphi(Q)\gg \sqrt X\,L^2\,f(L),\qquad f(L)\to\infty
 \tag{22}
$$
suffices for a relative prime-count asymptotic $H/(\varphi(Q)L\log 2)$. This uses the fact that $\log p=L\log2+O(1)$ on the interval.

**Theorem E. Half-length free block.** For any fixed $C'>0$ take at most $L^{C'}$ odd $L$-bit templates $A$ with all set bits other than the units bit in a common top band of width $o(L)$. Let $y\to\infty$, $y=o(L)$, and require each template to be coprime to every prime through $y$. For $1/3<\alpha<1/2$ fix
$$
 b=\lceil\alpha L\rceil,\quad Q=2^b\prod_{3\le p\le y}p,\quad
 R=\lceil 2^{L/2} L^3\rceil .
$$
Use shifts $Qt$ with $0\le t<R$. Every shift preserves every residue through $y$. Since $\log_2(QR)=b+L/2+o(L)$, no template bit is disturbed and no carry enters the top band. A single set of
$$
 O_{C'}(L\log L/\log y)
$$
shifts suffices to give every template at least one prime completion and at least one composite completion.

Indeed, the progression in $(A-1,A-1+QR]$ has exactly $R$ candidates. Its main term in (21) is at least $R$, so (22) holds with a factor of order at least $L$. Uniformly for each template the fraction of successful shifts is
$$
 (1+o(1))\frac{Q}{\varphi(Q)L\log2}\asymp\frac{\log y}L
$$
by Mertens' product theorem. It also tends to zero. Draw the stated number of independent uniform shifts with a sufficiently large constant. The probabilities of missing all primes or all composites, summed over the templates, tend to zero by the exponential bound for a geometric tail. Removing repetitions gives the set claimed.

Prism_Fixed_Base §3 previously allowed a free block of width $\tau L+o(L)$ with $\tau>17/30$ and potentially one omitted prime for general $y=o(L)$. The new width is $L/2+o(L)$ with the precise logarithmic slack shown above, with no omission. At 4,096 bits the difference of the leading terms would be about 273 bits. This is a scale comparison only. The slack, the primorial, and error constants preclude claiming that finite saving from the asymptotic theorem. The shift may be nonzero and the completed prime may have many set bits.

**Corollary F. Tags and isolated-prime prefixes.** The following comparison keeps the CRT constructions, eligibility restrictions, certificate tests and auxiliary witnesses of Prism_Constructive_Search, Propositions A and B, as premises. It replaces only their prime-supply argument.

* In Proposition A the translation interval after a tag of at most $\beta L$ bits has length at least $2^{(5/6-\beta)L+O(1)}$. Its progression has modulus $2^{\alpha L+o(L)}$ for a fixed $\alpha>1/4$. Thus (22) holds once $\alpha+\beta<1/3$. Taking $\alpha$ sufficiently close to $1/4$ permits every fixed $\beta<1/12$, compared to the earlier $\beta<1/60$. The tag specifies a subinterval of the shift. It need not occur as a substring of the prime.
* For Proposition B, the admissible prefix leaves an interval of length at least $2^{(1-\gamma)L+o(L)}$ after trimming. The progression modulus is $2^{L/3+o(L)}$. Condition (22) now holds for every fixed $\gamma<1/6$, compared to $\gamma<1/10$ in the earlier proof. The neighbor witnesses are preserved by the same congruences.

In both cases $H/Q$ grows exponentially, the proportion of primes among progression candidates is at least a constant times $1/L$, and the result holds for every such reduced progression. The changes above only describe sufficient strict inequalities. They give no finite threshold or proof of optimality.

## 9. Remaining quantitative target

For $a=1/3$ the bound (11) has a particularly simple interpretation. For every fixed $\gamma<1/(4\log 2)\simeq0.36067$ it detects a prescribed joint avoidance probability as small as $h^{-\gamma}$ with vanishing relative error. At the full clock a single-word avoidance on the independent model has probability about $2^{-h}e^{-x}$. The normalized factorial data (8) extend to $c\log_2h$ positions for fixed $c<\delta$. The endpoint calculation would need a degree on the order of $h$ at this clock, with correspondingly stronger control of the transfer error.

For the full alphabet, the earlier sufficient comparison with signed fraction $1/49$ still needs a population proof for the shared-prefix contribution. The swap contribution from disjoint labels also requires control. The critical estimate at (77) in revision 3 has not been established here. Equation (14) proves asymptotic uniformity of the winner in a regime where only a small list is tracked. Equation (16) controls the likelihood ratio of the actual prefix in that same range of avoidance probabilities. Neither statement extrapolates to $K=2^h$.

In the sparse-prime work, forcing the translation to vanish remains a separate requirement. The rank and finiteness statements in family 386 do not themselves give an effective bound on the search for a suitable complex-multiplication certificate. The adjacent-pairs and limited-independence calculations motivated the endpoint test, with no change asserted to their standalone theorems.

## Sources and status

* [OpenAI math history, 12 and 19 December](https://github.com/openai/math/blob/main/history.md#december-19-2026), [family 384 scope](https://github.com/openai/math/blob/main/lean/docs/384.md), [family 386 scope](https://github.com/openai/math/blob/main/lean/docs/386.md), and the [MIT verification log for the earlier input](https://math.mit.edu/~drew/grh/). Family 386 distinguishes the elliptic statement from the higher symmetric-power claims of its paper. This addendum is a mathematical deduction with explicit inputs. The addendum itself has no formal verification.
* Grenié and Molteni, [prime ideal estimates, Corollary 1.4](https://arxiv.org/pdf/1312.4463#page=3), for §1. Montgomery and Vaughan, [conditional estimates, Corollary 13.8](https://personal.science.psu.edu/rcv4/personal/Publications/MNTI/17.0_pp_419_451_Conditional_estimates.pdf#page=8), for (21).
* Barnet-Lamb, Gee and Geraghty, [The Sato–Tate conjecture for Hilbert modular forms](https://arxiv.org/abs/0912.1054), used for the fixed curve in §7. Other classical elliptic inputs there are Hasse's bound, the conductor–discriminant inequality, integrality of CM invariants and modularity over the rationals.
* The comparisons are to the author's December drafts Prism_Millennium_Program, especially Theorems 10–14, Prism_Power, Prism_Original, Prism_First_Primes, Prism_Fixed_Base §3, and Prism_Constructive_Search §§1–3. The earlier conditional all-minus result is preserved. The original unconditional results retain their original scope. No priority claim is made.

## 10. Exact finite audit and replay

The first audit fixes the first $h-2$ smallest row primes for $Y=h^3$, takes the first $n$ columns and chooses a largest prefix fiber after seeing it. It compares mixed counts for suffixes 00, 00 and 01 from exhaustive ordered row pairs with the centered coefficient formula. A separate repeated-request count checks removal of the diagonal. There are 159,356 ordered suffix pairs across four fixed prefixes. The two-row choice deliberately tests the algebra outside the asymptotic preview theorem.

The second audit uses the first $h$ row primes and six deterministic targets encoded by 0, $2^h-1$, 1, 2, 4 and 8, with the first row as the low bit. It finds the actual last prime and checks (19) by direct point counts for three choices of $d$, giving 132 integer equalities. A further check takes eight specified words with shared prefixes, $T=\lfloor n\log8\rfloor$ and the smallest $h-b$ rows, then exhausts the remaining $b=1,2$ ordered draws. The script constructs all 256 missing-set probabilities, compares the independent suffix reference in (C4) with the product law in (C7), and verifies the bounded likelihood-ratio identity exactly against a constant Bernoulli parameter $1/8$. The program uses a rational series bound to certify each floor. The last audit verifies both Charlier expectations for 65 rational parameter pairs. These exact checks of identities leave convergence rates and both external analytic inputs untested.

The last-set distances fluctuate substantially at these sizes. For example, with $h=10$ and one row left the TV distance between the independent suffix law and the product law with weights $w_z$ is $272952257/536870912\approx0.5084$. The corresponding $h=14$ value is $509261/8388608\approx0.0607$. Neither is a bound on the asymptotic error. The list is fixed at eight in this audit, while C1 assumes that $K$ diverges.

Run the Python block below as a standalone file using Python 3.10 or later, without optimization. Expected output follows.

```text
h 8 prefix_size 8 pairs 4692 triple_incidences 27610 equal_pair_incidences 9190
h 8 terminal_index 591 prime 101873 last_label 8 trace_identities 24
h 8 rows_left 1 draws 68 masks 256 TV_actual_suffix 4131495/71303168 TV_suffix_product 1533250023503/140737488355328
h 8 rows_left 2 draws 4692 masks 256 TV_actual_suffix 274209503224339/6878544743366656 TV_suffix_product 20420964070971784952315844546497651612312752628632552575/784637716923335095479473677900958302012794430558004314112
h 10 prefix_size 10 pairs 16002 triple_incidences 177324 equal_pair_incidences 44464
h 10 terminal_index 1710 prime 323249 last_label 1 trace_identities 30
h 10 rows_left 1 draws 126 masks 256 TV_actual_suffix 11101/129024 TV_suffix_product 272952257/536870912
h 10 rows_left 2 draws 16002 masks 256 TV_actual_suffix 74064408743/1073876041728 TV_suffix_product 19656544425946338074477352974838351/166153499473114484112975882535043072
h 12 prefix_size 10 pairs 41006 triple_incidences 493420 equal_pair_incidences 124138
h 12 terminal_index 6627 prime 1401809 last_label 0 trace_identities 36
h 12 rows_left 1 draws 202 masks 256 TV_actual_suffix 297107/3309568 TV_suffix_product 17432113411/137438953472
h 12 rows_left 2 draws 41006 masks 256 TV_actual_suffix 22502463049749/704477715759104 TV_suffix_product 39427870535556401393178258762421877261399823/713623846352979940529142984724747568191373312
h 14 prefix_size 14 pairs 97656 triple_incidences 3658624 equal_pair_incidences 609090
h 14 terminal_index 23732 prime 5504017 last_label 0 trace_identities 42
h 14 rows_left 1 draws 312 masks 256 TV_actual_suffix 11827/106496 TV_suffix_product 509261/8388608
h 14 rows_left 2 draws 97656 masks 256 TV_actual_suffix 1169951707/17066622976 TV_suffix_product 87061578041603443901917535017119/649037107316853453566312041152512
Poisson polynomial identity pairs 65
```

**Python replay**

The embedded source has SHA-256 `504063aa24cd0a6056ca81a88206b500f641569cc251e48c0db01688103ea45e` with LF line endings and its final newline.

```python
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
```
