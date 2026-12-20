# Prism | Conditioning at polynomial list sizes and signed pair stability

**Proof addendum · 20 December 2026**

## 1. Results and quantifiers

**[PROVED]** The last-row product approximation (C7) can fail even when both (C1) and (C2) hold. In fact, subject to input (D), it fails for every list in a positive interval of polynomial exponents at one remaining row. For most lists in the smaller proved range, (C7) holds exactly when the number of rows left tends to infinity. The issue at bounded depth is the number of possible missing sets of a fixed cardinality. A count coupling need not preserve those sets.

**[PROVED]** The following conventions apply to all statements. Rows are an ordered sample of $h=Y^{a+o(1)}$ distinct primes from the $P$ primes in $(Y,2Y]$, $0<a<1/2$. Columns are the increasing primes $17\bmod 32$ outside that interval. Their words are the $h$ Legendre symbols. Write
$$
 n=2^h,\quad \delta=\frac1{2a}-1,\quad K=h^{\gamma+o(1)},\quad
 T=\lfloor n(\log K+x)\rfloor,\quad t=T/n,\quad p=e^{-t},\quad
 \lambda=e^{-x}.
$$
Here $x$ is fixed, $\gamma>0$ is fixed, and $\log$ is natural. The initial observation is either empty or the first $j=h-\lceil C h/\log_2 h\rceil$ rows for fixed $C>2/\delta$. A list of $K$ distinct targets may be selected at this observation. Let $\mathcal H_b$ reveal the first $h-b$ rows, $1\le b\le h-j$. Put $q=2^b$, write $S_y$ for the number of columns with prefix $y$ at that depth, and let
$$
 w_z=(1-1/q)^{S_{y(z)}},\quad W=\sum_{z\in\mathcal W}w_z,\qquad
 \mathcal M=\{z\in\mathcal W:z\text{ is absent at }T\}.
$$
The $\mathsf B$ notation denotes independent inclusion probabilities on the specified indices. All conditional limits are in probability over revealed rows unless expressly stated otherwise.

**[PROVED]** Input (D) means Dirichlet GRH including the zeta case. It is an explicit hypothesis for the arithmetic estimates here. Input (E), elliptic-curve RH, is unused. The tag [PROVED] in §§1–8 and §11 includes hypothesis (D) when arithmetic estimates are used. The identities and coupling inequalities need neither (D) nor (E). Only the optional stronger terminal saving in §9 uses (D). No claim of independent verification of those external hypotheses is made.

**[PROVED]** Under (D), the following ranges hold. “Most” means a proportion tending to one of the *fixed* lists, counted uniformly among $K$-subsets of a pool of size $L$ with $\log L/(\log h)^2\to\infty$. The entire alphabet is one such pool. The pool can also be given by a rule at the initial observation, with that lower growth bound uniform. For a deterministic pool and no initial observation the conclusion is convergence in probability over the choice of a fixed list of its conditional error averaged over the prime sample. For an adaptive pool the assertion is the corresponding joint one. The assertions hold along any fixed deterministic sequence of depths. They do not assert a simultaneous maximum over data-dependent depths. The list count in the proof never permutes or resamples the columns. “Every” includes all lists chosen by an initial observation rule.

| Status | Conclusion | Range |
|---|---|---|
| [PROVED] | Every list. Conditional joint avoidance, summed absolute error through order $m$ in (C4), for $b=O(\log h)$ | $m\gamma<\delta$ |
| [PROVED] | Every list. Conditional first two factorial moments of the count at every allowed depth | $\gamma<\delta/(4\log 2)$ |
| [PROVED] | Every list. (C7) fails at every bounded depth | $0<\gamma<\delta/(4\log 2)$ |
| [PROVED] | Most lists. (C1) for every deterministic sequence $b\ge1$ | $\gamma<\delta/(4\log 2)$ |
| [PROVED] | Most lists. A local count coupling forcing one missing target, using only two completions | $\gamma<\delta/(6\log 2)$ |
| [PROVED] | Most lists. (C1) and (C2) together, for every deterministic sequence $b\ge1$ with a limiting parameter | $\gamma<\delta/(8\log 2)$ |
| [PROVED] | Most lists. (C7) holds exactly along depths $b\to\infty$ | $\gamma<\delta/(8\log 2)$ |
| [OPEN] | The sharp range for (C1) and (C2) on every prescribed list | No maximum established |

**[PROVED]** The meanings of (C1) and (C2) are
$$
 d_{\mathrm{TV}}(\mathcal L(|\mathcal M|\mid\mathcal H_b),{\mathrm{Pois}}(\lambda))\to0,
 \tag{C1}
$$
and, for $t/q\to\theta\in[0,\infty]$,
$$
 d_{\mathrm{TV}}(\mathcal L(\mathcal M\mid\mathcal H_b),\mathsf B_p)
 \ \to\
 \sum_{v\ge1}e^{-\lambda}\frac{\lambda^v}{v!}
 \left[2\Phi(\sqrt{v\theta}/2)-1\right].
 \tag{C2}
$$
Here $\Phi$ is the standard normal CDF. The stronger (C7) asks for distance to $\mathsf B_{\mathbf w}$ to tend to zero. At $a=1/3$ the three distinct sufficient upper exponents for most lists are approximately $0.18034$, $0.12022$ and $0.09017$. They are strict inequalities.

## 2. Arithmetic inputs and the endpoint calculation

**[PROVED]** Under (D), the one-row atom estimate used here is, for $s$ distinct columns and any signs,
$$
 \left|\Pr_{u\in\mathcal P\setminus H}
       ((\ell_i/u)=\sigma_i,\ 1\le i\le s)-2^{-s}\right|
 \le D_h(1+s),\qquad D_h=h^{-\delta+o(1)},\quad |H|\le h+O(\log h).
 \tag{1}
$$
The absolute form needs no cutoff in $s$. For clarity, the multiquadratic field of these $s$ column primes has degree $2^s$ and logarithmic root discriminant $O(s\log \ell_T)$. All specified Frobenius elements have order at most two. The completely split prime count under (D) has error $O(\sqrt Y(\log Y+s\log\ell_T)+s)$, by the prime ideal theorem divided by the degree, including the cost of higher residue degrees and ramification. For an involution subtract the complete-splitting count of the full field from that of its fixed field. Abelian factorization supplies the needed zero hypothesis. Quadratic reciprocity applies since every column is $1\bmod4$. Subtract at the two endpoints and divide by $P\sim Y/\log Y$. Use $\log\ell_T\asymp h$, and add $O(h/P)$ for deletion of used primes. The trivial bound one can be taken whenever the right side is large. This is the absolute-error version of §1 of Prism_Barrier_Extensions.

**[PROVED]** We use the following minor extension of (8) of that addendum. With $s\le c\log_2 h$, fixed $0<c<\delta$, assign $s$ ordered distinct column positions to sign requests on possibly different subsets of a common panel of at most $h+O(\log h)$ rows. Each request uses every initially exposed row. Average over those column positions and the unexposed distinct rows. Uniformly on the good initial observations, the result equals
$$
 2^{-\sum_i d_i}\,(1+O(E_h)),\qquad
 E_h=\exp(-\Omega(h/\log h)),
 \tag{2}
$$
where $d_i$ is the number of rows specified for column $i$, including the initial rows. The exceptional initial probability is $n^{-\Omega(1)}$. If the initial observation is empty, the result is an ordinary expectation.

**[PROVED] Proof of the extension.** In each unexposed slot let $s_u\le s$ be its number of specified columns, $q_u=2^{-s_u}$ and $f_u=A_u/q_u-1$ with $A_u$ the atom indicator. Slots with $s_u=0$ give zero centered factor. Equation (1) gives pool mean at most $h^{-\eta}$ in absolute value and second moment at most $3h^c$ for $0<\eta<\delta-c$. For $d$ chosen slots the joint centered average is the coefficient of $\prod z_u$ in $\prod_p(1+\sum z_u f_u(p))$ divided by $(P-j)_d$, exactly for injection sampling. Cauchy on $|z_u|=h^\eta/(P-j)$ costs at most $(e^2 h^{-\eta})^d$ since $h^{1+c+2\eta}/(P-j)=o(1)$. Expanding only in slots, the tail beyond $B h/(\log h)^2$ slots costs $\exp(-\Omega(h/\log h))$ and the finite-difference reconstruction cost below it is $\exp(o(h/\log h))$.

**[PROVED]** For the initial values use the simultaneous precision lemma (7) of the addendum. It applies also with $h+O(\log h)$ slots since $T/2^{h+O(\log h)}$ is between fixed powers of $h$ and the exponent $a$ is unchanged. Choose its cutoff constant strictly between $2/\delta$ and $C$ in the preview case. Each small union of requested slots is within the cutoff. Each partial box is a disjoint union of full boxes on that union, so retains the relative error. Drawing distinct positions costs at most $O(s^2 2^J/T)$ by excluding previous choices successively, where $J$ is the cutoff depth in (7). The normalized bad contribution is bounded by the initial normalized count times $2^{s B h/(\log h)^2+O(s)}n^{-\Omega(1)}$ by conditional Markov. The empty initial case uses the same argument. These bounds prove (2), including requests that project away different suffix slots. No conditioning on good future rows is used in the coefficient calculation.

**[PROVED]** Here is the endpoint rule used below. Given nonnegative probabilities $c_\ell\le1$ on the deterministic positions, write $F_s=\sum^\ne_{\ell_1,\dots,\ell_s}\prod c_{\ell_i}$. Formally the polynomial $\prod_\ell(1-c_\ell+c_\ell z)$ has nonnegative coefficients and factorial derivatives $F_s$ at 1. We may average such polynomials. If their averaged factorial derivatives match $\mu^s$ up to errors smaller than every inverse power of $h$ **after** multiplication by $\exp(O(\log h\log\log h))$, through $2d+1$ with $d\asymp\log h$ and $d>(1+\epsilon)\mu$, their constant coefficient is $e^{-\mu}(1+O(h^{-\epsilon'}))$ for some $\epsilon'>0$. Here $\mu=O(\log h)$.

**[PROVED]** Indeed put $Q_d(u)=\sum_{i=0}^d(-1)^i[z^i]e^{-\mu z}(1+z)^u$ and $A_d=Q_d(0)$. At nonnegative integers $(1-u)Q_d(u)^2\le A_d^2\mathbf1_{u=0}\le Q_d(u)^2$. Against Poisson mean $\mu$, the two expectations of $Q_d^2$ and $uQ_d^2$ are $A_d$ and $\mu^{d+1}/d!$. These follow by multiplying two generating functions and using $Q_d(u+1)=(-1)^d[z^d]e^{-\mu z}(1+z)^u$. Products of two falling factorials $(u)_i(u)_j$ have coefficients $\binom iv\binom jv v!$ at $(u)_{i+j-v}$. Thus the stated transfer cost suffices. Finally $e^{-\mu}A_d=\Pr({\mathrm{Pois}}(\mu)\le d)$, with upper tail and $\mu$ times its level-$d$ mass both $O(h^{-\epsilon'})$. The polynomial is an algebraic device and makes no alteration of the column process.

## 3. The cap and a one-row comparison that needs no cap

**[PROVED]** Let $u_*>1$ solve $u_*\log u_*-u_*+1=1/2$, so $u_*=2.155535\ldots$. For one remaining row and
$$
 0<\gamma<\frac{\delta}{(4u_*+8)\log2}
$$
one has, for every list,
$$
 \max_{z\in\mathcal W} S_{y(z)}/(2t)\ \longrightarrow\ u_*
 \quad\text{in probability}.
 \tag{3}
$$
In particular a uniform cap $2+\varepsilon$ for arbitrary $\varepsilon>0$ is false. For $b=O(\log h)$ the upper cap $u_*+\varepsilon$ holds in this range. For a uniformly selected member of the list the ratio $S_y/(qt)$ tends to one, and the fraction satisfying any fixed relative tolerance tends to one.

**[PROVED] Proof.** By (2), any distinct prefix counts have mixed factorial moments $(qt)^s(1+O(E_h+s^2/T))$ through $c\log_2 h$. For the upper tail at $u qt$ take order $d=\lfloor2t(u-1)\rfloor$ with $u>u_*$ sufficiently close. Markov's factorial ratio is bounded by
$$
 (1+o(1))\prod_{i<d}(u-i/(qt))^{-1}
 \le \exp\{-2t(u\log u-u+1)+O(1)\}.
$$
The worst case in this product is $q=2$. Summing over $K$ proves the cap. The average assertion uses the variance $qt+o(1)$ and Markov on the fraction of failures.

**[PROVED]** For the lower bound take $1<u<u_*$ and $D=\lfloor 2ut\rfloor$. For $g=1,2$ distinct prefix counts, weight by $\prod_{i=1}^g (S_i)_D$ and normalize by its expectation. The sum of the residual counts $S_i-D$ in this measure has factorial moments $(2gt)^s$ with the relative accuracy above through degree $c\log_2h-gD$, by the falling factorial identity and multinomial expansion. At $g=2$ the endpoint rule needs $4ut+(8+\epsilon)t<c\log_2 h$, which is available. Transforming back gives
$$
 \Pr(S_1=\cdots=S_g=D)
 =(1+o(1))\left[e^{-2t}(2t)^D/D!\right]^g.
$$
There are at least $K/2$ distinct prefixes. Stirling gives a diverging expected number at $D$, since $2(u\log u-u+1)<1$, and the pair estimate gives a variance little-oh of the squared mean. Taking $u$ up to $u_*$ proves (3).

**[PROVED] One-row comparison.** Let $A$ be any $m$ distinct targets and $\nu_y$ their multiplicity above prefix $y$. For $b=O(\log h)$ the following holds uniformly in the actual observed prefix
$$
 \left|\Pr(A\subseteq\mathcal M\mid\mathcal H_b)
       -\prod_y(1-\nu_y/q)^{S_y}\right|
 \le bD_h\left(1+(2+o(1))\sum_{z\in A} S_{y(z)}/q\right).
 \tag{4}
$$
Use $0^0=1$. The crucial point is that the right side is linear in the load.

**[PROVED] Proof.** Telescope the expectation against the reference one row at a time. At each comparison the other actual rows have exactly their without-replacement marginal. Given them, the row under test is uniform in the pool with those and the prefix deleted. Treat each reference slot by its independent sign integration. Fix all slots except the row under test. Every still relevant column forbids a sign on that row. Two conflicting forbidden signs at a column give zero in both integrals. Otherwise avoidance is a single prescribed sign pattern on $s$ distinct columns, including the vacuous case $s=0$. Its absolute error is at most $D_h(1+s)$ by (1).

**[PROVED]** For a fixed column and compatible target, the chance of surviving the other $b-1$ tests is at most $(1/2+2D_h)^{b-1}=(2+o(1))/q$, by conditional one-column bounds including all row deletions. Sum over targets and their columns, allowing repeats only for this upper bound. This controls the average $s$ and proves (4). In particular the factor $e^{mLt}$ from truncating ordered hit counts has disappeared. There is no assumption of independent missing labels here.

**[PROVED]** For every fixed $m$, summing (4) over the unordered $m$-sets of a given list gives an $O_{\Pr}(h^{m\gamma-\delta+o(1)})$ error by the first moment of the $S_y$. In particular the errors through orders one and two vanish for $\gamma<\delta/2$. This proves the claimed extension of (C4). Uniformity in $b$ over any fixed multiple of $\log h$ follows by a union bound with a logarithmic loss.

## 4. What two moments do and what one row cannot do

**[PROVED]** Suppose $\gamma<\delta/(4\log 2)$. First take $q\le 2t^2$. The endpoint rule and (2) give, with expectations after the initial preview,
$$
 \mathbb E w_z\sim p,\qquad
 \mathbb E w_z^2\sim e^{-(2-1/q)t},\qquad
 \mathbb E w_z w_{z'}\sim p^2\quad(y(z)\ne y(z')).
 \tag{5}
$$
Indeed use per-column weights $1/q$ on a matching prefix, $(2-1/q)/q$ for its squared avoidance, and $1/q$ on either distinct prefix for the product. The largest mean is $2t$, so $2d+1\le c\log_2h$ suffices for $d>(1+\epsilon)2t$. Each prefix includes at most $q$ requested suffixes. The expected sum of squared prefix loads $\sum_y(\sum_{z:y(z)=y}w_z)^2$ is at most $(1+o(1))Kq e^{-(2-1/q)t}=o(1)$. It follows that $W\to\lambda$ and $\sum w_z^2\to0$. For repeated prefixes the reference in (4) is at most $\prod_{z\in A}w_z$. Applying (4) at orders one and two proves conditional factorial moments converging to $\lambda,\lambda^2$ in $L^1$. For the second moment use $\mathbb E W^2\to\lambda^2$ and $W\to\lambda$ in probability. For larger $b$ the same conclusion follows by the tower property from a finer observation. The exceptional initial probability can be multiplied by $K^2$ without affecting these limits.

**[PROVED] A quantitative failure of (C7).** Take $b=1$. From (5),
$$
 \mathbb E\sum_z w_z^2=O(K^{-1/2}).
$$
Hence for any fixed $0<\eta<1/4$, with probability tending to one $\max_z w_z\le K^{-\eta}$. At a fixed prefix the actual set law is supported on at most $M=P-h+1$ sets. Under the product law, each set of size at least $v$ has probability at most $K^{-\eta v}$. Choose any fixed $v>1/(a\gamma\eta)$. Then $M K^{-\eta v}=o(1)$. The product count converges in TV to Poisson of mean $\lambda$, by the ordinary Bernoulli–Poisson coupling with error bounded by $\sum w_z^2+|W-\lambda|$. Consequently
$$
 d_{\mathrm{TV}}(\mathcal L(\mathcal M\mid\mathcal H_1),\mathsf B_{\mathbf w})
 \ \ge\ \Pr({\mathrm{Pois}}(\lambda)\ge v)-o_{\Pr}(1).
 \tag{6}
$$
The constant can be very small, but is strictly positive. Thus no positive interval starting at zero can support a uniform extension of (C7) over all remaining depths. At bounded $b$ the same argument works with the support bound $(P-h+b)_b$. Indeed (5) gives the same or a smaller second moment sum, and one takes $v$ larger than $b/(a\gamma\eta)$ uniformly along that subsequence.

**[PROVED]** There is no implication from (6) to failure of (C1). The independent-label reference in (C2) is also different from the product with the realized $w_z$. As an elementary check on arguments using just the first two moments, a count taking the values 0 and 2 equally often has first two factorial moments 1 and 1. Conditional on the count choose a uniform subset of that size. Its one- and two-label inclusion probabilities are $1/K$ and $1/(K)_2$. They have the same leading terms as in the Poisson example, yet the count has no singletons. This example tests the inference from two moments. The arithmetic model is unchanged.

**[REDUCED] A local count criterion for every list.** At $b=1$ write $B(u)$ for the missing subset for unused prime $u$, $g_z=\Pr(z\in B(u)\mid\mathcal H_1)$, $\Lambda=\sum g_z$, and $Q$ for the conditional count law. For $g_z>0$ let $Q_z$ count *other* misses after forcing $z$ absent by drawing a uniform unused row among its witnesses, including the empty-prefix case. Put
$$
 D_{\mathrm{loc}}=\sum_z g_z\,d_{\mathrm{TV}}(Q_z,Q).
 \tag{7}
$$
This has a direct row implementation. Couple the two count histograms by their common mass, then sample a uniform row inside each chosen count class. The marginals are the correct conditional uniform rows. The mismatch probability is the TV distance in (7). No matching of the remaining identities is imposed.

**[PROVED]** With $q_v=Q\{v\}$, $(v+1)q_{v+1}=\sum g_z Q_z\{v\}$. Thus $\sum_v|q_{v+1}-\Lambda q_v/(v+1)|\le2D_{\mathrm{loc}}$. Iterating the recursion and normalizing, the sum of coefficients in the output at any one defect is at most $e^\Lambda$, giving
$$
 d_{\mathrm{TV}}(Q,{\mathrm{Pois}}(\lambda))
 \le 2e^\Lambda D_{\mathrm{loc}}+|\Lambda-\lambda|.
 \tag{8}
$$
For $\gamma<\delta/(4\log2)$ we already have $\Lambda\to\lambda$. A bound $D_{\mathrm{loc}}=o_{\Pr}(1)$ for a prescribed list would therefore prove (C1) at all depths by convexity and the tower property. The analogous TV distance after pooling the $Q_z$ with weights $g_z/\Lambda$ is sufficient too. Counting the frequency of $v$ other misses in a Palm sample requires information beyond pair marginals.

## 5. Two completions of one prefix

**[PROVED]** The rest of the list argument counts fixed lists inside a large pool $\mathcal Q$ as in §1. Define $A_z(u)$ to be the indicator that label $z$ is absent after suffix $u$. Let $u,v$ be conditionally independent ordered draws, each made without replacement from the remaining row primes. They can coincide across the two draws. Denote by $\langle f\rangle$ the average of $f_z$ over the $L$ labels of the pool. Define
$$
 A(u)=\langle A_z(u)\rangle,\quad
 H(u,v)=\langle A_z(u) A_z(v)\rangle,\quad
 H(u,w)=\langle A_z(u)w_z\rangle,\quad H(w,w)=\langle w_z^2\rangle .
$$
Also write $A(w)=\langle w_z\rangle$. These quantities are computed on the real prime panels. The letter $w$ in this notation means the vector of weights, without a new row draw.

**[PROVED] Empirical comparison lemma.** Assume $q\le 2t^2$. The following estimates hold except on events of probability smaller than every inverse power of $h$. In the third line condition on any fixed pattern of matches between the two ordered suffix draws. Let $l$ be its number of matches. All relative errors in this table are $O(h^{-\kappa})$ for some fixed $\kappa>0$ depending on the strict margins.

| Status | Estimate | Sufficient condition |
|---|---|---|
| [PROVED] | $A(u)\sim A(w)\sim p$ | $4\gamma<\delta/\log 2$ |
| [PROVED] | $H(w,w)\sim H(u,w)\sim p^2e^{t/q}$ | $8\gamma<\delta/\log 2$ |
| [PROVED] | $H(u,v)=(1+o(1))\langle p^2\exp(\iota_z 2^l t/q)\rangle$ | $8\gamma<\delta/\log 2$ |
| [PROVED] | For $b=1$ and different final rows, $H(u,v)=(1+o(1))p^{3/2}$ | $6\gamma<\delta/\log 2$ |

**[PROVED]** Here $\iota_z$ is one exactly when target bits agree at all slots identified across the two suffixes. At $l=0$ it is always one. In particular, when $t/q$ stays bounded, $H(u,v)/p^2$ is bounded for every fixed $l$ on the indicated good events, even for matches between different slots.

**[PROVED] Proof.** Each entry is an average over $z$ of $\prod_\ell(1-c_{\ell,z})$. Let $J$ indicate its prefix match in a column and $I_u,I_v$ its complete matches. Use, respectively,
$$
 I_u,\quad J/q,\quad (2-1/q)J/q,\quad
 (1-1/q)I_u+J/q,\quad I_u+I_v-I_u I_v .
$$
These are weights in $[0,1]$. For example $(1-I_u)(1-J/q)$ is the complement of the fourth one. In the last weight a simultaneous match uses $h+b-l$ distinct rows when compatible, and is impossible otherwise. Conditional on the specified match pattern the union of the two row tuples is a uniform injection, since every such injection has the same probability. The resulting ideal means of the weighted counts are
$$
 t,\quad t,\quad (2-1/q)t,\quad (2-1/q)t,\quad (2-\iota_z 2^l/q)t.
$$

**[PROVED]** Work separately within the two possible compatibility classes in the last case. A class of size below $\sqrt L$ has contribution at most $1/\sqrt L$, negligible even relative to $p^2$. Fix the other class, of size $L'$ and mean $\mu'$. For each label let $F_s(z)$ be the ordered-distinct-position sum in §2 for these weights. By (2), its expectation is $(\mu')^s$ up to absolute error $\exp(-\Omega(h/\log h))$ through $s\le c\log_2 h$, reducing the implicit constant if needed. The expansion has at most $3^s$ terms. The sum of the unsigned ideal weights per position is at most $3/n$, so multiplying the relative error by $(3t)^s$ is harmless. Replacing $(T)_s$ by $T^s$ costs $O(s^2/T)$ relatively in the corresponding term.

**[PROVED]** For two labels with distinct first $h-b$ bits, there are no cross-column coincidences in $F_s(z)F_s(z')$. Equation (2) therefore gives the product estimate through $2s\le c\log_2 h$. At most a fraction $q/L'$ of pairs share the prefix. For those pairs it suffices to bound the second moment by $\exp(O((\log h)^2))$. Indeed $F_s(z)\le(S_y)_s$, and (2) with the falling factorial product identity bounds $\mathbb E(S_y)_s^2$ by $\exp(O(\log h\log\log h))$ since $qt=O((\log h)^3)$. Thus the class-average variance is at most
$$
 \exp(-\Omega(h/\log h))+(q/L')\exp(O((\log h)^2)).
$$
Chebyshev and a union over $s$ give absolute errors $\le\exp(-B(\log h)^2)$ for any fixed $B$ except on an event smaller than any inverse power. The estimate is valid conditionally on good initial observations. There are only $\exp(O(b\log(b+1)))=h^{o(1)}$ matching patterns at these depths.

**[PROVED]** The endpoint calculation now uses $2d+1\le(c/2)\log_2 h$, with $d>(1+\epsilon)\mu'$. The available mean coefficients $1,2,3/2$ give exactly the three restrictions in the table. This proves the lemma. The factor of two from the second moment is included in every restriction. The positive power in the relative error comes from the fixed Poisson tail margin in §2. It is still uniform when the two possible compatibility classes have very different means, since the nonnegligible class estimates add with positive weights.

## 6. The count law and the local coupling for most lists

**[PROVED] Count law.** Take $b=1$ and $4\gamma<\delta/\log2$. We have $K A(u)\to\lambda$ and $K H(u,v)\to0$ in probability. For the latter, equal rows cost $1/(P-h+1)$. For different last rows the ordinary, unpooled first moment of $H$ is $(1+o(1))e^{-3t/2}$ by (2) and the endpoint calculation with full degree $c\log_2 h$, since $3\gamma<\delta/\log2$. Markov suffices. No joint inclusion estimate for arbitrarily many named targets appears in this step.

**[PROVED]** For each fixed completion, counting all lists is equivalent to taking $K$ distinct pool indices. The TV cost of comparing this list count with independent uniform *indices* is at most $\binom K2/L$. This bound concerns only the combinatorial averaging over lists. The row laws in §5 stay exact. For independent indices, the two miss indicators at one index have marginals $A(u),A(v)$ and joint mass $H(u,v)$. Their TV distance from independent indicators with those marginals is $2|H(u,v)-A(u)A(v)|$. The total cost for $K$ indices is at most the minimum of one and $2K$ times this difference, going to zero in mean. A Bernoulli–Poisson coupling for each list count then gives two independent Poisson limits.

**[PROVED]** Let $Q_s$ temporarily denote the probability, given list and first $h-1$ rows, of exactly $s$ missing words. Its first moment is determined by one completion, its second by the two above. Thus $Q_s\to e^{-\lambda}\lambda^s/s!$ in $L^2$ over lists and prefixes. Truncate the count domain at a large fixed value and use that total mass is one to get TV convergence in mean. For fewer revealed rows use the tower property. For deterministic pools Markov over lists proves the “most fixed lists” assertion of §1. For a pool selected at the initial observation the same proof is conditional on that observation and then integrated. Since the error at the most informative observation controls the mean error at every coarser one, no union bound over $h$ depths is required.

**[PROVED] Local forcing coupling.** In the smaller range $6\gamma<\delta/\log2$, the stronger conclusion $D_{\mathrm{loc}}\to0$ holds for most lists. Here are the details that keep the Palm normalization. Write $M=P-h+1$, $g_z=M^{-1}\sum_u A_z(u)$ over all pool labels. In an average over a uniform list, a sum $\sum_{z\in\mathcal W}g_z f_z(\mathcal W)$ has expectation
$$
 \frac K L\sum_{z\in\mathcal Q}g_z
 \ \mathbb E_{\mathcal W\ni z} f_z(\mathcal W).
$$
The total mass after averaging over prefixes tends to $\lambda$ by (5) and (4). In the second moment of the conditional residual-count probabilities for $z$ the induced measure on $(z,u,v)$ has weights
$$
 \frac{K}{LM^2}\frac{A_z(u)A_z(v)}{g_z},\qquad g_z>0.
 \tag{9}
$$
This is obtained by sampling two rows independently from the witnesses of $z$. Equal-row mass is at most $K/M=o(1)$ in this range. On $g_z>0$, $g_z^{-1}\le M$, so the measure of bad pairs in the empirical comparison lemma is bounded by $KM$ times their original probability, still $o(1)$.

**[PROVED]** For every remaining pair outside the bad event $A(u),A(v)\sim p$ and $H(u,v)\sim p^{3/2}$. Removing the forced index changes each proportion by at most $1/(L-1)$. The preceding two-index coupling on the other $K-1$ positions gives two independent Poisson limits under (9), after division by the limiting total mass. Its first marginal gives the one-completion statement. Thus, writing $\pi_s=e^{-\lambda}\lambda^s/s!$,
$$
 \mathbb E\sum_{z\in\mathcal W}g_z\,(Q_z\{s\}-\pi_s)^2\to0
$$
for each fixed $s$. Cauchy and a finite-count truncation give convergence of the weighted sum of TV distances to zero in mean. Combining with the ordinary count result and $\Lambda\to\lambda$ in $L^1$ proves (7) tends to zero. This argument proves the local row coupling property itself. The only label forced in the coupling is the specified missing target.

## 7. A two-completion calculation for the whole missing set

**[PROVED]** Take $8\gamma<\delta/\log2$, initially $q\le 2t^2$ and $b\to\infty$, with no upper bound on $t/q$. Let $P_{\mathcal W}$ be the true conditional set law and $B_{\mathcal W}=\mathsf B_{\mathbf w}$ on the list. For a fixed integer $v\ge0$ use
$$
 R_v=\binom Kv\sum_{|J|=v}(P_{\mathcal W}\{J\}-B_{\mathcal W}\{J\})^2 .
 \tag{10}
$$
Each term of the square has an exact two-completion expression. Choose one of $(u,v'),(u,w),(w,w)$ for the two factors, with a second suffix denoted by $v'$ to avoid confusing it with the integer $v$. Let $a,a'$ be the associated marginal population fractions and $s$ the corresponding joint fraction $H$. On averaging over lists the corresponding term including the prefactor in (10) is
$$
 \binom{K}{v}^{2}\ \mathbb E\big[s^v (1-a-a'+s)^{K-v}\big]+o(1).
 \tag{11}
$$
For independent indices this follows by assigning both misses at the same $v$ indices and neither at the rest. The two products involving $w$ use its exact probabilities. For distinct indices the coupling cost is at most $O(K^{2v+2}/L)=o(1)$. Nothing is assumed independent about different labels of an actual prime completion.

**[PROVED]** At zero overlap, let $s_0=p^2e^{t/q}$. The three terms, taken without their signs and cross coefficient, all equal
$$
 \binom{K}{v}^{2} s_0^v(1-2p+s_0)^{K-v}+o(1).
 \tag{11a}
$$
This is an absolute-error assertion. The leading quantity may diverge. In fact $e^{t/q}=h^{o(1)}$ because $q\to\infty$. Each of $a,a'$ differs from $p$ by $O(p h^{-\kappa})$, and $s$ differs from $s_0$ by $O(s_0 h^{-\kappa})$ on the good event of §5. Thus the relative error in (11a) is $O_v(h^{-\kappa})$ since $Kp=O(1)$ and $Ks_0=o(1)$. The leading term is $O_v(e^{vt/q})=h^{o(1)}$, which the power saving absorbs. The exceptional set costs $o(1)$ even after multiplication by $K^{2v}$. At a finite limiting $t/q\to\theta$ the common expression tends to $\lambda^{2v}e^{v\theta-2\lambda}/(v!)^2$.

**[PROVED]** The suffix overlap tail must be checked before passing from the first term to (11a). For any fixed $d$ the probability of at least $d$ shared rows is at most $\binom bd (b)_d/(P-h+b)_d=h^{-d/a+o(1)}$, by a union bound over positions and their injection probabilities. Choose $d>2a\gamma v$. This handles all overlaps of size at least $d$. For $1\le l<d$, §5 gives $s/p^2\ll\exp(2^l t/q)=h^{o(1)}$ off the exceptional event. Their probability $O(b^2/(P-h+b))=h^{-1/a+o(1)}$ absorbs this even at the fixed power $v$. The correction from the probability of zero overlap multiplying the leading term in (11a) is likewise $o(1)$. The two other terms have no random overlap. This proves $\mathbb E R_v\to0$ by cancellation of the common expressions in (11a).

**[PROVED]** Cauchy bounds the sum of absolute differences at size $v$ by $\sqrt{R_v}$. The tail above any threshold $v_0$ costs at most the sum of the two expected counts divided by $v_0$. These counts have bounded expectations by §4. Hence (C7) holds in mean, first taking the limit in $h$ and then increasing $v_0$. This last truncation only bounds the probability of a large output count. It requires no growing sequence of joint arithmetic avoidance estimates. The calculation uses two real suffix draws at most.

## 8. The transition for most lists

**[PROVED]** For $q\le 2t^2$ and bounded $t/q$, the empirical law of $(S_{y(z)}-qt)/\sqrt{qt}$ over any given list converges weakly in probability to the standard normal. Equation (2) transfers all fixed centered moments at cost a fixed power of $\log h$. Two distinct prefixes give the independent bivariate normal limit by the same calculation. The fraction sharing a prefix is at most $q/K=o(1)$, proving the empirical assertion by testing bounded continuous functions and computing the variance. In particular the empirical law of $\log(w_z/p)$, when $t/q\to\theta<\infty$, tends to $N(-\theta/2,\theta)$ by Taylor expansion of $\log(1-1/q)$.

**[PROVED]** Under $\mathsf B_p$, conditional on $v$ misses their labels are uniform distinct. For each fixed $v$ their log weight ratios therefore have the independent limiting empirical laws, by comparing sampling of indices with replacement at cost $\binom v2/K$. The likelihood ratio of $\mathsf B_{\mathbf w}$ to $\mathsf B_p$ is
$$
 L(J)=\frac{\prod_z(1-w_z)}{(1-p)^K}
 \prod_{z\in J}\frac{w_z(1-p)}{p(1-w_z)} .
$$
By (5) the prefactor tends to one and $\max_z w_z\to0$. Integrate the bounded function $(1-L)_+$ against $\mathsf B_p$. For fixed $v$ the limit is $2\Phi(\sqrt{v\theta}/2)-1$, by completing the square in the Gaussian integral. Truncating the binomial count and applying §7 proves (C2) for finite $\theta$. When $q>2t^2$ reveal more rows until $b'=\lceil\log_2(t^2)\rceil$. At this observation the distance to $\mathsf B_p$ tends to zero in mean. Convexity and the tower property prove the same at the original observation. For (C7) we also need the weights at the coarser depth itself.

**[PROVED]** For any $q>2t^2$ at the coarser depth the weights $w_z$ have $\mathbb E w_z\sim p$, $\mathbb E w_z^2\sim p^2 e^{t/q}$, by the weighted endpoint calculation in (5). In this use of (2) the large factorial moments of $S_y$ are scaled by $(1/q)^s$ or $((2-1/q)/q)^s$ before transfer, giving means at most $2t$. Consequently $\mathbb E\sum_z|w_z-p|\le K\,o(p)=o(1)$. The elementary coupling of the product laws proves the remaining (C7) assertion.

**[PROVED] Sharp depth distinction for most lists.** Sections 7 and 8 give (C7) for every deterministic $b\to\infty$ provided $\gamma<\delta/(8\log2)$. If $b$ does not tend to infinity there is a bounded subsequence, and (6) rules out convergence along it. This yields an exact depth criterion in the stated exponent range. It differs from (C2), whose reference ignores the realized prefix sizes. For example $b\to\infty$ and $2^b=o(\log K)$ allow (C7) to hold while the distance in (C2) tends to $1-e^{-\lambda}$.

**[PROVED]** For $t/q\to\infty$ the following argument uses only the count law and applies even when $b$ is fixed. Let
$$
 D=\{z:S_{y(z)}<(q-1/2)t\}.
$$
By (2) the expected fraction $|D|/K$ is $O(q/t)=o(1)$ by Chebyshev. Thus $\mathsf B_p$ gives negligible probability of any miss there. To control actual misses outside the exceptional set using (4) at $m=1$, the sum of errors is $o_{\Pr}(1)$. For the weight contribution the first candidate bound
$$
 K(1-1/q)^{(q-1/2)t}
$$
alone may fail to decay when $q$ grows. For example, $q\asymp t^{3/4}$ makes the remaining exponent $O(t/q^2)=o(1)$. Use the cutoff $(q-1/4)t$ in the definition of $D$ from here on. This changes the Chebyshev constant by a factor of four. Now $\log(1-1/q)\le-1/q-1/(2q^2)$ gives
$$
 K(1-1/q)^{(q-1/4)t}
 \le K e^{-t}\exp[-(1/4-1/(8q))t/q]=o(1).
$$
Apart from the empty set, the laws therefore concentrate on disjoint events. By (C1) the common empty mass tends to $e^{-\lambda}$. This proves (C2) at infinity, already for $\gamma<\delta/(4\log 2)$ on most lists. For any prescribed list in that range the same proof gives the infinite-parameter assertion whenever (C1) is established.

## 9. Population stability for the three-cell count

**[PROVED] Source boundary.** Revision 3 of Prism_Millennium_Program ends its numbered theorems at 14. Equation (72) gives the ordered-pair identity. The December 19 replay gives the symmetric recurrence and the ceiling $1/49$. This addendum uses $\mathcal B_*$ for the functional derived below so that an unavailable normalization of $\mathcal B_{\mathrm{sym}}$ is never silently assumed. The finite identities here need neither (D) nor (E). One optional sharper estimate is explicitly marked as using (D).

**[PROVED] Setup.** Return to the *full* clock $T=\lfloor n(\log n+x)\rfloor$. Use the actual $(h+1)$-row panel and a uniform two-coordinate face with one uniformly chosen corner excluded. Let $I_i$ indicate that the word at column $i$ is in the other three corners. Write
$$
 Z=\sum_i I_i,\quad p_0=3/(2n),\quad \mu=Tp_0,\quad
 \pi_b=\Pr({\mathrm{Bin}}(T,p_0)=b),\quad r_b=\Pr(Z=b)/\pi_b,\quad
 k=\lfloor T/n\rfloor .
$$
Here $b$ denotes a count level, unrelated to the suffix depth in the first part. The shared-prefix probability $\rho$ of the swap argument is at most $2n\Pr(Z=0)$ by summing the face and corner choices for two directions. A separate disjoint score is required for the full Poisson law.

### 9.1 What exactly must be stable given the remaining count?

**[PROVED]** Choose an ordered pair $i\ne j$ uniformly and put $R=Z-I_i-I_j$. In all the following conditioning, average the *masses* over the panel, face and ordered pair first. For $R=b$, weight the two endpoint indicators by $|I_i-p_0|\,|I_j-p_0|$ and normalize. When the conditioning mass is positive, the resulting table, in the order $00,01,10,11$, is
$$
 \frac1{D_b}(r_b,r_{b+1},r_{b+1},r_{b+2}),\qquad
 D_b=r_b+2r_{b+1}+r_{b+2}.
 \tag{12}
$$
Indeed the unweighted numerators before division by $(T)_2$ are
$(T-b)_2\Pr(Z=b)$, $(b+1)(T-b-1)\Pr(Z=b+1)$ twice, and $(b+2)_2\Pr(Z=b+2)$. After weighting they have common multiplier $p_0^2(T-b)_2\pi_b$. This proves (12) and retains the signed ratio of (72).

**[PROVED]** Code a nonhit as $+1$ and a hit as $-1$. Define the tilted single-coordinate mean $m_b$, the signed fraction $s_b$ and the change in conditional nonhit probability $d_b$ by
$$
 m_b=\frac{r_b-r_{b+2}}{D_b},\quad
 s_b=\frac{r_b-2r_{b+1}+r_{b+2}}{D_b},\quad
 d_b=\frac{r_b}{r_b+r_{b+1}}-
      \frac{r_{b+1}}{r_{b+1}+r_{b+2}} .
$$
At all regular levels the exact identity and a discrete derivative are
$$
 \boxed{1-s_b=(1-m_b^2)(1-d_b)},\qquad
 d_b=(a_b-a_{b+1})/2,\qquad
 a_b=\frac{r_b-r_{b+1}}{r_b+r_{b+1}}.
 \tag{13}
$$
Multiplying the two factors gives $4r_{b+1}/D_b$. In particular the covariance term can be positive even when $m_b=0$. Its signed total in the $d_b$ normalization telescopes. Its positive variation needs separate control in a nonnegative budget.

**[PROVED]** The same information is measurable with ordinary, unweighted conditioning. Set
$$
 u_{b,j'}=\frac{1-p_0}{p_0}
 \frac{\Pr(I_i=1\mid R=b,I_j=j')}{\Pr(I_i=0\mid R=b,I_j=j')}.
$$
The raw table gives $u_{b,0}=r_{b+1}/r_b$ and $u_{b,1}=r_{b+2}/r_{b+1}$. Thus the relevant stability is in **relative conditional odds**. An absolute $o(1)$ difference of raw Bernoulli means would lose division by $p_0\asymp n^{-1}$. Equation (13) carries out this normalization before measuring stability.

### 9.2 A budget with the requested exponent

**[PROVED]** Take $t_0=4/3$, $c_0=t_0+t_0^{-1}=25/12$, $g_0=t_0-t_0^{-1}=7/12$ and
$$
 B_b=1+\frac{[(r_b+r_{b+2})/r_{b+1}-c_0]_+}{g_0},
 \qquad \mathcal B_*=\sum_{0\le b<k}\log B_b .
 \tag{14}
$$
At a zero denominator put $B_b=1$ for an identically zero triple and $+\infty$ otherwise. Define $N_b=\max\{(1-t_0^{-2})r_b,\ r_b-t_0^{-1}r_{b+1}\}$. Direct subtraction gives
$$
 r_b-t_0^{-1}r_{b+1}
 \le t_0(r_{b+1}-t_0^{-1}r_{b+2})
       +g_0(B_b-1)r_{b+1}
 \le t_0 B_b N_{b+1}.
$$
For the other branch, write $r_b=(r_b-t_0^{-1}r_{b+1})+t_0^{-1}r_{b+1}$. Multiplication by $1-t_0^{-2}$ gives the same bound since $B_b\ge1$. Retain $N_k\le r_k=\Pr(Z=k)/\pi_k$ in the iteration. This gives
$$
 \rho\le\frac{2n\pi_0}{(1-t_0^{-2})\pi_k}
       t_0^k e^{\mathcal B_*}\Pr(Z=k).
 \tag{15a}
$$
For infinite cost the budget estimate is vacuous. The identity
$\pi_0/\pi_k=k!\mu^{-k}\exp(O(k^2/T+kp_0))$ and $k=\log n+x+O(1)$ yield the multiplier $O_x(\sqrt{\log n}\exp(\mathcal B_*-\log(9/8)\log n))$.

**[PROVED] The terminal-level saving.** Replacing $\Pr(Z=k)$ by one here would leave a spurious square-root loss. The unconditional variance from Prism_Millennium_Program §3.6 is $\operatorname{Var} Z=\mu(1-p_0)+O_A(h^{-A})$. To recall its reduction, the three-cell count is the full face occupancy $F$ minus the excluded corner occupancy $N$. The uniform corner gives $\mathbb E[N\mid F]=F/4$, so $\operatorname{Var}Z=\operatorname{Var}F/2+\operatorname{Var}N$. The two ordinary variance estimates of that manuscript, equation (12) in dimensions $h-1$ and $h+1$, give the asserted formula at the original $T$. Since $|\mu-k|\asymp\mu$, Chebyshev gives $\Pr(Z=k)+\Pr(Z=k+1)=O(1/\mu)$. Thus
$$
 \boxed{\quad \rho\ll_x(\log n)^{-1/2}
 \exp\{\mathcal B_*-\log(9/8)\log n\}.\quad}
 \tag{15}
$$
Even $\mathcal B_* \le \log(9/8)\log n+\tfrac12\log\log n-\omega(1)$ suffices. In particular a non-strict bound at the threshold in the question pays the entire prefactor.

**[PROVED] Optional gain under (D).** The centered moments in the proof of (57) of the same manuscript give $\mathbb E|Z-\mu|^r\le(Cr\mu)^{r/2}$ at the largest even $r\le c\log_2 h$, $c<\delta$. Alternatively use (2), after assigning each requested column to one of the three allowed corners and summing, then compare centered moments with Poisson. Indeed the Poisson centered generating function on $|z|=\sqrt{r/\mu}$ has modulus at most $e^{O(r)}$ and the transfer costs $\exp(O((\log h)^2))E_h$. Markov gives for either terminal level a probability at most
$$
 \exp\left[-\left(\frac{c}{2\log2}+o(1)\right)(\log h)^2\right].
$$
In (15a) one may therefore allow $\mathcal B_*\le\log(9/8)\log n+\alpha(\log h)^2$ for any fixed $\alpha<\delta/(2\log2)$. The gain applies to the allowed error. The actual budget still requires estimation.

**[PROVED] Optional extension of the level interval.** If the same cost is controlled for more levels, use an endpoint $j=\lfloor\mu/t_0\rfloor$ in place of $k$, keeping the same $B_b$. Stirling now gives
$$
 \rho\ll_x(\log n)^{-1/2}
 \exp\left(\sum_{b<j}\log B_b-\tfrac18\log n\right).
$$
Indeed $j=(9/8)\log n+O_x(1)$ and the exponential factor from $t_0^j\,\pi_0/\pi_j$ is $e^{-j+O(1)}$. This is the optimal endpoint of the Stirling term for this fixed $t_0$, because $s(1+\log(\mu/(s t_0)))$ is maximized at $s=\mu/t_0$. The extra levels must be charged. There is no assumption that they are free.

**[REDUCED]** An explicit stability target for this population budget is
$$
 \boxed{\quad
 \limsup\frac1k\sum_{b<k}
 \left[-\log(1-m_b^2)-\log(1-d_b)-\log(49/48)\right]_+
 <\log(57/56).\quad}
 \tag{16}
$$
No scale such as $o(1/\sqrt{\log n})$ on each conditional mean is needed. The test allows a positive average cost and keeps negative responses inside the hinge. To prove sufficiency, let $z_b$ denote the positive part in (16), with the same zero conventions as (14). The formula $1-s_b=4r_{b+1}/D_b$ yields
$$
 B_b=\max\left(1,\frac{6(1+7s_b)}{7(1-s_b)}\right)=7e^{z_b}-6.
$$
Since $\log(7e^z-6)$ is increasing and concave for $z\ge0$, Jensen gives $\mathcal B_*/k\le\log(7\exp(k^{-1}\sum z_b)-6)$. At $\log(57/56)$ this equals $\log(9/8)$. The constant in this scalar implication is exact for equal costs. By (15) the nonasymptotic bound $\sum_{b<k} z_b\le k\log(57/56)$ for all sufficiently large $h$ also suffices, since $k-\log n=O_x(1)$. A simpler sufficient pointwise condition is $s_b\le 5/133-\epsilon$ at every regular level and no infinite level. The zero-cost threshold is $1/49$.

**[REDUCED]** A further sufficient test has no signed logarithm of the response. In (16) one may replace $-\log(1-d_b)$ by $(d_b)_+/(1-(d_b)_+)$, or use the exact derivative in (13). This identifies upward sensitivity to the other endpoint as the extra input beyond the tilted mean. The actual population bound (16) is open.

### 9.3 A one-coordinate criterion that does not pay positive variation

**[PROVED]** To control $\rho$ directly, define $R_b^+=1+r_b$ and
$$
 m_b^+=\frac{r_b-r_{b+2}}{4+D_b}.
$$
The superscript here denotes a fixed denominator regularization. Subscript $+$ continues to denote the positive part. This merely adds constants in a deterministic inequality. The prime law is unchanged. For all levels, even zeros,
$$
 2\sum_{b<k}\operatorname{atanh}(m_b^+)
 =\log\frac{2+r_0+r_1}{2+r_k+r_{k+1}} .
 \tag{17}
$$
Indeed $(1+m_b^+)/(1-m_b^+)=(2+r_b+r_{b+1})/(2+r_{b+1}+r_{b+2})$. The terminal denominator is $O(1/(\mu\pi_k))$ by the variance bound, since $\pi_{k+1}/\pi_k\to3/2$ and $\mu\pi_k=o(1)$ by Stirling. Consequently
$$
 \rho\ll_x(\log n)^{-1/2}\,
 \exp\left(2\sum_{b<k}\operatorname{atanh}(m_b^+)
                 -k\log(3/2)\right).
 \tag{18}
$$
This criterion bypasses the response term when only the shared-prefix probability is wanted. It does not imply a bound for (14) on an oscillating sequence.

**[REDUCED]** A sufficient one-coordinate population estimate for $\rho=o(1)$ is
$$
 \limsup\frac1k\sum_{b<k}
 -\log\big(1-((m_b^+)_+)^2\big)<\log(25/24).
 \tag{19}
$$
For $u\ge0$ one has $\operatorname{atanh}u=\operatorname{arcosh}(\exp(-\log(1-u^2)/2))$ when $u<1$. The map $z\mapsto\operatorname{arcosh}(e^{z/2})$ is increasing and concave, with derivative $1/(2\sqrt{1-e^{-z}})$. Jensen in (18) gives (19), since $2\operatorname{atanh}(1/5)=\log(3/2)$. The summand is twice the reverse KL divergence from a fair coin to a coin of mean sign $(m_b^+)_+$. The proof uses the log likelihood directly.

**[PROVED]** There is also an exact one-site criterion for the union bound itself. Set $L_0'=\lfloor\mu\rfloor$ and $a_b^+=(r_b-r_{b+1})/(2+r_b+r_{b+1})$. Then
$$
 2n\Pr(Z=0)=2n\pi_0\left\{(1+r_{L_0'})
       \exp\left(2\sum_{b<L_0'}\operatorname{atanh} a_b^+\right)-1\right\}.
 \tag{20}
$$
This follows by telescoping the adjacent odds. At $L_0'$ the terminal factor lies between 1 and $O(\sqrt\mu)$ unconditionally. Since $2n\pi_0\asymp_x n^{-1/2}$, vanishing of the right side is equivalent to
$$
 2\sum_{b<L_0'}\operatorname{atanh} a_b^+
 +\log(1+r_{L_0'})-\tfrac12\log n\to-\infty.
$$
Unlike an absolute upper bound on every covariance this retains all cancellation across levels. For example $m_b=0$ on a positive alternating sequence $r_b=1,\epsilon,1,\epsilon,\ldots$, although (14) can be arbitrarily large there. This illustrates the difference between the two sufficient routes.

**[OPEN]** None of (16), (19), or the last asymptotic inequality has been proved here for the three-cell population at the full clock. Equation (20) characterizes the vanishing face union bound. It is not a necessary condition on $\rho$ itself. Neither the disjoint swap score nor the full-alphabet Poisson–Gumbel assertion is claimed.

## 10. Exact checks and population diagnostics

**[PROVED]** Run the adjacent file Prism_Frontiers_Check.py with Python 3.10 or later and assertions enabled, in the directory containing face_counts.csv. It uses standard-library integer and rational arithmetic for the identities. The included CSV retains the nonzero histogram levels of the two previous all-direction runs of Prism_Dec19_Check.py. Rebuild_Faces.py can optionally recompute these two streams using the included allfaces.cpp, g++ and OpenMP. The cached table was verified against both archived streams, and the C++ source was syntax-checked. The full streams were not regenerated for this addendum. The two regularized odds identities were also checked on all 4,096 six-tuples with entries in $\{0,1/11,1,7\}$. The replay verifies normalization and the exact first moment for each histogram. The logarithm used to compute the clock is enclosed by a rational series with an explicit tail. Printed floating-point scores are for readability.

**[PROVED]** For $h=8,10,12,14$, $Y=h^3$, the new check takes the first $h-1$ pool rows and exhausts every available final row, with the original first $\lfloor n\log 8\rfloor$ columns. It verifies all 36 one- and two-target atom counts for the first eight binary labels at each height and checks the conditional count inequality before the Poisson recursion. For a ten-label pool it exhausts all triples and verifies the exact two-completion collision calculation at all four possible output sizes, including zero. For two fixed miss sets $S,T'$ on an $L$-pool, the exact number of $K$-lists on which the two restrictions coincide and have size $v$ is
$$
 \binom{|S\cap T'|}{v}\binom{L-|S\cup T'|}{K-v}.
$$
This avoids the asymptotic list-sampling approximation in (11) in the finite test. The tests use deliberately small fixed lists and prefixes, and confer no statistical evidence for a limiting exponent.

**[EMPIRICAL]** In the four fixed-prefix examples the weighted local costs (7) were $0.038711$, $0.765495$, $0.192432$ and $0.111255$ respectively. The variation at these heights does not support a monotonicity assumption.

**[EMPIRICAL]** Over the two archived histogram streams, each with 14,080 sampled panels across six heights, the largest signed fraction in the tested range is $0.01050644$ after rounding. It occurred in stream 1 at $h=14$. The sample positive-part cost (14) is zero for all 12 histograms. The script checks the exact response identity, both odds products and every recurrence step on those integer histograms. Directions and corners from a common panel are dependent. A zero sample cost is not an upper confidence bound for the population.

## 11. Scope of the proofs

**[PROVED]** No genericity of the pool's geometry was needed in §§5–8. For example take every word which is plus except possibly in its last $\lceil(\log h)^3\rceil$ coordinates. Its size satisfies the pool hypothesis, although the maximum binary entropy of a word's plus fraction tends to zero. The “most lists” result applies inside this pool.

**[PROVED]** The count and set-distance conclusions for a good fixed list are stable under any prescribed exchange of $o(K)$ names, chosen before the unexposed rows. Couple the two lists on the same panel and use a bijection fixing common names. The chance of any discrepancy is bounded by the sum of the missing probabilities over the removed and inserted names. Each is $(1+o(1))p$ uniformly after the initial preview by (2) and the endpoint calculation. This proves an $o(1)$ bound in mean under subsequent conditioning. The same argument for product weights uses $\mathbb Ew_z\sim p$. Hence one can prescribe an arbitrary $o(K)$-sized exceptional sublist in these conclusions. This is a uniform statement for editing rules fixed at the initial observation, with no inspection of later rows.

**[REDUCED]** For a fully prescribed list the count task in the proved two-moment range reduces to a local row coupling such as (7). For the nontrivial part of the identity transition, the missing piece is to control the exact-pattern collisions (10) on that list, without list averaging. The proof of (11) uses precisely that averaging. A bound for the whole population of labels does not imply it for each exceptional list.

**[OPEN]** An exact maximal $\gamma$ for (C1) and (C2) on every list, and a population proof of (16) or (19), remain open in this addendum. The nonextension of (C7) at the final row is proved independently of those open questions.

**[PROVED] Source locations.** The inputs used by name are Prism_Barrier_Extensions.md §§1–4 and §6.1, Prism_Millennium_Program.md revision 3, equations (7)–(12), (41), (56), (57), (72) and §§3.6, 5.7, and the proof of the paired comparison in Prism_Dec19_Check.py. The new proofs keep the arithmetic assumptions explicit and do not certify any external formal build.
